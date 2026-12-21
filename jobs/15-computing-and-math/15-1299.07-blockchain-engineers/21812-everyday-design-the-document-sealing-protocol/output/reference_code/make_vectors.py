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
