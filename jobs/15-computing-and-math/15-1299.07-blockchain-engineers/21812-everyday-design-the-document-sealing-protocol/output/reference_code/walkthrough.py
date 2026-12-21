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
