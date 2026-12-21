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
