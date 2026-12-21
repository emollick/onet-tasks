# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## reference\_code/check\_vectors.py

[Open the file](output/reference_code/check_vectors.py) · Python code, 17 KB

```
"""
Checks test_vectors.json on its own: shares no code with tss_seal.py, so it
shows the spec and the vectors are enough to build a client from.

    python check_vectors.py [vectors file]     default ../test_vectors.json
"""

import hashlib
import hmac
import json
import sys
import zipfile
from pathlib import Path

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

HERE = Path(__file__).resolve().parent
V = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else
                    HERE.parent / "test_vectors.json").read_text(encoding="utf-8"))
CURVE = ec.SECP256R1()
CARDS = {}
for c in json.loads((HERE / "pilot_data/test_cards.json").read_text())["cards"]:
    CARDS[c["card"]] = {
        "enc": ser.load_pem_private_key(c["encryption"]["private_key_pem"].encode(), None),
        "enc_pub": bytes.fromhex(c["encryption"]["public_key_hex"]),
        "enc_fp": c["encryption"]["spki_sha256"],
        "sig_fp": c.get("signing", {}).get("spki_sha256")}
with zipfile.ZipFile(HERE / "pilot_data/sample_documents.zip") as z:
    PAPERS = {n: z.read(n) for n in z.namelist()}

count, bad = 0, []


def same(got, want, what):
    global count
    count += 1
    if got != want:
        bad.append(what)
        print("MISMATCH", what)


class No(Exception):
    pass


def sha(b):
    return hashlib.sha256(b).digest()


def tagged(label, *parts):
    return sha(label.encode() + b"\0" + b"".join(parts))


def js(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode()


def sig_ok(pub_hex, digest, sig_hex):
    s = bytes.fromhex(sig_hex)
    try:
        ec.EllipticCurvePublicKey.from_encoded_point(
            CURVE, bytes.fromhex(pub_hex)).verify(
            utils.encode_dss_signature(int.from_bytes(s[:32], "big"),
                                       int.from_bytes(s[32:], "big")),
            digest, ec.ECDSA(utils.Prehashed(hashes.SHA256())))
        return True
    except InvalidSignature:
        return False


def hm(k, m):
    return hmac.new(k, m, hashlib.sha256).digest()


def hpke(z, enc, pub, info):
    """RFC 9180, sections 4.1 and 5.1, base mode."""
    kem, suite = b"KEM\0\x10", b"HPKE\0\x10\0\x01\0\x02"
    ext = lambda su, salt, lab, ikm: hm(salt, b"HPKE-v1" + su + lab + ikm)

    def exp(su, prk, lab, inf, n):                # n <= 32: one block is enough
        return hm(prk, n.to_bytes(2, "big") + b"HPKE-v1" + su + lab + inf + b"\x01")[:n]
    shared = exp(kem, ext(kem, b"", b"eae_prk", z), b"shared_secret", enc + pub, 32)
    ctx = b"\0" + ext(suite, b"", b"psk_id_hash", b"") + ext(suite, b"", b"info_hash", info)
    sec = ext(suite, shared, b"secret", b"")
    return shared, exp(suite, sec, b"key", ctx, 32), exp(suite, sec, b"base_nonce", ctx, 12)


def info_for(rid, version, fp):
    return b"TSS1/key-row\0" + bytes.fromhex(rid) + version.to_bytes(4, "big") + bytes.fromhex(fp)


def check_wrap(card, rid, version, dek, eph_hex, want, what):
    eph = ec.derive_private_key(int(eph_hex, 16), CURVE)
    enc = eph.public_key().public_bytes(ser.Encoding.X962,
                                        ser.PublicFormat.UncompressedPoint)
    c, info = CARDS[card], info_for(rid, version, CARDS[card]["enc_fp"])
    z = c["enc"].exchange(ec.ECDH(), eph.public_key())           # the card's side
    shared, key, nonce = hpke(z, enc, c["enc_pub"], info)
    same([info.hex(), z.hex(), shared.hex(), key.hex(), nonce.hex()],
         [want[k] for k in ("info", "ecdh_x", "shared_secret", "key", "base_nonce")],
         what + " intermediate values")
    same((enc + AESGCM(key).encrypt(nonce, dek, b"")).hex(), want["wrapped"],
         what + " wrapped key")
    try:                                         # the library's own HPKE agrees
        from cryptography.hazmat.primitives import hpke as lib
    except ImportError:
        return
    suite = lib.Suite(lib.KEM.P256, lib.KDF.HKDF_SHA256, lib.AEAD.AES_256_GCM)
    same(suite.decrypt(bytes.fromhex(want["wrapped"]), c["enc"], info), dek,
         what + " opens with cryptography's HPKE")


# -------------------------------------------------------------- registers

PIN = V["constants"]["pinned_register_key_sha256"]


def load_register(text, sig_hex, minimum=0):
    r = json.loads(text)
    by = next(c for c in r["cards"] if c["card"] == r["signed_by"])
    fp = sha(ec.EllipticCurvePublicKey.from_encoded_point(
        CURVE, bytes.fromhex(by["sig_key"])).public_bytes(
        ser.Encoding.DER, ser.PublicFormat.SubjectPublicKeyInfo)).hex()
    if fp != PIN or not sig_ok(by["sig_key"], tagged("TSS1/sign-register",
                                                     text.encode()), sig_hex):
        raise No("BAD_REGISTER")
    if r["seq"] < minimum:
        raise No("STALE_REGISTER")
    return r["seq"], {c["card"]: c for c in r["cards"]}


REG_TEXT = {r["seq"]: (r["register_json"], r["stored_signatures"]["register_sig"])
            for r in V["registers"]}
REGS = {s: load_register(*x) for s, x in REG_TEXT.items()}
for r in V["registers"]:
    same(tagged("TSS1/sign-register", r["register_json"].encode()).hex(),
         r["digest_to_sign"], "register digest")
for d in V["documents"]:
    same([sha(PAPERS[d["file_name"]]).hex(), len(PAPERS[d["file_name"]])],
         [d["sha256"], d["bytes"]], d["file_name"])


# -------------------------------------------------------------- sealings

FILES, FILINGS = {}, {}


def check_sealing(v, genuine):
    i, rnd, sg, x = v["inputs"], v["test_random"], v["stored_signatures"], v["expected"]
    rid, n, what = rnd["record_id"], i["version"], v["id"]
    paper = PAPERS[i["document"]["file_name"]]
    filing = {"type": "tss.filing", "v": 1, "record_id": rid,
              "filed_version": i["filed_version"], **i["filing_details"],
              "doc_sha256": sha(paper).hex(), "doc_bytes": len(paper),
              "signer": i["filer_card"], "signer_key": CARDS[i["filer_card"]]["sig_fp"]}
    same(js(filing).decode(), x["filing_json"], what + " filing_json")
    f_digest = tagged("TSS1/sign-filing", js(filing))
    same(f_digest.hex(), x["filing_digest_to_sign"], what + " filing digest")
    f_hash = tagged("TSS1/filing-record", bytes.fromhex(sg["filing_sig"]), js(filing))
    seal = {"type": "tss.seal", "v": 1, "record_id": rid, "version": n,
            "filed_version": i["filed_version"], "filing_hash": f_hash.hex(),
            "cards": [{"card": c, "card_key": CARDS[c]["enc_fp"]} for c in i["cards"]],
            "register_seq": i["register_seq"], "signer": i["sealer_card"],
            "signer_key": CARDS[i["sealer_card"]]["sig_fp"]}
    same(js(seal).decode(), x["seal_json"], what + " seal_json")
    s_digest = tagged("TSS1/sign-seal", js(seal))
    same(s_digest.hex(), x["seal_digest_to_sign"], what + " seal digest")
    s_hash = tagged("TSS1/seal-record", bytes.fromhex(sg["seal_sig"]), js(seal))
    same([f_hash.hex(), s_hash.hex()], [x["filing_hash"], x["seal_hash"]], what + " hashes")
    if genuine:
        reg = REGS[i["register_seq"]][1]
        same(sig_ok(reg[i["filer_card"]]["sig_key"], f_digest, sg["filing_sig"])
             and sig_ok(reg[i["sealer_card"]]["sig_key"], s_digest, sg["seal_sig"]),
             True, what + " signatures")
        if "filing_carried_from" in i:
            o = FILINGS[i["filing_carried_from"]]
            same([x["filing_json"], sg["filing_sig"], i["origin_salt"]],
                 [o["expected"]["filing_json"], o["stored_signatures"]["filing_sig"],
                  o["test_random"]["filing_salt"]], what + " carries the filing over")
    contents = js({"filing": filing, "filing_sig": sg["filing_sig"],
                   "filing_salt": rnd["filing_salt"],
                   "origin_salt": i.get("origin_salt", rnd["filing_salt"]),
                   "seal": seal, "seal_sig": sg["seal_sig"],
                   "seal_salt": rnd["seal_salt"]})
    same(sha(contents).hex(), x["contents_json_sha256"], what + " contents")
    body = len(contents).to_bytes(4, "big") + contents + paper
    block = V["constants"]["pad_block"]
    body += b"\0" * ((block - len(body) % block) % block)
    magic, nonce = bytes.fromhex(V["constants"]["file_magic"]), bytes.fromhex(rnd["file_nonce"])
    dek = bytes.fromhex(rnd["document_key"])
    data = magic + nonce + AESGCM(dek).encrypt(
        nonce, body, b"TSS1/file\0" + magic + bytes.fromhex(rid) + n.to_bytes(4, "big"))
    same([sha(data).hex(), len(data)], [x["sealed_file"]["sha256"],
                                        x["sealed_file"]["bytes"]], what + " sealed file")
    same([tagged("TSS1/slotA", bytes.fromhex(rnd["filing_salt"]), f_hash).hex(),
          tagged("TSS1/slotB", bytes.fromhex(rnd["seal_salt"]), s_hash).hex()],
         [x["slotA"], x["slotB"]], what + " slots")
    for c in i["cards"]:
        check_wrap(c, rid, n, dek, rnd["ephemeral_private"][c], x["key_rows"][c],
                   f"{what} {c}")
    FILES[what], FILINGS[what] = data, v


# -------------------------------------------------------------- opening

def who_signed(reg, card, fp, roles, when):
    c = reg.get(card)
    if not c or c["role"] not in roles or CARDS[card]["sig_fp"] != fp:
        raise No("SIGNER_NOT_ALLOWED")
    if c["status"] == "spare" or when < c["issued"] or (
            c["lost_at"] is not None and when >= c["lost_at"]):
        raise No("SIGNER_NOT_VALID_THEN")
    return c["sig_key"]


def open_it(card, register, doc_no, rid, version, data, row, log1, log2, seen=None):
    seq, reg = register
    log1, log2 = ([e for e in x if e["recordId"] == rid] for x in (log1, log2))
    if log1 != log2:
        raise No("LEDGER_DISAGREES")
    rec = {e["version"]: e for e in log1 if e["event"] == "Recorded"}
    if not rec:
        raise No("UNKNOWN_RECORD")
    if any(e["event"] == "Closed" for e in log1):
        raise No("RECORD_CLOSED")
    if version != max(rec) or version < (seen or 0):
        raise No("NOT_CURRENT")
    if not row:
        raise No("NO_KEY_ROW")
    me, w = CARDS[card], bytes.fromhex(row["wrapped"])
    z = me["enc"].exchange(ec.ECDH(), ec.EllipticCurvePublicKey.from_encoded_point(
        CURVE, w[:65]))
    _, key, nonce = hpke(z, w[:65], me["enc_pub"], info_for(rid, version, me["enc_fp"]))
    try:
        dek = AESGCM(key).decrypt(nonce, w[65:], b"")
    except InvalidTag:
        raise No("KEY_ROW_FAILS") from None
    try:
        body = AESGCM(dek).decrypt(data[8:20], data[20:], b"TSS1/file\0" + data[:8]
                                   + bytes.fromhex(rid) + version.to_bytes(4, "big"))
    except InvalidTag:
        raise No("FILE_FAILS") from None
    n = int.from_bytes(body[:4], "big")
    c, rest = json.loads(body[4:4 + n]), body[4 + n:]
    f, s, ev = c["filing"], c["seal"], rec[version]
    slot = lambda k, salt, h: tagged("TSS1/slot" + k, bytes.fromhex(salt), h).hex()
    fh = tagged("TSS1/filing-record", bytes.fromhex(c["filing_sig"]), js(f))
    sh = tagged("TSS1/seal-record", bytes.fromhex(c["seal_sig"]), js(s))
    if (s["record_id"], s["version"], s["filing_hash"], s["filed_version"], ev["slotA"],
            ev["slotB"]) != (rid, version, fh.hex(), f["filed_version"],
                             slot("A", c["filing_salt"], fh), slot("B", c["seal_salt"], sh)):
        raise No("SLOT_MISMATCH")
    may = lambda v: {"desk", "corporation"} if v == 1 else {"desk"}
    k = who_signed(reg, s["signer"], s["signer_key"], may(version), ev["recordedAt"])
    if not sig_ok(k, tagged("TSS1/sign-seal", js(s)), c["seal_sig"]):
        raise No("BAD_SIGNATURE")
    if f["filed_version"] == version and f["signer"] != s["signer"]:
        raise No("SIGNER_NOT_ALLOWED")
    if s["register_seq"] > seq:
        raise No("STALE_REGISTER")
    fe = rec.get(f["filed_version"])
    if f["record_id"] != rid:
        raise No("WRONG_DOCUMENT")
    if not fe or fe["slotA"] != slot("A", c["origin_salt"], fh):
        raise No("SLOT_MISMATCH")
    k = who_signed(reg, f["signer"], f["signer_key"], may(f["filed_version"]),
                   fe["recordedAt"])
    if not sig_ok(k, tagged("TSS1/sign-filing", js(f)), c["filing_sig"]):
        raise No("BAD_SIGNATURE")
    if f["doc_no"] != doc_no:
        raise No("WRONG_DOCUMENT")
    paper = rest[:f["doc_bytes"]]
    if sha(paper).hex() != f["doc_sha256"] or any(rest[len(paper):]):
        raise No("DOCUMENT_MISMATCH")
    if {"card": card, "card_key": me["enc_fp"]} not in s["cards"]:
        g = row.get("grant")
        if not g or reg[g["signer"]]["role"] != "desk" or (
                reg[g["signer"]]["status"] != "active") or (
                g["record_id"], g["version"], g["card"], g["card_key"]) != (
                rid, version, card, me["enc_fp"]) or not sig_ok(
                reg[g["signer"]]["sig_key"], tagged("TSS1/sign-grant", js(g)),
                row["grant_sig"]):
            raise No("NOT_LISTED")
    return paper, reg[f["signer"]]["holder"]


log, rows = [], {}
for st in V["steps"]:
    for v in st.get("sealings", []):
        check_sealing(v, True)
        rows[v["id"]] = {c: {"wrapped": k["wrapped"], "grant": None}
                         for c, k in v["expected"]["key_rows"].items()}
    for a in st.get("added_key_rows", []):
        base, x = FILINGS[a["document_key_from"]]["test_random"], a["expected"]
        what = f"step 2 {a['doc_no']} {a['card']}"
        check_wrap(a["card"], base["record_id"], a["version"],
                   bytes.fromhex(base["document_key"]),
                   a["test_random"]["ephemeral_private"], x, what)
        g = {"type": "tss.grant", "v": 1, "record_id": base["record_id"],
             "version": a["version"], "card": a["card"],
             "card_key": CARDS[a["card"]]["enc_fp"], "signer": a["granted_by"],
             "signer_key": CARDS[a["granted_by"]]["sig_fp"]}
        same([js(g).decode(), tagged("TSS1/sign-grant", js(g)).hex()],
             [x["grant_json"], x["grant_digest_to_sign"]], what + " grant")
        rows[a["document_key_from"]][a["card"]] = {
            "wrapped": x["wrapped"], "grant": g,
            "grant_sig": a["stored_signatures"]["grant_sig"]}
    log += st["ledger_events"]
    for v in st.get("sealings", []):
        ev = [e for e in st["ledger_events"] if e["slotA"] == v["expected"]["slotA"]]
        same([(e["recordId"], e["version"], e["slotB"]) for e in ev],
             [(v["test_random"]["record_id"], v["inputs"]["version"],
               v["expected"]["slotB"])], v["id"] + " ledger event")
    for doc, a in st["after"].items():
        last = max((k for k in rows if k.startswith(doc)), key=lambda k: int(k[13:]))
        rnd, ver = FILINGS[last]["test_random"], FILINGS[last]["inputs"]["version"]
        for card in CARDS:
            try:
                got = open_it(card, REGS[st["register_seq"]], doc, rnd["record_id"], ver,
                              FILES[last], rows[last].get(card), log, log)
                got = (sha(got[0]).hex(), got[1])
            except No:
                got = None
            same(got, (a["doc_sha256"], a["filed_by"]) if card in a["can_open"] else None,
                 f"after step {st['step']}, {card}, {doc}")

for v in V["forged_sealings"]:
    check_sealing(v, False)


# -------------------------------------------------------------- refusals

def contract(g):
    e = g["entry_before"]
    if g["sender"] != "relayer":
        return "NotRelayer"
    if g["call"] == "close" and e["version"] == 0:
        return "UnknownRecord"
    if e["closed"]:
        return "RecordClosed"
    if g["call"] == "record" and g["version"] != e["version"] + 1:
        return "WrongVersion"
    return "ACCEPTED"


for r in V["refusals"]:
    g, got = r["given"], "ACCEPTED"
    try:
        if r["kind"] == "open":
            f = bytearray(FILES[g["sealed_file"]["from_sealing"]])
            if g["sealed_file"]["xor_01_at_offset"] is not None:
                f[g["sealed_file"]["xor_01_at_offset"]] ^= 1
            same(sha(f).hex(), g["sealed_file"]["sha256"], r["id"] + " file")
            open_it(g["card"], REGS[g["register_seq"]], g["doc_no"], g["record_id"],
                    g["version"], bytes(f), g["key_row"], g["ledger_our_node"],
                    g["ledger_partner_node"], g["highest_version_seen"])
        elif r["kind"] == "register" and "text_edit" in g:
            e = g["text_edit"]
            load_register(REG_TEXT[e["of_register_seq"]][0].replace(
                e["replace"], e["with"]), g["signature"])
        elif r["kind"] == "register":
            load_register(*REG_TEXT[g["register_seq"]], g["minimum_seq"])
        elif r["kind"] == "wrap":
            c = REGS[g["register_seq"]][1][g["card"]]
            if c["status"] != "active" or c["role"] in ("it", "register"):
                got = "CARD_NOT_ELIGIBLE"
        else:
            got = contract(g)
    except No as e:
        got = str(e)
    same(got, r["expect"], f"{r['id']} {r['what']}")

print(f"{count} values checked, {len(bad)} wrong")
sys.exit(1 if bad else 0)
```

## reference\_code/fakes.py

[Open the file](output/reference_code/fakes.py) · Python code, 7 KB

```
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
```

## reference\_code/make\_vectors.py

[Open the file](output/reference_code/make_vectors.py) · Python code, 9 KB

```
"""
Writes test_vectors.json from the walkthrough, run with fixed test values.

    python make_vectors.py [output file]      default ../test_vectors.json
"""

import json
import sys
from pathlib import Path

import refusals
import tss_seal as t
import walkthrough as w

HEX = lambda b: b.hex()
DETAILS = "doc_no doc_type title matter corporation file_name filed_on".split()


def seal_vector(p, seal_id, s, carried_from=None):
    tr, c = s.trace, s.trace["contents"]
    f, sl = c["filing"], c["seal"]
    v = {
        "id": seal_id,
        "inputs": {
            "version": s.version, "filed_version": f["filed_version"],
            "filing_details": {k: f[k] for k in DETAILS},
            "document": {"file_name": f["file_name"], "sha256": f["doc_sha256"],
                         "bytes": f["doc_bytes"]},
            "filer_card": f["signer"], "sealer_card": sl["signer"],
            "register_seq": sl["register_seq"],
            "cards": [x["card"] for x in sl["cards"]],
        },
        "test_random": {
            "record_id": HEX(s.record_id), "document_key": HEX(tr["document_key"]),
            "file_nonce": HEX(tr["file_nonce"]), "filing_salt": HEX(tr["filing_salt"]),
            "seal_salt": HEX(tr["seal_salt"]),
            "ephemeral_private": {k: HEX(x["ephemeral_private"])
                                  for k, x in tr["rows"].items()},
        },
        "stored_signatures": {"filing_sig": c["filing_sig"], "seal_sig": c["seal_sig"]},
        "expected": {
            "filing_json": t.canon(f).decode(),
            "filing_digest_to_sign": HEX(t.H("TSS1/sign-filing", t.canon(f))),
            "filing_hash": HEX(tr["filing_hash"]),
            "seal_json": t.canon(sl).decode(),
            "seal_digest_to_sign": HEX(t.H("TSS1/sign-seal", t.canon(sl))),
            "seal_hash": HEX(tr["seal_hash"]),
            "contents_json_sha256": HEX(t.sha256(t.canon(c))),
            "sealed_file": {"sha256": HEX(t.sha256(s.file)), "bytes": len(s.file)},
            "key_rows": {r["card"]: {
                **{k: HEX(tr["rows"][r["card"]][k]) for k in
                   ("info", "ecdh_x", "shared_secret", "key", "base_nonce")},
                "wrapped": HEX(r["wrapped"])} for r in s.rows},
            "slotA": HEX(s.slotA), "slotB": HEX(s.slotB),
        },
    }
    if c["origin_salt"] != c["filing_salt"]:       # not the sealing that filed it
        v["inputs"]["origin_salt"] = c["origin_salt"]
    if carried_from:
        v["inputs"]["filing_carried_from"] = carried_from
    return v


def row_json(r):
    return r and {**r, "wrapped": HEX(r["wrapped"]),
                  "grant_sig": r["grant_sig"] and HEX(r["grant_sig"])}


def refusal_vector(case):
    v = {"id": case.id, "rule": case.rule, "kind": case.kind, "what": case.what}
    if case.kind != "open":
        return {**v, "given": case.given, "expect": case.expect}
    k = case.package
    rid = HEX(k["record_id"])
    v["given"] = {
        "card": case.card.number, "register_seq": case.register[0],
        "doc_no": case.doc_no, "record_id": rid, "version": k["version"],
        "sealed_file": {"from_sealing": case.file_from,
                        "xor_01_at_offset": case.flip,
                        "sha256": HEX(t.sha256(k["sealed_file"]))},
        "key_row": row_json(k["key_row"]),
        "highest_version_seen": case.highest_seen,
        "ledger_our_node": [e for e in case.logs[0] if e["recordId"] == rid],
        "ledger_partner_node": [e for e in case.logs[1] if e["recordId"] == rid],
    }
    v["expect"] = case.expect
    return v


def build():
    rng = w.TestRandom()
    p, check, _ = w.run(rng, quiet=True)
    cases = refusals.build(p)
    assert not check.failed and all(c.run() == c.expect for c in cases)

    step_of = lambda doc, ver: (1 if ver == 1 else 4 if doc == "TSS-26-0151" else
                                3 if (doc, ver) in {("TSS-26-0141", 2),
                                                    ("TSS-26-0143", 2)} else 5)
    steps = []
    for n in range(1, 7):
        seals = []
        for (doc, ver), s in p.seals.items():
            if step_of(doc, ver) == n:
                origin = s.trace["contents"]["filing"]["filed_version"]
                v = seal_vector(p, f"{doc}/v{ver}", s,
                                f"{doc}/v{origin}" if origin != ver else None)
                v["test_random"]["object_name"] = HEX(
                    rng.bytes(f"{doc}/v{ver}/object_name", 16))
                seals.append(v)
        step = {"step": n, "what": w.WHAT[n], "register_seq": 2 if n >= 5 else 1}
        if seals:
            step["sealings"] = seals
        if n == 2:
            step["added_key_rows"] = [{
                "doc_no": d, "version": 1, "card": w.TERRENCE, "granted_by": w.TERESA,
                "document_key_from": f"{d}/v1",
                "test_random": {"ephemeral_private": HEX(tr["ephemeral_private"])},
                "stored_signatures": {"grant_sig": HEX(r["grant_sig"])},
                "expected": {
                    "grant_json": t.canon(r["grant"]).decode(),
                    "grant_digest_to_sign": HEX(t.H("TSS1/sign-grant",
                                                    t.canon(r["grant"]))),
                    **{k: HEX(tr[k]) for k in ("info", "ecdh_x", "shared_secret",
                                               "key", "base_nonce")},
                    "wrapped": HEX(r["wrapped"])},
            } for d, (r, tr) in p.grants.items()]
        if n == 6:
            step["destroyed"] = {
                "doc_no": "TSS-19-0067",
                "key_rows_deleted": sorted(r["card"] for r in
                                           p.seals[("TSS-19-0067", 1)].rows),
                "object_deleted": HEX(rng.bytes("TSS-19-0067/v1/object_name", 16)),
                "ledger_entry_closed": p.closed_now}
        step["ledger_events"] = p.logs[n][len(p.logs[n - 1]):]
        after = {}
        for doc, who in w.expected_access(p, n).items():
            if not who:
                after[doc] = {"can_open": []}
                continue
            ver = max(v for (d, v) in p.seals if d == doc and step_of(d, v) <= n)
            c = p.seals[(doc, ver)].trace["contents"]
            after[doc] = {"can_open": sorted(who), "current": f"{doc}/v{ver}",
                          "doc_sha256": c["filing"]["doc_sha256"],
                          "filed_by": p.cards[c["filing"]["signer"]].holder,
                          "filed_with_card": c["filing"]["signer"]}
        step["after"] = after
        steps.append(step)

    files = p.files
    return {
        "about": {
            "protocol": "TSS1",
            "spec": "Sealing_Protocol_Spec.docx",
            "warning": "TEST VALUES ONLY. Every value under test_random is worked out "
                       "from its name and is known to anyone with this file.",
            "test_random": "Values that must be fresh and random in live use. Feed "
                           "these in to land on the bytes under expected.",
            "stored_signatures": "ECDSA signatures differ on every run on a real card. "
                                 "Verify these, do not try to match them. They are "
                                 "inputs to what follows: filing_hash, seal_hash, the "
                                 "slots and the sealed file all depend on them, so use "
                                 "the stored one and not your own.",
            "expected": "Must match byte for byte.",
            "bytes": "Hex, lower case. Signatures are r then s, 32 bytes each. Points "
                     "are uncompressed, 65 bytes.",
            "_json_fields": "Fields ending in _json hold the exact text that is hashed "
                            "and signed, as UTF-8.",
            "times": "Unix seconds, UTC, from a made-up test clock.",
            "keys_from": "test_cards.json", "documents_from": "sample_documents.zip",
            "after": "State after each step. A card not in can_open is refused.",
            "refusals": "kind open: run the opening steps on what is given and expect "
                        "the code. Rebuild the sealed file from the sealing named in "
                        "from_sealing (in steps or forged_sealings), then XOR the byte "
                        "if an offset is given. The ledger lists hold only the events "
                        "for that record.",
        },
        "constants": {"file_magic": HEX(t.MAGIC), "pad_block": t.PAD_BLOCK,
                      "hpke_suite": "0x0010 / 0x0001 / 0x0002, base mode, empty aad",
                      "pinned_register_key_sha256": p.pin},
        "documents": [{"file_name": n, "sha256": HEX(t.sha256(b)), "bytes": len(b)}
                      for n, b in sorted(files.items())],
        "registers": [{"seq": s, "register_json": txt.decode(),
                       "digest_to_sign": HEX(t.H("TSS1/sign-register", txt)),
                       "stored_signatures": {"register_sig": HEX(sig)}}
                      for s, (txt, sig) in p.registers.items()],
        "steps": steps,
        "forged_sealings": [{"note": "Made only for the refusals",
                             **seal_vector(p, k, s)} for k, s in p.forged.items()],
        "refusals": [refusal_vector(c) for c in cases],
    }


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1
               else Path(__file__).resolve().parent.parent / "test_vectors.json")
    out.write_text(json.dumps(build(), indent=1, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    print("wrote", out.name)
```

## reference\_code/pilot\_data/pilot\_register.xlsx

[Open the file](output/reference_code/pilot_data/pilot_register.xlsx) · Excel workbook, 11 KB

**Sheet: Cards**

| Pilot cards (test set) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Card | Holder | Organization | Role | Status | Issued | Encryption key, slot 9D (SHA-256 of SPKI) | Signing key, slot 9C (SHA-256 of SPKI) | Notes |
| TSS-0200 | Barbara Graham | Turnagain Shareholder Services | Card register sign-off | Active | 2026-11-12 | 7a73120424d55be66f51b508357c31ead98373ebd3cbfea2f58f8755812b5ddc | 487901b4315e98273d0e0f97d1470a1d1761fa41b07473e1591be39c81f27b1b | Signs off the card register. Not a recipient. |
| TSS-0201 | Recovery card | Turnagain Shareholder Services | Recovery | Active | 2026-11-12 | 900ea7022afccd370b0abb93484a17d648595cf8fefd5d1bb37d0840dcb1b362 | none | Safe deposit box. Two officers to take it out. Goes on every document. |
| TSS-0205 | Teresa Dixon | Turnagain Shareholder Services | Records desk - estates | Active | 2026-11-16 | 555e9e1ed781be1c012df7f04f50557189ec190a5d43c64e1b707e117bc35a3a | d9331215e500fbfbdf41998b4b98684527784de9e29cff71a280bb9d68268d46 |   |
| TSS-0206 | James Singh | Turnagain Shareholder Services | Records desk - custodian accounts | Active | 2026-11-16 | fff10b6b767e144ba6cb322b9d1908cfbda4f19f258efe1fcad86b34002aafbd | 5d9c153f7a5e8b665496b58bc5622852bbe054293ba740f87f893a1209ce1b58 |   |
| TSS-0207 | Sanjay Griffin | Turnagain Shareholder Services | IT / ledger | Active | 2026-11-16 | 9eb26d12762d899b4fdc3c3c6049fee8d2ff12dcb8077ac513633e2fe8af6aa2 | 210ce140a53649906684d48351ed61d0f6a586711babd1153871c8d8fa6fe1e8 | For his own logins. IT does not open shareholder documents. |
| TSS-0231 | Opal Aguilar | Ptarmigan Bay Village Corporation | Shareholder relations | Active | 2026-11-30 | 56a1e557f565e920fc11afbf655937da44094ba37c77eaf0559a74835940eadd | 24afe282851ee8d513a8105ec1b99444bd13b437fe4e5f5c5040c8b1c405f2ac | Reported lost in walkthrough step 5 |
| TSS-0232 | Russell Moreno | Sand Island Native Corporation | Shareholder relations | Active | 2026-12-01 | 823b7af040c21cdeca448c4ffbc2744b93761ec73e32c8580adfe100bd2a8fde | 644798d178cd69e02585421af898a84e60cb375441ed56aedea867b18ea733ef |   |
| TSS-0234 | Terrence Friedman | Friedman Law Office | Estate counsel | Active | 2026-12-03 | 001a9764e681a74b09e3c3640ce64c51fcf11d1616833905678a0f9a8c24acb4 | 380f865a6a9fcd8b09face6b49c42e77cd6475a3236fdc12cdf0f08e4c33bd70 |   |
| TSS-0235 | Hector Hansen | Hansen Probate &amp; Trust | Estate counsel | Active | 2026-12-03 | a73954a0b48ac62014e6f82ef666808e055e9da840dc18885030cbb59e9d2254 | 1a11ab4294a1e50f2e89316a0007c75e99f745be45f926aecc163f2925b0db76 | Off matter E-26-014 in walkthrough step 3 |
| TSS-0238 | Opal Aguilar | Ptarmigan Bay Village Corporation | Shareholder relations | Spare | 2026-12-07 | 5218f038d2a248590915a96eed6a5d8537c812b0189b450488083606a98b2c49 | 87bb78a51b19e942b030b7feb48557488fd0d3e2b1500ac6355f8921b1036ca2 | Replacement card. Goes live in walkthrough step 5 |

**Sheet: Documents**

| Pilot documents |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Doc no. | Matter | Corporation | Type | Title | Shareholder no. | Filed | Filed by | Sample file | Notes |
| TSS-26-0141 | E-26-014 | Ptarmigan Bay | TD | Testamentary disposition of stock | 10472 | 2026-10-06 | Teresa Dixon | TSS-26-0141\_stock\_will.pdf |   |
| TSS-26-0142 | E-26-014 | Ptarmigan Bay | DC | Certificate of death | 10472 | 2026-10-13 | Opal Aguilar | TSS-26-0142\_death\_certificate.pdf | Outside counsel do not get this one |
| TSS-26-0143 | E-26-014 | Ptarmigan Bay | AH | Affidavit of heirship | 10472 | 2026-10-20 | Teresa Dixon | TSS-26-0143\_affidavit\_of\_heirship.pdf |   |
| TSS-26-0150 | C-26-031 | Sand Island | BC | Certificate of birth | 20618 | 2026-11-02 | Russell Moreno | TSS-26-0150\_birth\_certificate.pdf |   |
| TSS-26-0151 | C-26-031 | Sand Island | CD | Custodian designation | 20618 | 2026-11-02 | James Singh | TSS-26-0151\_custodian\_designation.pdf | Corrected form came in 2026-12-01, see step 4 |
| TSS-26-0158 | E-26-022 | Sand Island | BC | Certificate of birth | 20533 | 2026-11-17 | Teresa Dixon | TSS-26-0158\_birth\_certificate.pdf | Same scan as TSS-26-0150, filed again for the parent's estate |
| TSS-19-0067 | C-19-006 | Sand Island | CR | Custodian account release | 20377 | 2019-12-09 | James Singh | TSS-19-0067\_custodian\_release.pdf | Keep-until date 2026-12-09 |

**Sheet: Access at start**

| Who may open what at step 1. Blank means no. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Doc no. | Teresa Dixon | James Singh | Opal Aguilar | Russell Moreno | Terrence Friedman | Hector Hansen | Recovery card |
| TSS-26-0141 | Yes |   | Yes |   |   | Yes | Yes |
| TSS-26-0142 | Yes |   | Yes |   |   |   | Yes |
| TSS-26-0143 | Yes |   | Yes |   |   | Yes | Yes |
| TSS-26-0150 |   | Yes |   | Yes |   |   | Yes |
| TSS-26-0151 |   | Yes |   | Yes |   |   | Yes |
| TSS-26-0158 | Yes |   |   | Yes | Yes |   | Yes |
| TSS-19-0067 |   | Yes |   | Yes |   |   | Yes |

**Sheet: Walkthrough**

| Pilot walkthrough. Run in order. |   |   |   |
|---|---|---|---|
| Step | What happens | Documents | Done by |
| 1 | Seal and share all seven documents as listed on the Documents and Access at start tabs. | All seven | Whoever is listed under Filed by |
| 2 | Terrence Friedman takes over as counsel on E-26-014 and is given the two documents counsel may see. | TSS-26-0141, TSS-26-0143 | Teresa Dixon |
| 3 | Hector Hansen comes off E-26-014. | TSS-26-0141, TSS-26-0143 | Teresa Dixon |
| 4 | Corrected custodian designation replaces the first one. Same people may open it. | TSS-26-0151 | James Singh |
| 5 | Opal Aguilar reports card TSS-0231 lost. TSS-0238 goes live in its place. She keeps access to everything she had. | Every document she can open | Teresa Dixon |
| 6 | Keep-until date has passed. Document is destroyed. | TSS-19-0067 | James Singh |

## reference\_code/pilot\_data/sample\_documents.zip

[Open the file](output/reference_code/pilot_data/sample_documents.zip) · ZIP archive, 14 KB

```
TSS-26-0141_stock_will.pdf  (2,981 bytes)
TSS-26-0142_death_certificate.pdf  (2,775 bytes)
TSS-26-0143_affidavit_of_heirship.pdf  (2,888 bytes)
TSS-26-0150_birth_certificate.pdf  (2,578 bytes)
TSS-26-0151_custodian_designation.pdf  (2,866 bytes)
TSS-26-0151_custodian_designation_corrected.pdf  (2,932 bytes)
TSS-26-0158_birth_certificate.pdf  (2,578 bytes)
TSS-19-0067_custodian_release.pdf  (2,738 bytes)
```

## reference\_code/pilot\_data/test\_cards.json

[Open the file](output/reference_code/pilot_data/test_cards.json) · JSON data, 12 KB

```
{
  "note": "TEST KEYS ONLY. Stand-ins for the cards listed on the Cards tab of pilot_register.xlsx. Live cards never export a private key.",
  "made": "2026-12-08",
  "cards": [
    {
      "card": "TSS-0200",
      "holder": "Barbara Graham",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "0497eeb3c8e939f835f5c2fbc8ebd23a674749835c14e6678d972bb5e6865cb0d744933c63e5d94ee09cdeacce68793c6a51cdbec985d1c173fdcc5200fe2b4783",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgk3OGlYrugnY+PHY0\nxogg/XtRwR/UYkBEEr7P/LcXQfqhRANCAASX7rPI6Tn4NfXC+8jr0jpnR0mDXBTm\nZ42XK7Xmhlyw10STPGPl2U7gnN6szmh5PGpRzb7JhdHBc/3MUgD+K0eD\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "7a73120424d55be66f51b508357c31ead98373ebd3cbfea2f58f8755812b5ddc"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "042f0ba50d8a3f1a32da2d6d8b52757af26a9a8d9b521741d2ef36b8c2379cbf08b182ffc0357c101832fe2ef5ae9c4395917b4f5d27edf9bbb9076f39181c6202",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgjRloLDgYsDEQ5OEq\n0rSEZxVGP704tpyfVPQ+BcYe3vKhRANCAAQvC6UNij8aMtotbYtSdXryapqNm1IX\nQdLvNrjCN5y/CLGC/8A1fBAYMv4u9a6cQ5WRe09dJ+35u7kHbzkYHGIC\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "487901b4315e98273d0e0f97d1470a1d1761fa41b07473e1591be39c81f27b1b"
      }
    },
    {
      "card": "TSS-0201",
      "holder": "Recovery card",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04a5990caabdb2fb73c3c37eb043a0db2a16b5c0ceb84748f8e50b9aaa6d203295c6752e9b0031368b385686ef7de93c840f4f688b465c57a92705d307b5e7c3f6",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgG5d/3dDPn/4qKxOw\n1PBkFjGnZhGi+t7Yo/vPebr2sQGhRANCAASlmQyqvbL7c8PDfrBDoNsqFrXAzrhH\nSPjlC5qqbSAylcZ1LpsAMTaLOFaG733pPIQPT2iLRlxXqScF0we158P2\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "900ea7022afccd370b0abb93484a17d648595cf8fefd5d1bb37d0840dcb1b362"
      }
    },
    {
      "card": "TSS-0205",
      "holder": "Teresa Dixon",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04cabc5a2908b7e1a1e3a3abbcfb6e67a279c1bbde1f2b960028007f7918456ba69da8d6b81aedb58253aeed8e7204d80ab0575ec75ddf2c193b14e2c1097811a5",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgF2F9tZAqSJp0kOKy\nszTIQ4u0MO9rPLZcMc20ETHD5HihRANCAATKvFopCLfhoeOjq7z7bmeiecG73h8r\nlgAoAH95GEVrpp2o1rga7bWCU67tjnIE2AqwV17HXd8sGTsU4sEJeBGl\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "555e9e1ed781be1c012df7f04f50557189ec190a5d43c64e1b707e117bc35a3a"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04cc57be20c94e8e0786dfc120193badcacc1b628f0a2d7ea8d06440bba70fac685be1bd7d46ef0d525e2ef15b1b6f31d59609d140b0f2c281533eac30a76723d9",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgrQZCbmShVzDSxqUT\nVtVYMdAIMlWn3pVx2Hv/hJp4PTWhRANCAATMV74gyU6OB4bfwSAZO63KzBtijwot\nfqjQZEC7pw+saFvhvX1G7w1SXi7xWxtvMdWWCdFAsPLCgVM+rDCnZyPZ\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "d9331215e500fbfbdf41998b4b98684527784de9e29cff71a280bb9d68268d46"
      }
    },
    {
      "card": "TSS-0206",
      "holder": "James Singh",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "047e1f03fa9489870b6b2412c49b0fb62cb2a818964a8d3188baf711c5a9e5368b8af7e4b229fdb616317e23309a668a7e4f7949645d5beff563557bcb4e6526a2",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg4ZNZ9m1zN++1r/wx\n9r4QNFrBk/s0NZ1f0TYcsENrSeShRANCAAR+HwP6lImHC2skEsSbD7YssqgYlkqN\nMYi69xHFqeU2i4r35LIp/bYWMX4jMJpmin5PeUlkXVvv9WNVe8tOZSai\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "fff10b6b767e144ba6cb322b9d1908cfbda4f19f258efe1fcad86b34002aafbd"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04a2490c0c9034a1ef573703c3b4f9f320e6a590845f18ccee0a9a8b591667698bce07e72885ca8405461bc49f2d97781c05e7d29a9bb18fee77338ffa849a8031",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg+UX4JxMzHneb782y\nzU3ye4t2RxwaXZQ4sTLlqV6AOCuhRANCAASiSQwMkDSh71c3A8O0+fMg5qWQhF8Y\nzO4KmotZFmdpi84H5yiFyoQFRhvEny2XeBwF59Kam7GP7nczj/qEmoAx\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "5d9c153f7a5e8b665496b58bc5622852bbe054293ba740f87f893a1209ce1b58"
      }
    },
    {
      "card": "TSS-0207",
      "holder": "Sanjay Griffin",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04a1f70368f1305f6d02d8cc5d1d941b7506cf9bc752bd3e0800d28739d25e21f75e05f5c96c9770ce88d37a3f98d60d7d88727098c0a1861ce24d8d574e9d569f",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgMjrUC3nCWkR6t1ug\nYh8ejffzoe//pFWLC1mmW5/Iu1qhRANCAASh9wNo8TBfbQLYzF0dlBt1Bs+bx1K9\nPggA0oc50l4h914F9clsl3DOiNN6P5jWDX2IcnCYwKGGHOJNjVdOnVaf\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "9eb26d12762d899b4fdc3c3c6049fee8d2ff12dcb8077ac513633e2fe8af6aa2"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04195a16b651d6958dcb8c86ecd1f46903e8c0fce893dd477e57a38b3fad2f46e298448f64d67a320a68233cb324b563d7b2a4a99958c9e0c096a5ed503789554a",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgGnlGaxWh8qj9rpmy\n+mb9Rsp4MN2ksAnNvbxmLeDGmFahRANCAAQZWha2UdaVjcuMhuzR9GkD6MD86JPd\nR35Xo4s/rS9G4phEj2TWejIKaCM8syS1Y9eypKmZWMngwJal7VA3iVVK\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "210ce140a53649906684d48351ed61d0f6a586711babd1153871c8d8fa6fe1e8"
      }
    },
    {
      "card": "TSS-0231",
      "holder": "Opal Aguilar",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04b5389ed559d3b71f79d863fad32abd8ee356de62d847370dd4e46487d61df03b738705c92bbed5338ba0de85457003794c2db54d54cd50179f35b2312daa4edc",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgy74+Q1i37dYehr4n\nP+BAHvKGhPVTT4T28jVk7GM6SOihRANCAAS1OJ7VWdO3H3nYY/rTKr2O41beYthH\nNw3U5GSH1h3wO3OHBckrvtUzi6DehUVwA3lMLbVNVM1QF581sjEtqk7c\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "56a1e557f565e920fc11afbf655937da44094ba37c77eaf0559a74835940eadd"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "047bc1a93ae8c4194ce3f37552e7e012dfe69e43683d36b4bd0949d2e9079c75cb1f570c619c74782f97a1a9b92cb080e1d47c891556bafb24dc729d149dff4f12",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgfZq705+2f/00qz6f\nJUkjCXXpYJb5Xyxtozxb2Q7cO7uhRANCAAR7wak66MQZTOPzdVLn4BLf5p5DaD02\ntL0JSdLpB5x1yx9XDGGcdHgvl6GpuSywgOHUfIkVVrr7JNxynRSd/08S\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "24afe282851ee8d513a8105ec1b99444bd13b437fe4e5f5c5040c8b1c405f2ac"
      }
    },
    {
      "card": "TSS-0232",
      "holder": "Russell Moreno",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "046dda59f7ffaf3b84341281d76333558d3033012a08a877e015a60beff70223bb4203b966b00004ad101a9c7049b27b59a1dde7bec37ac231d41a09161eb46fab",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgzr8uk6px8v1Hdbhu\n/oj7Q4pE4kjo99I4GFSZ3cZ6MNOhRANCAARt2ln3/687hDQSgddjM1WNMDMBKgio\nd+AVpgvv9wIju0IDuWawAAStEBqccEmye1mh3ee+w3rCMdQaCRYetG+r\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "823b7af040c21cdeca448c4ffbc2744b93761ec73e32c8580adfe100bd2a8fde"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04502d52bcfef3ec3b21d19a0c98e3b420b5b59e8a36ea31be78453d4bf15723718851d8ac2dca362ce282bc7423fcc952d60e3db5114196c724caebbb00a898e6",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgG/t40qZj4vHIZ0Dt\nnd7UOrIxz3OEnWyjCLtXtjbb7BuhRANCAARQLVK8/vPsOyHRmgyY47QgtbWeijbq\nMb54RT1L8VcjcYhR2KwtyjYs4oK8dCP8yVLWDj21EUGWxyTK67sAqJjm\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "644798d178cd69e02585421af898a84e60cb375441ed56aedea867b18ea733ef"
      }
    },
    {
      "card": "TSS-0234",
      "holder": "Terrence Friedman",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04ba77fb842ac95ca1a30bc9e820a1ac7f62fcd90385b2c561170007fda5e90fd5f998858325ef5077ffb172a00cb1f556b8f9cb3f1bb62ed79d2571562df39782",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgp+wDBWWtjAD4i7Kl\nJWj+VwtZUwdKY+fJkELHV7JU1zGhRANCAAS6d/uEKslcoaMLyeggoax/YvzZA4Wy\nxWEXAAf9pekP1fmYhYMl71B3/7FyoAyx9Va4+cs/G7Yu150lcVYt85eC\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "001a9764e681a74b09e3c3640ce64c51fcf11d1616833905678a0f9a8c24acb4"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04879b3fe2896eb49e536b2b79f1303f5418c7c732101b3b78da5baaf24c0b3fd9da49647490738d71e69a8aa242e2f6922a2aa39e335052c585c052cbb2ea8ca8",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg6MQLuvOn0m27UN8l\n3Dhwg5KOnjxTk/D4FxXY4778XDChRANCAASHmz/iiW60nlNrK3nxMD9UGMfHMhAb\nO3jaW6ryTAs/2dpJZHSQc41x5pqKokLi9pIqKqOeM1BSxYXAUsuy6oyo\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "380f865a6a9fcd8b09face6b49c42e77cd6475a3236fdc12cdf0f08e4c33bd70"
      }
    },
    {
      "card": "TSS-0235",
      "holder": "Hector Hansen",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04bae8ecb8f36490b2bc9c926dde80b1d7edee34acda1a9b65608b08cb06386a44fd45427a333e0106e5e9963ace22753f6415fa08780a075078339ccfdcdf6884",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgs+Wt8cnLrNS3Shwz\n8uFPX9HrAcK7Q2ooSy75NjTaQqahRANCAAS66Oy482SQsryckm3egLHX7e40rNoa\nm2VgiwjLBjhqRP1FQnozPgEG5emWOs4idT9kFfoIeAoHUHgznM/c32iE\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "a73954a0b48ac62014e6f82ef666808e055e9da840dc18885030cbb59e9d2254"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "041192372fce9852f33bf456a04859e9fb2d9187c6ee6786552bf30246833849e8a751f2ecc199424c00eefdb61d6d504c7a2a3bd1ab454983fac7ea8a99c16c11",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgjZBVlS/Z3ue7LOg7\nTwmosuYc2s4RjcoRZifBbknyMNmhRANCAAQRkjcvzphS8zv0VqBIWen7LZGHxu5n\nhlUr8wJGgzhJ6KdR8uzBmUJMAO79th1tUEx6KjvRq0VJg/rH6oqZwWwR\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "1a11ab4294a1e50f2e89316a0007c75e99f745be45f926aecc163f2925b0db76"
      }
    },
    {
      "card": "TSS-0238",
      "holder": "Opal Aguilar",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04ab3ff977d2980d00c1eb9a16a0b097068cab2ffc23c1df2f8a3b0ee656c8209ce02e81c8c199a6f5f36e0a624d17cbdf6510582f97f99b6366371390cc316a77",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgo6BblhXPB3ZOg5th\nhidUJtOfPdqxlCFU71DXqAfMfxehRANCAASrP/l30pgNAMHrmhagsJcGjKsv/CPB\n3y+KOw7mVsggnOAugcjBmab1824KYk0Xy99lEFgvl/mbY2Y3E5DMMWp3\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "5218f038d2a248590915a96eed6a5d8537c812b0189b450488083606a98b2c49"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04d73a72fcf6e271ffe2473a5245921472ea5c1e49ba79c0465eddee7e73086008253fb368b8ebb9a2c09880511c16ec4fdcbd6ad20c66c150f9a247c603b27f70",

… (the rest is in the original file)
```

## reference\_code/README.md

[Open the file](output/reference_code/README.md) · text, 1 KB

# TSS1 reference code

Needs Python 3.11+, `cryptography`, and `openpyxl` (only to read the pilot register).

| Run | What it does |
|---|---|
| `python walkthrough.py` | The six steps, with who can open what after each, then the attempts that must be refused. Exit code 0 if every check passes. `--test` uses the fixed values in `test_vectors.json` |
| `python check_vectors.py` | Rebuilds every value in `../test_vectors.json` without using `tss_seal.py` |
| `python make_vectors.py` | Writes `../test_vectors.json` again (same bytes each time) |
| `python tests.py` | HPKE against the library's own, a lost desk card, 14 people, 180 MB |

| File | |
|---|---|
| `tss_seal.py` | The protocol. Reuse this |
| `fakes.py` | In-memory cards, ledger, file host and key shelf. Replace these |
| `refusals.py` | The attempts that must be refused |
| `pilot_data/` | Copies of the pilot register, test cards and sample PDFs |

Not for live use as is: `TestRandom` in `walkthrough.py` gives known values, and the
fake card signs with RFC 6979 so that the vectors come out the same each time.

## reference\_code/refusals.py

[Open the file](output/reference_code/refusals.py) · Python code, 13 KB

```
"""
The attempts that must be refused. walkthrough.py runs them and
make_vectors.py writes them into test_vectors.json.

Each is built from a finished walkthrough. "IT" below means anyone who controls
the API, the stores and the relayer.
"""

from dataclasses import dataclass, field

import fakes
import tss_seal as t
from walkthrough import (HECTOR, JAMES, LOST_AT, NEW_OPAL, OLD_OPAL, RUSSELL,
                         SANJAY, TERESA, TERRENCE, TIMES)


@dataclass
class OpenCase:
    """Someone asks for a document and the API hands back `package`."""
    id: str
    rule: str
    what: str
    expect: str
    card: object
    register: tuple            # (seq, Register)
    logs: list                 # [our node's log, partner node's log]
    doc_no: str
    package: dict
    file_from: str             # id of the sealing the file came from
    flip: int = None           # offset of one byte changed (XOR 0x01)
    highest_seen: int = None
    kind = "open"

    def run(self):
        seen = None
        if self.highest_seen:
            seen = {self.package["record_id"].hex(): self.highest_seen}
        try:
            t.open_document(self.card, self.register[1], self.logs, self.doc_no,
                            self.package, seen)
        except t.Refused as e:
            return e.code
        return "OPENED"


@dataclass
class OtherCase:
    """kind register, wrap or ledger. given is plain JSON data."""
    id: str
    rule: str
    what: str
    expect: str
    kind: str
    given: dict
    call: object = field(repr=False, default=None)

    def run(self):
        try:
            self.call()
        except (t.Refused, fakes.ContractError) as e:
            return getattr(e, "code", None) or e.name
        return "ACCEPTED"


class LyingCard:
    """Signs with its own key but claims to be another card."""
    def __init__(self, real, claims):
        self.number, self.sig_fp, self.sign = claims.number, claims.sig_fp, real.sign


def build(p):
    """p: a Pilot that has finished step 6. Sets p.forged: id -> Sealed."""
    cards, rng = p.cards, p.rng
    regs = {s: t.Register(txt, sig, p.pin) for s, (txt, sig) in p.registers.items()}
    reg1, reg2 = (1, regs[1]), (2, regs[2])
    A, DC, AH, CD, CR = ("TSS-26-0141", "TSS-26-0142", "TSS-26-0143",
                         "TSS-26-0151", "TSS-19-0067")
    p.forged, cases = {}, []

    def row_of(sealed, card_no):
        return next((r for r in sealed.rows if r["card"] == card_no), None)

    def pack(sealed, card_no, row="own", flip=None):
        data = sealed.file
        if flip is not None:
            data = data[:flip] + bytes([data[flip] ^ 1]) + data[flip + 1:]
        return {"record_id": sealed.record_id, "version": sealed.version,
                "sealed_file": data,
                "key_row": row_of(sealed, card_no) if row == "own" else row}

    def log(step, *extra):
        """Both nodes' logs after a step, plus entries written by IT."""
        events = p.logs[step] + [
            {"event": "Recorded", "recordId": s.record_id.hex(),
             "version": s.version, "slotA": s.slotA.hex(), "slotB": s.slotB.hex(),
             "recordedAt": when} for s, when in extra]
        return [events, list(events)]

    def opens(n, rule, what, expect, card, reg, logs, doc_no, package, file_from, **k):
        cases.append(OpenCase(f"R{n:02}", rule, what, expect, cards[card], reg, logs,
                              doc_no, package, file_from, **k))

    def other(n, rule, kind, what, expect, given, call):
        cases.append(OtherCase(f"R{n:02}", rule, what, expect, kind, given, call))

    s = p.seals
    a1, a2, a3, dc1 = s[(A, 1)], s[(A, 2)], s[(A, 3)], s[(DC, 1)]
    ah2, cd1, cd2, cr1 = s[(AH, 2)], s[(CD, 1)], s[(CD, 2)], s[(CR, 1)]

    # ---- 3.1 and 3.6: people who are not, or are no longer, on the document
    opens(1, "3.1", "Hector, as counsel, asks for the death certificate",
          "NO_KEY_ROW", HECTOR, reg1, log(1), DC, pack(dc1, HECTOR), f"{DC}/v1")
    opens(2, "3.1", "Hector is handed Teresa's key row for it", "KEY_ROW_FAILS",
          HECTOR, reg1, log(1), DC, pack(dc1, HECTOR, row_of(dc1, TERESA)), f"{DC}/v1")
    opens(3, "3.6", "Hector, taken off, uses the old key row he kept",
          "KEY_ROW_FAILS", HECTOR, reg1, log(3), A,
          pack(a2, HECTOR, row_of(a1, HECTOR)), f"{A}/v2")
    opens(4, "3.6", "Hector re-wraps the old key he kept for the new version",
          "FILE_FAILS", HECTOR, reg1, log(3), A, pack(a2, HECTOR, t.key_row(
              a2.record_id, 2, regs[1].cards[HECTOR], a1.trace["document_key"], rng,
              "R04")), f"{A}/v2")
    opens(5, "3.7", "The lost card is used with the old key row",
          "KEY_ROW_FAILS", OLD_OPAL, reg2, log(5), A,
          pack(a3, OLD_OPAL, row_of(a2, OLD_OPAL)), f"{A}/v3")

    # ---- 3.3: wrong, altered, swapped or old papers
    opens(6, "3.3", "One byte of the sealed file is changed", "FILE_FAILS", TERESA,
          reg1, log(3), A, pack(a2, TERESA, flip=5000), f"{A}/v2", flip=5000)
    other_file = pack(a2, TERESA)
    other_file["sealed_file"] = ah2.file
    opens(7, "3.3", "The affidavit's file is served in place of the will",
          "FILE_FAILS", TERESA, reg1, log(3), A, other_file, f"{AH}/v2")
    opens(8, "3.3", "The whole affidavit record is served in place of the will",
          "WRONG_DOCUMENT", TERESA, reg1, log(3), A, pack(ah2, TERESA), f"{AH}/v2")
    opens(9, "3.3", "The first custodian form is served after the corrected one",
          "NOT_CURRENT", RUSSELL, reg1, log(4), CD, pack(cd1, RUSSELL), f"{CD}/v1")
    opens(10, "3.3", "Same, and our node also hides the new ledger entry",
          "LEDGER_DISAGREES", RUSSELL, reg1, [p.logs[3], p.logs[4]], CD,
          pack(cd1, RUSSELL), f"{CD}/v1")
    opens(11, "3.3", "Same, both nodes behind, but this client has seen version 2",
          "NOT_CURRENT", RUSSELL, reg1, log(3), CD, pack(cd1, RUSSELL), f"{CD}/v1",
          highest_seen=2)

    # ---- Forged sealings. Someone who could once open the document helps IT.
    def forge(name, opened_from, signer, version, filing=None, filing_sig=None,
              origin_salt=None, register=regs[1], document=None, seal_cards=None):
        c = opened_from.trace["contents"]
        doc = document or p.files[c["filing"]["file_name"]]
        f = t._seal(register, signer, opened_from.record_id, version,
                    filing or c["filing"], filing_sig or bytes.fromhex(c["filing_sig"]),
                    origin_salt or bytes.fromhex(c["origin_salt"]), doc,
                    seal_cards or [x["card"] for x in c["seal"]["cards"]], rng, name)
        p.forged[name] = f
        return f

    f = forge("F1", cd1, cards[SANJAY], 3)
    opens(12, "3.3", "IT puts the first form back as version 3, signed by IT's card",
          "SIGNER_NOT_ALLOWED", RUSSELL, reg1, log(4, (f, TIMES[4] + 600)), CD,
          pack(f, RUSSELL), "F1")
    f = forge("F2", cd1, LyingCard(cards[SANJAY], cards[JAMES]), 3)
    opens(13, "3.3", "Same, claiming to be James", "BAD_SIGNATURE", RUSSELL, reg1,
          log(4, (f, TIMES[4] + 600)), CD, pack(f, RUSSELL), "F2")
    f = forge("F3", cd1, cards[RUSSELL], 3)
    opens(14, "3.3", "A listed reader who is not on the desk re-seals the first form",
          "SIGNER_NOT_ALLOWED", JAMES, reg1, log(4, (f, TIMES[4] + 600)), CD,
          pack(f, JAMES), "F3")
    real = p.logs[3]
    moved = [dict(e) for e in real]
    moved[-1]["slotB"] = a1.slotB.hex()
    opens(15, "3.3", "The ledger entry for this version holds other values",
          "SLOT_MISMATCH", TERESA, reg1, [moved, list(moved)], AH,
          pack(ah2, TERESA), f"{AH}/v2")

    # ---- 3.4: who filed it
    c = dc1.trace["contents"]["filing"]
    claim = {**c, "doc_no": "TSS-26-0199", "record_id": t.H("R16 record").hex()}
    liar = LyingCard(cards[SANJAY], cards[OLD_OPAL])
    f = t._seal(regs[1], liar, bytes.fromhex(claim["record_id"]), 1, claim,
                liar.sign(t.H("TSS1/sign-filing", t.canon(claim))), None,
                p.files[c["file_name"]], [TERESA, OLD_OPAL, "TSS-0201"], rng, "F4")
    p.forged["F4"] = f
    opens(16, "3.4", "A paper is filed in Opal's name without her card",
          "BAD_SIGNATURE", TERESA, reg1, log(1, (f, TIMES[1] + 900)), "TSS-26-0199",
          pack(f, TERESA), "F4")
    claim = {**c, "doc_no": "TSS-26-0198", "record_id": t.H("R17 record").hex()}
    thief = cards[OLD_OPAL]
    f = t._seal(regs[1], thief, bytes.fromhex(claim["record_id"]), 1, claim,
                thief.sign(t.H("TSS1/sign-filing", t.canon(claim))), None,
                p.files[c["file_name"]], [TERESA, OLD_OPAL, "TSS-0201"], rng, "F5")
    p.forged["F5"] = f
    opens(17, "3.7", "Opal's lost card files a paper after it was reported",
          "SIGNER_NOT_VALID_THEN", TERESA, reg2, log(5, (f, LOST_AT + 3600)),
          "TSS-26-0198", pack(f, TERESA), "F5")
    claim = {**c, "filed_version": 1, "file_name": p.documents[DC]["Sample file"],
             "title": "Certificate of death, altered"}
    f = forge("F6", s[(DC, 2)], cards[TERESA], 3, claim,
              thief.sign(t.H("TSS1/sign-filing", t.canon(claim))), register=regs[2])
    opens(18, "3.7", "The lost card signs a changed filing and it is passed off as "
          "the one recorded at version 1", "SLOT_MISMATCH", NEW_OPAL, reg2,
          log(5, (f, TIMES[5] + 900)), DC, pack(f, NEW_OPAL), "F6")

    # ---- 3.5: adding people is for the desk
    sneaky = t.key_row(dc1.record_id, 1, regs[1].cards[TERRENCE],
                       dc1.trace["document_key"], rng, "R19")
    opens(19, "3.1", "A key row is slipped in for Terrence with no desk grant",
          "NOT_LISTED", TERRENCE, reg1, log(1), DC, pack(dc1, TERRENCE, sneaky),
          f"{DC}/v1")
    g = {"type": "tss.grant", "v": 1, "record_id": dc1.record_id.hex(), "version": 1,
         "card": TERRENCE, "card_key": cards[TERRENCE].enc_fp,
         "signer": OLD_OPAL, "signer_key": cards[OLD_OPAL].sig_fp}
    granted = {**sneaky, "grant": g,
               "grant_sig": cards[OLD_OPAL].sign(t.H("TSS1/sign-grant", t.canon(g)))}
    opens(20, "3.1", "Same, with a grant signed by Opal, who is not on the desk",
          "NOT_LISTED", TERRENCE, reg1, log(1), DC, pack(dc1, TERRENCE, granted),
          f"{DC}/v1")

    # ---- 3.8: destroyed
    opens(21, "3.8", "A saved key row and the vendor's backup after destruction",
          "RECORD_CLOSED", JAMES, reg2, log(6), CR, pack(cr1, JAMES), f"{CR}/v1")

    # ---- Card register
    text1, sig1 = p.registers[1]
    bad = text1.replace(b'"status":"spare"', b'"status":"active"')
    other(22, "3.1", "register", "IT edits the card register", "BAD_REGISTER",
          {"text_edit": {"of_register_seq": 1, "replace": '"status":"spare"',
                         "with": '"status":"active"'}, "signature": sig1.hex()},
          lambda: t.Register(bad, sig1, p.pin))
    it_sig = cards[SANJAY].sign(t.H("TSS1/sign-register", bad))
    other(23, "3.1", "register", "Same, signed again with IT's card", "BAD_REGISTER",
          {"text_edit": {"of_register_seq": 1, "replace": '"status":"spare"',
                         "with": '"status":"active"'}, "signature": it_sig.hex()},
          lambda: t.Register(bad, it_sig, p.pin))
    other(24, "3.7", "register", "The register from before the lost card is served "
          "again to a client that has loaded number 2", "STALE_REGISTER",
          {"register_seq": 1, "minimum_seq": 2},
          lambda: t.Register(text1, sig1, p.pin, 2))
    opens(25, "3.7", "Same, to a client that has not: the sealing names register 2",
          "STALE_REGISTER", TERESA, reg1, log(5), A, pack(a3, TERESA), f"{A}/v3")

    # ---- Who may be given a key row
    for n, seq, card, why in ((26, 1, NEW_OPAL, "a spare card before it goes live"),
                              (27, 2, OLD_OPAL, "a card reported lost"),
                              (28, 1, SANJAY, "IT's card"),
                              (29, 1, "TSS-0200", "the register sign-off card")):
        other(n, "3.1", "wrap", f"Adding {why}", "CARD_NOT_ELIGIBLE",
              {"register_seq": seq, "card": card},
              lambda seq=seq, card=card: regs[seq].holder_card(card))

    # ---- Contract rules
    def ledger_case(n, what, expect, doc_no, call, **args):
        led = fakes.Ledger()
        led.latest = {bytes.fromhex(r): dict(e) for r, e in last.items()}
        rid = p.office.record_ids[doc_no] if doc_no else t.H("never recorded")
        sender = args.pop("sender", "relayer")
        given = {"call": call, "record_id": rid.hex(), "sender": sender, **args,
                 "entry_before": last.get(rid.hex(), {"version": 0, "closed": False})}
        zero = bytes(32)
        run = ((lambda: led.close(rid, sender)) if call == "close" else
               (lambda: led.record(rid, args["version"], zero, zero, sender)))
        other(n, "contract", "ledger", what, expect, given, run)

    last = {}
    for e in p.logs[6]:
        x = last.setdefault(e["recordId"], {"version": 0, "closed": False})
        if e["event"] == "Closed":
            x["closed"] = True
        else:
            x["version"] = e["version"]
    ledger_case(30, "Version skipped", "WrongVersion", CD, "record", version=4)
    ledger_case(31, "Version written twice", "WrongVersion", CD, "record", version=2)
    ledger_case(32, "New version of a destroyed document", "RecordClosed", CR,
                "record", version=2)
    ledger_case(33, "Destroyed twice", "RecordClosed", CR, "close")
    ledger_case(34, "Closing a record that was never made", "UnknownRecord", None,
                "close")
    ledger_case(35, "Anyone but the relayer writes", "NotRelayer", CD, "record",
                version=3, sender="someone else")
    return cases
```

## reference\_code/tests.py

[Open the file](output/reference_code/tests.py) · Python code, 4 KB

```
"""
Checks outside the six steps:  python tests.py
  - the key-row code against cryptography's own HPKE, both ways
  - a records-desk card lost: recovery card plus the other desk member
  - fourteen people on one document
  - the ledger close held back when its timing would give the type away
  - speed with the largest estate packet (180 MB)
"""

import os
import time

from cryptography.hazmat.primitives.asymmetric import ec

import fakes
import tss_seal as t
import walkthrough as w


def test_hpke():
    try:
        from cryptography.hazmat.primitives import hpke
    except ImportError:
        return "skipped, this cryptography version has no HPKE module"
    suite = hpke.Suite(hpke.KEM.P256, hpke.KDF.HKDF_SHA256, hpke.AEAD.AES_256_GCM)
    card = w.Pilot().cards[w.TERESA]
    for i in range(50):
        info, dek = os.urandom(i), os.urandom(32)
        wrapped = t.wrap_key(dek, card.enc_point, info, ec.generate_private_key(t.P256))
        assert suite.decrypt(wrapped, card._enc, info) == dek
        assert t.unwrap_key(card, suite.encrypt(dek, card._enc.public_key(), info),
                            info) == dek
    return "50 each way"


def test_desk_card_lost():
    """Teresa's card is lost. She is the only desk member on 0141, so the
    recovery card opens it and James signs. Her spare is not issued yet."""
    p = w.Pilot()
    p.step1(), p.step2()
    p.make_register(2, {w.TERESA: {"status": "lost", "lost_at": w.TIMES[3] - 60}})
    p.ledger.now = w.TIMES[3]
    doc = "TSS-26-0141"
    p.office.drop_person(doc, w.TERESA)
    opened = p.open(w.RECOVERY, doc)
    # Terrence's grant was signed by the lost card, so the list no longer
    # vouches for him: James confirms the list by hand.
    on_list = t.access_list(p.register, opened, p.office.rows_for(doc))
    assert w.TERRENCE not in on_list
    s = t.reseal(p.register, p.cards[w.JAMES], opened,
                 set(on_list) - {w.TERESA} | {w.TERRENCE})
    p.publish(doc, s, "x")
    for c in (w.RECOVERY, w.OLD_OPAL, w.HECTOR, w.TERRENCE):
        o = p.open(c, doc)
        assert (o.filed_by, o.sealed_by) == ("Teresa Dixon", "James Singh")
    for c in (w.TERESA, w.JAMES):
        try:
            p.open(c, doc)
            raise AssertionError
        except t.Refused as e:
            assert e.code == "NO_KEY_ROW"
    return "filer still shows as Teresa, sealed by James"


def test_fourteen():
    p = w.Pilot()
    reg, people = p.register, []
    for i in range(14):
        k = ec.generate_private_key(t.P256)
        n = f"TSS-9{i:03}"
        reg.cards[n] = {**reg.cards[w.TERRENCE], "card": n,
                        "enc_key": t.point_bytes(k.public_key()).hex()}
        people.append(n)
    s = t.seal_new(reg, p.cards[w.TERESA], os.urandom(32), 1, p.details("TSS-26-0141"),
                   b"x" * 1000, people + [w.RECOVERY, w.TERESA])
    assert len(s.rows) == 16
    return f"{len(s.rows)} key rows, {len(s.rows[0]['wrapped'])} bytes each"


def test_close_held():
    p = w.Pilot()
    p.step1()
    p.ledger.now += 366 * fakes.DAY
    assert p.office.destroy("TSS-19-0067") is False and not p.ledger.log()[-1:][0][
        "event"] == "Closed"
    try:
        p.open(w.RECOVERY, "TSS-19-0067")
        raise AssertionError
    except t.Refused as e:
        assert e.code == "NO_KEY_ROW"
    return "no Closed event, and the document is still gone"


def test_180_mb():
    p = w.Pilot()
    big = os.urandom(1 << 20) * 180
    doc = "TSS-26-0141"
    rid = p.office.record_ids[doc] = os.urandom(32)
    p.ledger.now = w.TIMES[1]
    a = time.time()
    s = t.seal_new(p.register, p.cards[w.TERESA], rid, 1, p.details(doc), big,
                   p.start[doc])
    b = time.time()
    p.publish(doc, s, "x")
    c = time.time()
    assert p.open(w.HECTOR, doc).document == big
    return f"seal {b - a:.1f} s, open {time.time() - c:.1f} s, transfer not counted"


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            print(f"{name[5:]:<16} ok   {f()}")
```

## reference\_code/tss\_seal.py

[Open the file](output/reference_code/tss_seal.py) · Python code, 24 KB

```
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

… (the rest is in the original file)
```

## reference\_code/walkthrough.py

[Open the file](output/reference_code/walkthrough.py) · Python code, 18 KB

```
"""
Runs the six-step pilot walkthrough and checks, after each step, who can open
what and who cannot.

    python walkthrough.py            normal run, fresh random values
    python walkthrough.py --test     fixed test values, as in test_vectors.json

Exit code 0 means every check passed.

Two tests are made for every card and every document after every step:
  desk client   the normal way in, through the API and all the client's checks
  stolen copy   the card's owner ignores the client. They hold a full copy of
                the file host, key shelf and ledger as they stand now, plus
                every key and key row they were ever given.
"""

import hashlib
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import openpyxl
from cryptography.hazmat.primitives.asymmetric import ec

import fakes
import tss_seal as t

DATA = Path(__file__).resolve().parent / "pilot_data"
RECOVERY, REGISTER_SIGNER = "TSS-0201", "TSS-0200"
OLD_OPAL, NEW_OPAL = "TSS-0231", "TSS-0238"
TERESA, JAMES, SANJAY = "TSS-0205", "TSS-0206", "TSS-0207"
RUSSELL, TERRENCE, HECTOR = "TSS-0232", "TSS-0234", "TSS-0235"
CORRECTED = "TSS-26-0151_custodian_designation_corrected.pdf"

ROLE_CODES = [("Records desk", "desk"), ("Shareholder relations", "corporation"),
              ("Estate counsel", "counsel"), ("Recovery", "recovery"),
              ("IT", "it"), ("Card register", "register")]


def at(text):
    return int(datetime.strptime(text, "%Y-%m-%d %H:%M")
               .replace(tzinfo=timezone.utc).timestamp())


# Test clock, UTC. Made up; all that matters is the order.
TIMES = {1: at("2026-12-08 18:00"), 2: at("2026-12-08 22:00"),
         3: at("2026-12-09 18:00"), 4: at("2026-12-09 20:00"),
         5: at("2026-12-10 18:00"), 6: at("2026-12-10 20:00")}
LOST_AT = at("2026-12-10 17:30")


class TestRandom:
    """FOR TEST VECTORS ONLY. Values anyone can work out from their names."""
    def bytes(self, name, n):
        return hashlib.sha256(b"TSS1 test value|" + name.encode()).digest()[:n]

    def ephemeral(self, name):
        n = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
        x = int.from_bytes(self.bytes(name, 32), "big") % (n - 1) + 1
        return ec.derive_private_key(x, t.P256)


def sheet(book, name):
    rows = list(book[name].iter_rows(min_row=3, values_only=True))
    return [dict(zip(rows[0], r)) for r in rows[1:] if r[0] is not None]


class Pilot:
    def __init__(self, rng=None):
        self.rng = rng or t.SystemRandom()
        self.cards = fakes.load_cards(DATA / "test_cards.json")
        book = openpyxl.load_workbook(DATA / "pilot_register.xlsx")
        self.card_rows = sheet(book, "Cards")
        self.documents = {r["Doc no."]: r for r in sheet(book, "Documents")}
        with zipfile.ZipFile(DATA / "sample_documents.zip") as z:
            self.files = {n: z.read(n) for n in z.namelist()}
        self.by_name = {r["Holder"]: r["Card"] for r in reversed(self.card_rows)}
        self.start = {r["Doc no."]: {self.by_name[n] for n, v in r.items()
                                     if v == "Yes"}
                      for r in sheet(book, "Access at start")}
        self.office = fakes.Office()
        self.ledger = self.office.ledger
        self.pin = self.cards[REGISTER_SIGNER].sig_fp      # built into the client
        self.registers = {}                                # seq -> (text, sig)
        self.seen = {c: {} for c in self.cards}
        self.seals, self.grants, self.logs = {}, {}, {}
        self.make_register(1, {})

    # -- card register

    def make_register(self, seq, changes):
        cards = []
        for r in self.card_rows:
            c = self.cards[r["Card"]]
            issued = int(r["Issued"].replace(tzinfo=timezone.utc).timestamp())
            e = {"card": c.number, "holder": c.holder,
                 "organization": r["Organization"],
                 "role": next(v for k, v in ROLE_CODES if r["Role"].startswith(k)),
                 "status": r["Status"].lower(), "issued": issued, "lost_at": None,
                 "enc_key": c.enc_point.hex(),
                 "sig_key": c.sig_point.hex() if c.sig_point else None}
            assert c.enc_fp == r["Encryption key, slot 9D (SHA-256 of SPKI)"]
            assert (c.sig_fp or "none") == r["Signing key, slot 9C (SHA-256 of SPKI)"]
            e.update(changes.get(c.number, {}))
            cards.append(e)
        text = t.canon({"type": "tss.card-register", "v": 1, "seq": seq,
                        "signed_by": REGISTER_SIGNER, "cards": cards})
        sig = self.cards[REGISTER_SIGNER].sign(
            t.H("TSS1/sign-register", text))
        self.registers[seq] = (text, sig)
        self.register = t.Register(text, sig, self.pin)

    # -- what the desk client does

    def logs_now(self):
        """The whole log from our node and from a partner's."""
        return [self.ledger.log(), self.ledger.log()]

    def open(self, card_no, doc_no):
        return t.open_document(self.cards[card_no], self.register, self.logs_now(),
                               doc_no, self.office.fetch(doc_no, card_no),
                               self.seen[card_no])

    def details(self, doc_no, file_name=None, filed_on=None):
        d = self.documents[doc_no]
        return {"doc_no": doc_no, "doc_type": d["Type"], "title": d["Title"],
                "matter": d["Matter"], "corporation": d["Corporation"],
                "file_name": file_name or d["Sample file"],
                "filed_on": filed_on or d["Filed"].strftime("%Y-%m-%d")}

    def publish(self, doc_no, sealed, tag):
        self.office.publish(sealed, self.rng.bytes(f"{tag}/object_name", 16).hex())
        self.seals[(doc_no, sealed.version)] = sealed

    def reseal(self, doc_no, opener, signer, swap=None, drop=()):
        """5.5: open as a listed card, re-seal to the list less `drop`."""
        opened = self.open(opener, doc_no)
        cards = set(t.access_list(self.register, opened,
                                  self.office.rows_for(doc_no))) - set(drop)
        cards |= {swap} if swap else set()
        tag = f"{doc_no}/v{opened.version + 1}"
        s = t.reseal(self.register, self.cards[signer], opened, cards, self.rng, tag)
        self.publish(doc_no, s, tag)

    # -- the six steps

    def step1(self):
        for i, doc_no in enumerate(self.documents):
            self.ledger.now = TIMES[1] + 60 * i
            rid = self.rng.bytes(f"{doc_no}/record_id", 32)
            self.office.record_ids[doc_no] = rid
            filer = self.cards[self.by_name[self.documents[doc_no]["Filed by"]]]
            s = t.seal_new(self.register, filer, rid, 1, self.details(doc_no),
                           self.files[self.documents[doc_no]["Sample file"]],
                           self.start[doc_no], self.rng, f"{doc_no}/v1")
            self.publish(doc_no, s, f"{doc_no}/v1")

    def step2(self):
        self.ledger.now = TIMES[2]
        for doc_no in ("TSS-26-0141", "TSS-26-0143"):
            trace = {}
            row = t.add_person(self.register, self.cards[TERESA],
                               self.open(TERESA, doc_no), TERRENCE, self.rng,
                               f"{doc_no}/v1", trace)
            self.office.shelf.add([row])
            self.grants[doc_no] = (row, trace)

    def step3(self):
        for i, doc_no in enumerate(("TSS-26-0141", "TSS-26-0143")):
            self.ledger.now = TIMES[3] + 60 * i
            self.office.drop_person(doc_no, HECTOR)
            self.reseal(doc_no, TERESA, TERESA, drop=[HECTOR])

    def step4(self):
        self.ledger.now = TIMES[4]
        doc_no, tag = "TSS-26-0151", "TSS-26-0151/v2"
        old = self.open(JAMES, doc_no)
        s = t.seal_new(self.register, self.cards[JAMES], old.record_id,
                       old.version + 1,
                       self.details(doc_no, CORRECTED, "2026-12-01"),
                       self.files[CORRECTED],
                       t.access_list(self.register, old,
                                     self.office.rows_for(doc_no)), self.rng, tag)
        self.publish(doc_no, s, tag)

    def step5(self):
        self.make_register(2, {OLD_OPAL: {"status": "lost", "lost_at": LOST_AT},
                               NEW_OPAL: {"status": "active"}})
        docs = [d for d in self.documents
                if any(r["card"] == OLD_OPAL for r in self.office.rows_for(d))]
        for doc_no in docs:
            self.office.drop_person(doc_no, OLD_OPAL)
        for i, doc_no in enumerate(docs):
            self.ledger.now = TIMES[5] + 60 * i
            self.reseal(doc_no, TERESA, TERESA, swap=NEW_OPAL, drop=[OLD_OPAL])

    def step6(self):
        self.ledger.now = TIMES[6]
        doc_no = "TSS-19-0067"
        # Keep-until date comes from the register note; checked by a person too.
        keep_until = self.documents[doc_no]["Notes"].rsplit(" ", 1)[1]
        today = datetime.fromtimestamp(self.ledger.now, timezone.utc)
        assert today.strftime("%Y-%m-%d") > keep_until
        self.open(JAMES, doc_no)            # confirm it is the right paper
        self.closed_now = self.office.destroy(doc_no)


# ---------------------------------------------------------------- the checks

class Checks:
    def __init__(self):
        self.passed, self.failed = 0, []

    def __call__(self, ok, what):
        if ok:
            self.passed += 1
        else:
            self.failed.append(what)
            print("   FAILED:", what)


def expected_access(pilot, step):
    """Worked out from the Access at start tab and the step descriptions, not
    from anything the protocol code says."""
    a = {d: set(s) for d, s in pilot.start.items()}
    if step >= 2:
        a["TSS-26-0141"].add(TERRENCE)
        a["TSS-26-0143"].add(TERRENCE)
    if step >= 3:
        a["TSS-26-0141"].remove(HECTOR)
        a["TSS-26-0143"].remove(HECTOR)
    if step >= 5:
        for s in a.values():
            if OLD_OPAL in s:
                s.remove(OLD_OPAL)
                s.add(NEW_OPAL)
    if step >= 6:
        a["TSS-19-0067"] = set()
    return a


def expected_paper(pilot, doc_no, step):
    corrected = doc_no == "TSS-26-0151" and step >= 4
    return pilot.files[CORRECTED if corrected
                       else pilot.documents[doc_no]["Sample file"]]


def keys_from_rows(card, rows):
    keys = set()
    for r in rows:
        try:
            keys.add(t.unwrap_key(card, r["wrapped"], t.row_info(
                bytes.fromhex(r["record_id"]), r["version"], card.enc_fp)))
        except t.Refused:
            pass
    return keys


def try_keys(keys, files):
    """files: (record id, version, bytes). True if any key opens any of them."""
    for rid, version, data in files:
        for k in keys:
            try:
                t.open_file(k, data, rid, version)
                return True
            except t.Refused:
                pass
    return False


def files_of(pilot, doc_no, store):
    rid = pilot.office.record_ids[doc_no]
    names = {(rid, v): s for (d, v), s in pilot.seals.items() if d == doc_no}
    held = set(store.values())
    return [(rid, s.version, s.file) for s in names.values() if s.file in held]


def check_step(pilot, step, kept, check):
    want = expected_access(pilot, step)
    office = pilot.office
    table = {}
    for number, card in pilot.cards.items():
        keys = kept[number]["keys"] | keys_from_rows(
            card, office.shelf.rows + kept[number]["rows"])
        for doc_no in pilot.documents:
            should = number in want[doc_no]
            who = f"step {step}, {card.holder} {number}, {doc_no}"
            # Desk client
            before = card.touches
            try:
                o = pilot.open(number, doc_no)
            except t.Refused as e:
                o, why = None, e.code
            check((o is not None) == should, f"{who}: desk client")
            if o:
                check(card.touches - before == 1, f"{who}: one touch to open")
                check(o.document == expected_paper(pilot, doc_no, step),
                      f"{who}: right paper and version")
                check(o.filed_by == pilot.documents[doc_no]["Filed by"],
                      f"{who}: original filer shows")
                proof = t.check_filing_proof(pilot.register, pilot.logs_now(),
                                             t.filing_proof(o))
                check(proof[0]["holder"] == o.filed_by, f"{who}: filing proof")
                kept[number]["keys"].add(o.document_key)
                kept[number]["rows"].append(office.fetch(doc_no, number)["key_row"])
            # Stolen copy of every store as it stands now
            got = try_keys(keys, files_of(pilot, doc_no, office.host.live))
            check(got == should, f"{who}: stolen copy")
            table[(number, doc_no)] = o is not None
    # Destroyed: even with the vendor's backups, nothing in our stores opens it
    for doc_no in [d for d, s in want.items() if not s]:
        check(not any(r["record_id"] == office.record_ids[doc_no].hex()
                      for r in office.shelf.rows), f"{doc_no}: no key rows left")
        check(files_of(pilot, doc_no, office.host.backups),
              f"{doc_no}: a sealed copy does survive in the vendor's backups")
        for number, card in pilot.cards.items():
            check(not try_keys(keys_from_rows(card, office.shelf.rows),
                               files_of(pilot, doc_no, office.host.backups)),
                  f"{doc_no}: {number} with the vendor's backup")
    check_quiet_ledger(pilot, step, check)
    return table


def check_quiet_ledger(pilot, step, check):
    """Nothing on the ledger repeats, and nothing on it is a value that can be
    worked out from a paper or from what we know of its details."""
    events = [e for e in pilot.ledger.events if e["event"] == "Recorded"]
    values = [v for e in events for v in (e["slotA"], e["slotB"])]
    check(len(set(values)) == len(values), f"step {step}: no slot value repeats")
    ids = {e["recordId"] for e in events}
    check(len(ids) == len(pilot.documents), f"step {step}: one ID per document")
    guesses = set()
    for d in pilot.documents.values():
        for bits in (d["Doc no."], str(d["Shareholder no."]), d["Matter"],
                     d["Type"], d["Sample file"]):
            guesses.add(hashlib.sha256(bits.encode()).hexdigest())
    for data in pilot.files.values():
        guesses.add(hashlib.sha256(data).hexdigest())
    for s in pilot.seals.values():
        guesses |= {hashlib.sha256(s.file).hexdigest(), s.trace["filing_hash"].hex(),
                    s.trace["seal_hash"].hex()}
    check(not guesses & (set(values) | ids), f"step {step}: no guessable value")
    check(len({len(f) for f in pilot.office.host.live.values()}) == 1,
          f"step {step}: samples all show one size at the file host")


WHAT = {1: "All seven documents sealed and shared",
        2: "Terrence Friedman added to 0141 and 0143",
        3: "Hector Hansen taken off 0141 and 0143",
        4: "Corrected designation replaces 0151",
        5: "Card TSS-0231 lost, TSS-0238 live in its place",
        6: "TSS-19-0067 destroyed"}


def print_table(pilot, step, table):
    print(f"\nStep {step}. {WHAT[step]}")
    heads = [(c.holder.split()[0][:8], n[-4:]) for n, c in pilot.cards.items()]
    print(" " * 13 + "".join(f"{h:>9}" for h, _ in heads))
    print(" " * 13 + "".join(f"{n:>9}" for _, n in heads))
    for doc_no in pilot.documents:
        print(f"{doc_no:<13}" + "".join(
            f"{'opens' if table[(n, doc_no)] else '-':>9}" for n in pilot.cards))


def run(rng=None, quiet=False):
    pilot, check = Pilot(rng), Checks()
    kept = {n: {"keys": set(), "rows": []} for n in pilot.cards}
    pilot.logs[0] = pilot.ledger.log()
    for step in range(1, 7):
        before = (pilot.ledger.log(), dict(pilot.office.host.live),
                  list(pilot.office.shelf.rows))
        getattr(pilot, f"step{step}")()
        pilot.logs[step] = pilot.ledger.log()
        if step == 2:        # rule 3.5
            check(before[0] == pilot.ledger.log(), "step 2: no ledger entry")
            check(before[1] == pilot.office.host.live, "step 2: no file re-sealed")
            check(pilot.office.shelf.rows[:len(before[2])] == before[2],
                  "step 2: nobody else's key row changed")
        table = check_step(pilot, step, kept, check)
        if not quiet:
            print_table(pilot, step, table)
    return pilot, check, kept


def show_limits(pilot, kept, check):
    """The limits in section 7, shown so that nobody takes them for theory."""
    print("\nKnown limits (spec section 7), confirmed:")
    office, doc = pilot.office, "TSS-19-0067"
    old = files_of(pilot, doc, office.host.backups)
    recovery = pilot.cards[RECOVERY]
    now = pilot.ledger.now
    for days, expect in ((29, True), (30, False)):
        rows = office.shelf.in_backups(now + days * fakes.DAY)
        got = try_keys(keys_from_rows(recovery, rows), old)
        check(got == expect, f"shelf backup after {days} days")
        print(f"  {doc}, day {days}: vendor backup + our shelf backup + recovery "
              f"card: {'opens' if got else 'does not open'}")
    got = try_keys(kept[JAMES]["keys"], old)
    check(got, "a key saved while cleared still fits the vendor's old backup")
    print(f"  {doc}: James kept his own copy of the key + vendor backup: opens")
    got = try_keys(kept[HECTOR]["keys"],
                   files_of(pilot, "TSS-26-0141", office.host.backups))
    check(got, "Hector's saved key fits the version he was cleared for")
    print("  TSS-26-0141: Hector kept the version 1 key + vendor backup: "
          "opens version 1 only")


if __name__ == "__main__":
    pilot, check, kept = run(TestRandom() if "--test" in sys.argv else None)
    show_limits(pilot, kept, check)

    import refusals
    print("\nMust be refused:")
    for case in refusals.build(pilot):
        got = case.run()
        check(got == case.expect, f"{case.id}: wanted {case.expect}, got {got}")
        print(f"  {case.id}  {got:<24} {case.what}")

    print(f"\n{check.passed} checks passed, {len(check.failed)} failed")
    sys.exit(1 if check.failed else 0)
```

## Sealing\_Protocol\_Spec.docx

[Open the file](output/Sealing_Protocol_Spec.docx) · Word document, 172 KB

Estate and custodian pilot. Version 1, December 2026. Written to Document Sharing Rules Rev 2 (December 4, 2026) and to RecordRegisterV2.sol (December 9, 2026), which it does not change.

#### 1. How it works

Each paper is encrypted under its own random key, the document key. The sealed file goes to the file host. The document key is stored only on the key shelf, in one row per person, and each row can be unlocked only by that person’s card. The ledger gets a random record ID and two salted hashes: one fixes who filed what, the other fixes the current sealing. The reader’s own client checks everything against the ledger and the signed card register before it shows a page.

That split is what the rules rest on. Taking someone off means a new key and a new file. Destroying means deleting the key rows, after which the copies in the vendor’s backups cannot be opened.

(picture)

**What goes in the contract fields**

| **Field** | **Bytes**                                                                                                                                   |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------|
| recordId  | 32 random bytes, made once per document and kept for its life. Stored next to the doc no. in the case system. Not worked out from anything. |
| version   | 1 at first sealing, then one more each time the paper is replaced or re-sealed. Adding a person does not change it.                         |
| slotA     | SHA-256 over a fresh salt and the hash of the signed filing statement (4.6).                                                                |
| slotB     | SHA-256 over a fresh salt and the hash of the signed seal statement (4.6).                                                                  |

Sections 2 to 5 are for building the client. Reviewers may want sections 1, 6 and 7 first. The records desk needs 2.2, 5.5 to 5.8 and 7.

#### 2. What this needs, and what was decided

##### 2.1 Additions to the current system

The cards, stores and contract stay as they are. These six things have to be added or settled around them.

|     | **Needed**                                                                                                                        | **Why**                                                                                                                                                                                                                                                 |
|-----|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Clients read the ledger from **two nodes: ours and one run by a partner**, with a direct TLS connection to the partner’s.         | Today every client reaches the ledger through our API. IT could then hide a newer version from a reader, and rule 3.3 would rest on trusting IT. With one honest node out of the two, hiding shows up as a disagreement and the document does not open. |
| 2   | Clients download the **whole event log** and look up records locally. They never ask a node about one record.                     | Asking a partner’s node about one record ID tells its operator who is reading which record, which breaks rule 3.2. The log is small: a few hundred bytes an entry.                                                                                      |
| 3   | The relayer releases ledger writes **at fixed times, on the hour, in shuffled order**.                                            | An entry that appears a minute after a will arrives gives away whose it is.                                                                                                                                                                             |
| 4   | **No v1 entries** for anything sealed under this protocol. Papers that already have one are sealed in shuffled order.             | A v1 entry publishes the shareholder number, type, file name and a plain hash of the PDF (section 7).                                                                                                                                                   |
| 5   | A deleted key row is gone everywhere after **30 days**: nightly backups, write-ahead log archives, replicas, API caches and logs. | Rule 3.8 depends on it.                                                                                                                                                                                                                                 |
| 6   | The card register is **one signed file** (4.1), and the fingerprint of Barbara Graham’s signing key is built into the client.     | Otherwise whoever controls the register decides whose card a document is locked to.                                                                                                                                                                     |

##### 2.2 Choices made where the rules are silent

- **Replaced papers are not kept.** Rule 3.3 says an older version must not open, so its key rows and file are deleted once the new version is on the ledger. A superseded form that has to stay readable must be filed as its own document with its own doc no.

- **Who may sign what.** Records desk and corporation staff may make the first sealing. Only the records desk may replace, re-seal, add or destroy. Counsel only read. IT’s card and the register sign-off card are refused everywhere.

- **The filed date is the filer’s statement.** The ledger proves when a filing was recorded, not when the paper arrived. For the seven pilot papers the two differ.

- **The keep-until date stays in the case system.** Most depend on an estate closing, so they are not known when the paper is sealed.

- **Every sealing includes the recovery card.** The client refuses to seal without it.

#### 3. Building blocks and notation

| **Job**                            | **Standard construction**                                                                                         |
|------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Encrypting the file                | AES-256-GCM (NIST SP 800-38D). New random 32-byte key and 12-byte nonce for each sealing. One message per key.    |
| Locking the document key to a card | HPKE (RFC 9180), base mode, single-shot: DHKEM(P-256, HKDF-SHA256) 0x0010, HKDF-SHA256 0x0001, AES-256-GCM 0x0002 |
| Signatures                         | ECDSA on P-256 over a SHA-256 digest (FIPS 186-5), card slot 9C                                                   |
| Hashes                             | SHA-256 with a label for each use                                                                                 |
| Random values                      | The operating system’s source (os.urandom, ec.generate_private_key)                                               |

- a \|\| b means a followed by b. u32(n) is four bytes, big-endian. 0x00 is one zero byte.

- H(label, x, y) = SHA-256(label in ASCII \|\| 0x00 \|\| x \|\| y).

- canon(obj) is canonical JSON: keys sorted, no spaces, UTF-8, non-ASCII characters left as they are. For the values used here it equals RFC 8785. In Python: json.dumps(obj, sort_keys=True, separators=(",",":"), ensure_ascii=False).encode(). Values are strings, integers, lists, objects or null. No floats.

- Readers refuse JSON that is not already canonical, or that has a missing or extra field.

- Bytes inside JSON are lower-case hex. Signatures are r \|\| s, 64 bytes. Cards return DER, so convert. Points are uncompressed, 65 bytes, and must be checked to be on the curve.

- A key fingerprint is the SHA-256 of the key’s SPKI DER encoding, as on the Cards tab.

- Times are Unix seconds, UTC.

#### 4. Formats

##### 4.1 Card register

Canonical JSON with a detached signature by card TSS-0200 over H("TSS1/sign-register", file).

{"type":"tss.card-register", "v":1, "seq":2, "signed_by":"TSS-0200", "cards":\[  
{"card":"TSS-0231", "holder":"Opal Aguilar",  
"organization":"Ptarmigan Bay Village Corporation", "role":"corporation",  
"status":"lost", "issued":1795996800, "lost_at":1796923800,  
"enc_key":"04b538…", "sig_key":"047bc1…"}, … \]}

- seq goes up by one each time the register is signed. A client never accepts a lower number than it has already loaded.

- role is one of desk, corporation, counsel, recovery, it, register. sig_key is null for the recovery card.

- status is one of active, spare, lost, retired. lost_at is the time the card was reported lost or was withdrawn, else null.

- Cards are never removed from the file. A reader in 30 years needs the key of everyone who ever filed.

##### 4.2 Filing statement

Says who filed which paper. Signed once, by the filer, and carried unchanged through every later re-sealing.

{"type":"tss.filing", "v":1, "record_id":hex32, "filed_version":1,  
"doc_no":"TSS-26-0141", "doc_type":"TD", "title":"Testamentary disposition of stock",  
"matter":"E-26-014", "corporation":"Ptarmigan Bay",  
"file_name":"TSS-26-0141_stock_will.pdf", "filed_on":"2026-10-06",  
"doc_sha256":hex32, "doc_bytes":2981, "signer":"TSS-0205", "signer_key":hex32}  
  
filing_sig = ECDSA over H("TSS1/sign-filing", canon(filing))  
filing_hash = H("TSS1/filing-record", filing_sig, canon(filing))

filed_version is the ledger version at which this filing first appears: 1 for a new document, higher for a replacement. signer_key is the fingerprint of the signer’s 9C key.

##### 4.3 Seal statement

Says that this is version n of the record and who was cleared for it. Signed by whoever did the sealing.

{"type":"tss.seal", "v":1, "record_id":hex32, "version":2, "filed_version":1,  
"filing_hash":hex32, "cards":\[{"card":"TSS-0201", "card_key":hex32}, …\],  
"register_seq":1, "signer":"TSS-0205", "signer_key":hex32}  
  
seal_sig = ECDSA over H("TSS1/sign-seal", canon(seal))  
seal_hash = H("TSS1/seal-record", seal_sig, canon(seal))

cards is sorted by card number. card_key is the fingerprint of the 9D key. register_seq is the register the sealer had loaded.

##### 4.4 Sealed file

| **Offset** | **Length** | **Content**                                                    |
|------------|------------|----------------------------------------------------------------|
| 0          | 8          | 54 53 53 45 41 4C 00 01: “TSSEAL” and suite number 1           |
| 8          | 12         | nonce, random                                                  |
| 20         | rest       | AES-256-GCM ciphertext and 16-byte tag, under the document key |

aad = "TSS1/file" \|\| 0x00 \|\| first 8 bytes of the file \|\| record_id \|\| u32(version)  
plaintext = u32(length of contents) \|\| contents \|\| paper \|\| zero bytes  
contents = canon({"filing", "filing_sig", "filing_salt", "origin_salt",  
"seal", "seal_sig", "seal_salt"})

- The zero bytes bring the plaintext to the next multiple of 262,144 bytes (256 KiB), so the vendor sees only a rough size.

- filing_salt and seal_salt are 32 random bytes, new for each sealing. origin_salt is the filing_salt of the version in which the paper was filed. At that version the two are equal.

- The object name is 16 random bytes in hex. The vendor must not see a doc no., file name or record ID.

- Limit: 1 GiB for one paper. The client holds the file in memory and releases nothing before the tag and every other check has passed.

##### 4.5 Key rows and grants

One row per card per version, on the key shelf only. **A key row must never be put in the sealed file or on the ledger.** Cards live on after a document is destroyed, so a row that survives in the vendor’s backups would undo the destruction.

info = "TSS1/key-row" \|\| 0x00 \|\| record_id \|\| u32(version) \|\| card_key (32 raw bytes)  
wrapped = enc (65) \|\| ct (48) HPKE seal of the 32-byte document key, empty aad  
  
key_rows(record_id, version, card, wrapped, grant_json, grant_sig) under 1 KB  
objects (record_id, version, object_name)

Sealing can use the library’s own HPKE call. Opening cannot, because the card returns only the raw ECDH result, so the client does the RFC 9180 key schedule itself in about 20 lines. tests.py checks that code both ways against the library.

A row added after sealing carries a grant, signed by the records desk over H("TSS1/sign-grant", canon(grant)). The other rows have null there.

{"type":"tss.grant", "v":1, "record_id":hex32, "version":1, "card":"TSS-0234",  
"card_key":hex32, "signer":"TSS-0205", "signer_key":hex32}

##### 4.6 Ledger

slotA = H("TSS1/slotA", filing_salt, filing_hash)  
slotB = H("TSS1/slotB", seal_salt, seal_hash)

TSS-26-0141, version 1, from the test vectors:

recordId 28ad0a592c0f4f72aa08dfd5ef570c75adc42745e9e19936276c80aeb866451b  
slotA 1c7d5b3d88daf07e68aeed0ae554e4dfba52d41b6054a50412bc13e712d781fc  
slotB bec3bcddc938f659f789421549535eea920040092038db24eea7847b701bf8dc

#### 5. Steps

##### 5.1 Sealing a new paper

1\. If the doc no. has no record ID, make one and save it in the case system before anything else. If it has one, use it. **Never give one doc no. two record IDs.**

2\. Check the recovery card is on the list and every card on it is active in the register, with a role that may hold documents.

3\. Build the filing statement with filed_version 1. The filer’s card signs it.

4\. Make a new document key, nonce and two salts. Build the seal statement. The filer’s card signs it. Build the sealed file and one key row per card.

5\. Stage: upload the file under a random name, insert the key rows and the object row.

6\. The relayer calls record(recordId, 1, slotA, slotB) at the next release.

7\. The document is live when both nodes show the Recorded event.

8\. Delete everything staged or stored under an older version: object, key rows, object row. (Nothing to do at version 1.)

**If a step fails,** repeat it with the same signed values. If record reverts with WrongVersion, someone else’s version went in first: delete what was staged, open the new version and start again. Do not abandon a signed sealing that could still be recorded, because whoever holds the relayer could record it later.

A sealing takes two signatures. Slot 9C normally asks for the PIN each time, so expect two PIN entries to seal. Opening takes one.

##### 5.2 Opening

The user picks a doc no. The API hands over the record ID, version, sealed file and that card’s key row. The client then does these checks in order. The first failure stops it with the code shown, and nothing from the document is displayed.

|     | **Check**                                                                                                                                            | **Code if it fails**                       |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| 1   | Both nodes show the same events for this record                                                                                                      | LEDGER_DISAGREES                           |
| 2   | There is at least one Recorded event, and no Closed event                                                                                            | UNKNOWN_RECORD, RECORD_CLOSED              |
| 3   | The version handed over is the latest, and not lower than this client has seen before                                                                | NOT_CURRENT                                |
| 4   | There is a key row, and the card unlocks it (one PIN, one touch)                                                                                     | NO_KEY_ROW, KEY_ROW_FAILS                  |
| 5   | The file decrypts with this record ID and version in the aad                                                                                         | FILE_FAILS                                 |
| 6   | The contents are canonical JSON with exactly the fields in section 4                                                                                 | BAD_FORMAT                                 |
| 7   | The seal names this record and version. It names this filing. slotA and slotB recompute to the ledger’s values                                       | SLOT_MISMATCH                              |
| 8   | The sealer’s card has a role that may seal this version: desk or corporation at version 1, desk after that. The key fingerprint matches the register | SIGNER_NOT_ALLOWED                         |
| 9   | The sealer’s card was good when version n was recorded: not spare, and issued ≤ recordedAt \< lost_at                                                | SIGNER_NOT_VALID_THEN                      |
| 10  | The seal signature verifies. If the filing is new at this version, filer and sealer are the same card                                                | BAD_SIGNATURE, SIGNER_NOT_ALLOWED          |
| 11  | The client’s register is not older than register_seq                                                                                                 | STALE_REGISTER                             |
| 12  | The filing is for this record. The slotA event at filed_version recomputes from origin_salt. Checks 8 to 10 hold for the filer at that event’s time  | WRONG_DOCUMENT, SLOT_MISMATCH and as above |
| 13  | doc_no in the filing is the one the user asked for                                                                                                   | WRONG_DOCUMENT                             |
| 14  | The paper’s length and SHA-256 match the filing, and the padding is all zeros                                                                        | DOCUMENT_MISMATCH                          |
| 15  | This card is in the seal’s cards, or its row has a valid grant from an active desk card                                                              | NOT_LISTED                                 |

The client then shows the paper with its doc no., the filer’s name and organization from the register, the date filed, the time recorded and the version. It saves the version as the highest seen for this record.

If nodes disagree, wait one block and try again before reporting it. BAD_REGISTER, STALE_REGISTER at start-up, and CARD_NOT_ELIGIBLE when adding a card are the other codes.

##### 5.3 Showing who filed it

Any holder can hand another holder the filing statement, filing_sig and origin_salt. The second person runs check 12 with their own register and ledger copy. They do not have to trust whoever showed it to them. It should stay among people on the document: the statement contains the paper’s hash and details.

##### 5.4 Adding a person

1\. A desk member who is on the document opens it (5.2) and confirms it is the right one.

2\. Check the new card is active and its role may hold documents.

3\. Wrap the same document key to the new card, sign a grant, insert the row.

No new file, no ledger entry, and nobody else’s row changes. It takes two touches.

##### 5.5 Taking a person off, and other re-sealing

1\. Delete the person’s key row at once and stop the API serving them. The rest can wait for the next release.

2\. A desk member on the document opens it.


… (the rest is in the original file)

## test\_vectors.json

[Open the file](output/test_vectors.json) · JSON data, 214 KB

```
{
 "about": {
  "protocol": "TSS1",
  "spec": "Sealing_Protocol_Spec.docx",
  "warning": "TEST VALUES ONLY. Every value under test_random is worked out from its name and is known to anyone with this file.",
  "test_random": "Values that must be fresh and random in live use. Feed these in to land on the bytes under expected.",
  "stored_signatures": "ECDSA signatures differ on every run on a real card. Verify these, do not try to match them. They are inputs to what follows: filing_hash, seal_hash, the slots and the sealed file all depend on them, so use the stored one and not your own.",
  "expected": "Must match byte for byte.",
  "bytes": "Hex, lower case. Signatures are r then s, 32 bytes each. Points are uncompressed, 65 bytes.",
  "_json_fields": "Fields ending in _json hold the exact text that is hashed and signed, as UTF-8.",
  "times": "Unix seconds, UTC, from a made-up test clock.",
  "keys_from": "test_cards.json",
  "documents_from": "sample_documents.zip",
  "after": "State after each step. A card not in can_open is refused.",
  "refusals": "kind open: run the opening steps on what is given and expect the code. Rebuild the sealed file from the sealing named in from_sealing (in steps or forged_sealings), then XOR the byte if an offset is given. The ledger lists hold only the events for that record."
 },
 "constants": {
  "file_magic": "54535345414c0001",
  "pad_block": 262144,
  "hpke_suite": "0x0010 / 0x0001 / 0x0002, base mode, empty aad",
  "pinned_register_key_sha256": "487901b4315e98273d0e0f97d1470a1d1761fa41b07473e1591be39c81f27b1b"
 },
 "documents": [
  {
   "file_name": "TSS-19-0067_custodian_release.pdf",
   "sha256": "39dd69e0e961699096a603c49fed9e6374f6027c2afd71cdf82b41c91515a9f0",
   "bytes": 2738
  },
  {
   "file_name": "TSS-26-0141_stock_will.pdf",
   "sha256": "d47cc1b8464cafcc7fb4349c1ee07a2fe531934d7e73435f909570a22be90433",
   "bytes": 2981
  },
  {
   "file_name": "TSS-26-0142_death_certificate.pdf",
   "sha256": "defd15e98afaf3b1c24079dfcb9b309d3d56d5743c201c95749581b504a2ecf4",
   "bytes": 2775
  },
  {
   "file_name": "TSS-26-0143_affidavit_of_heirship.pdf",
   "sha256": "629b44349048cc6bc54509e0ab8d907756ff70652a82389c88791e7c5a8b9c04",
   "bytes": 2888
  },
  {
   "file_name": "TSS-26-0150_birth_certificate.pdf",
   "sha256": "4e10624f6909c07a1005ea264612eed27f495d66d47a48db654873ff82f30f7b",
   "bytes": 2578
  },
  {
   "file_name": "TSS-26-0151_custodian_designation.pdf",
   "sha256": "1c1b07ed23d01bce524302ccd5e89ad5195961fd58ac6e6ad25d41b897aee787",
   "bytes": 2866
  },
  {
   "file_name": "TSS-26-0151_custodian_designation_corrected.pdf",
   "sha256": "b8069832f825c396174f6459914c00937e3265eae17dd8523abdc21fa795baee",
   "bytes": 2932
  },
  {
   "file_name": "TSS-26-0158_birth_certificate.pdf",
   "sha256": "4e10624f6909c07a1005ea264612eed27f495d66d47a48db654873ff82f30f7b",
   "bytes": 2578
  }
 ],
 "registers": [
  {
   "seq": 1,
   "register_json": "{\"cards\":[{\"card\":\"TSS-0200\",\"enc_key\":\"0497eeb3c8e939f835f5c2fbc8ebd23a674749835c14e6678d972bb5e6865cb0d744933c63e5d94ee09cdeacce68793c6a51cdbec985d1c173fdcc5200fe2b4783\",\"holder\":\"Barbara Graham\",\"issued\":1794441600,\"lost_at\":null,\"organization\":\"Turnagain Shareholder Services\",\"role\":\"register\",\"sig_key\":\"042f0ba50d8a3f1a32da2d6d8b52757af26a9a8d9b521741d2ef36b8c2379cbf08b182ffc0357c101832fe2ef5ae9c4395917b4f5d27edf9bbb9076f39181c6202\",\"status\":\"active\"},{\"card\":\"TSS-0201\",\"enc_key\":\"04a5990caabdb2fb73c3c37eb043a0db2a16b5c0ceb84748f8e50b9aaa6d203295c6752e9b0031368b385686ef7de93c840f4f688b465c57a92705d307b5e7c3f6\",\"holder\":\"Recovery card\",\"issued\":1794441600,\"lost_at\":null,\"organization\":\"Turnagain Shareholder Services\",\"role\":\"recovery\",\"sig_key\":null,\"status\":\"active\"},{\"card\":\"TSS-0205\",\"enc_key\":\"04cabc5a2908b7e1a1e3a3abbcfb6e67a279c1bbde1f2b960028007f7918456ba69da8d6b81aedb58253aeed8e7204d80ab0575ec75ddf2c193b14e2c1097811a5\",\"holder\":\"Teresa Dixon\",\"issued\":1794787200,\"lost_at\":null,\"organization\":\"Turnagain Shareholder Services\",\"role\":\"desk\",\"sig_key\":\"04cc57be20c94e8e0786dfc120193badcacc1b628f0a2d7ea8d06440bba70fac685be1bd7d46ef0d525e2ef15b1b6f31d59609d140b0f2c281533eac30a76723d9\",\"status\":\"active\"},{\"card\":\"TSS-0206\",\"enc_key\":\"047e1f03fa9489870b6b2412c49b0fb62cb2a818964a8d3188baf711c5a9e5368b8af7e4b229fdb616317e23309a668a7e4f7949645d5beff563557bcb4e6526a2\",\"holder\":\"James Singh\",\"issued\":1794787200,\"lost_at\":null,\"organization\":\"Turnagain Shareholder Services\",\"role\":\"desk\",\"sig_key\":\"04a2490c0c9034a1ef573703c3b4f9f320e6a590845f18ccee0a9a8b591667698bce07e72885ca8405461bc49f2d97781c05e7d29a9bb18fee77338ffa849a8031\",\"status\":\"active\"},{\"card\":\"TSS-0207\",\"enc_key\":\"04a1f70368f1305f6d02d8cc5d1d941b7506cf9bc752bd3e0800d28739d25e21f75e05f5c96c9770ce88d37a3f98d60d7d88727098c0a1861ce24d8d574e9d569f\",\"holder\":\"Sanjay Griffin\",\"issued\":1794787200,\"lost_at\":null,\"organization\":\"Turnagain Shareholder Services\",\"role\":\"it\",\"sig_key\":\"04195a16b651d6958dcb8c86ecd1f46903e8c0fce893dd477e57a38b3fad2f46e298448f64d67a320a68233cb324b563d7b2a4a99958c9e0c096a5ed503789554a\",\"status\":\"active\"},{\"card\":\"TSS-0231\",\"enc_key\":\"04b5389ed559d3b71f79d863fad32abd8ee356de62d847370dd4e46487d61df03b738705c92bbed5338ba0de85457003794c2db54d54cd50179f35b2312daa4edc\",\"holder\":\"Opal Aguilar\",\"issued\":1795996800,\"lost_at\":null,\"organization\":\"Ptarmigan Bay Village Corporation\",\"role\":\"corporation\",\"sig_key\":\"047bc1a93ae8c4194ce3f37552e7e012dfe69e43683d36b4bd0949d2e9079c75cb1f570c619c74782f97a1a9b92cb080e1d47c891556bafb24dc729d149dff4f12\",\"status\":\"active\"},{\"card\":\"TSS-0232\",\"enc_key\":\"046dda59f7ffaf3b84341281d76333558d3033012a08a877e015a60beff70223bb4203b966b00004ad101a9c7049b27b59a1dde7bec37ac231d41a09161eb46fab\",\"holder\":\"Russell Moreno\",\"issued\":1796083200,\"lost_at\":null,\"organization\":\"Sand Island Native Corporation\",\"role\":\"corporation\",\"sig_key\":\"04502d52bcfef3ec3b21d19a0c98e3b420b5b59e8a36ea31be78453d4bf15723718851d8ac2dca362ce282bc7423fcc952d60e3db5114196c724caebbb00a898e6\",\"status\":\"active\"},{\"card\":\"TSS-0234\",\"enc_key\":\"04ba77fb842ac95ca1a30bc9e820a1ac7f62fcd90385b2c561170007fda5e90fd5f998858325ef5077ffb172a00cb1f556b8f9cb3f1bb62ed79d2571562df39782\",\"holder\":\"Terrence Friedman\",\"issued\":1796256000,\"lost_at\":null,\"organization\":\"Friedman Law Office\",\"role\":\"counsel\",\"sig_key\":\"04879b3fe2896eb49e536b2b79f1303f5418c7c732101b3b78da5baaf24c0b3fd9da49647490738d71e69a8aa242e2f6922a2aa39e335052c585c052cbb2ea8ca8\",\"status\":\"active\"},{\"card\":\"TSS-0235\",\"enc_key\":\"04bae8ecb8f36490b2bc9c926dde80b1d7edee34acda1a9b65608b08cb06386a44fd45427a333e0106e5e9963ace22753f6415fa08780a075078339ccfdcdf6884\",\"holder\":\"Hector Hansen\",\"issued\":1796256000,\"lost_at\":null,\"organization\":\"Hansen Probate & Trust\",\"role\":\"counsel\",\"sig_key\":\"041192372fce9852f33bf456a04859e9fb2d9187c6ee6786552bf30246833849e8a751f2ecc199424c00eefdb61d6d504c7a2a3bd1ab454983fac7ea8a99c16c11\",\"status\":\"active\"},{\"card\":\"TSS-0238\",\"enc_key\":\"04ab3ff977d2980d00c1eb9a16a0b097068cab2ffc23c1df2f8a3b0ee656c8209ce02e81c8c199a6f5f36e0a624d17cbdf6510582f97f99b6366371390cc316a77\",\"holder\":\"Opal Aguilar\",\"issued\":1796601600,\"lost_at\":null,\"organization\":\"Ptarmigan Bay Village Corporation\",\"role\":\"corporation\",\"sig_key\":\"04d73a72fcf6e271ffe2473a5245921472ea5c1e49ba79c0465eddee7e73086008253fb368b8ebb9a2c09880511c16ec4fdcbd6ad20c66c150f9a247c603b27f70\",\"status\":\"spare\"}],\"seq\":1,\"signed_by\":\"TSS-0200\",\"type\":\"tss.card-register\",\"v\":1}",
   "digest_to_sign": "00d6263521dcf63893f7d4a2d7444d2e15ab1024e79e728dbd3cd2b2b13d4e37",
   "stored_signatures": {
    "register_sig": "d33bc5ae22975c5d41bf003b7e3fd93dd27507bab7e5397ae642b02007d8670b0400ea96ff65cb2fd704135f34e8c6112b39b388849fa53b8ac75b3fd76cf042"
   }
  },
  {
   "seq": 2,

… (the rest is in the original file)
```
