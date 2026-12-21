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
