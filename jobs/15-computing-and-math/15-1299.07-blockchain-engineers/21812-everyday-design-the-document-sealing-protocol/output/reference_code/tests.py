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
