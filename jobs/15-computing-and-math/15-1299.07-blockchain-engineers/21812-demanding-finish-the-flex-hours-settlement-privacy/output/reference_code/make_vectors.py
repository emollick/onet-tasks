#!/usr/bin/env python3
"""
make_vectors.py - writes vectors/flexhours_v1.0_vectors.json.

Every customer, reading and key in the file is invented. No pilot data is used,
because the file will travel with the chaincode to every aggregator.
All "random" bytes come from a seeded stream so that the file can be rebuilt
byte for byte. Never do that in production: see spec s.5.4.
"""
import hashlib
import json
import os

import flexhours as fh
from channel import Channel
from headend import HeadEnd, check_packet

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "vectors", "flexhours_v1.0_vectors.json")


class Stream:
    """SHA-256(seed || counter), for reproducible test values only."""

    def __init__(self, seed):
        self.seed, self.n = seed.encode(), 0

    def bytes(self, n):
        out = b""
        while len(out) < n:
            out += hashlib.sha256(self.seed + self.n.to_bytes(8, "big")).digest()
            self.n += 1
        return out[:n]

    def scalar(self):
        return int.from_bytes(self.bytes(64), "big") % (fh.Q - 1) + 1


def hx(p):
    return fh.enc(p).hex()


def credit_cases():
    st, out = Stream("FLEXHOURS-1.0 credit vectors"), []
    chan, season, agg, ev = "flexhours-test", "TEST", "TST", "TE-01"
    cases = [("used less than baseline", 18250, 13900), ("used more than baseline", 12643, 14572),
             ("exactly at baseline", 9000, 9000), ("one Wh saved", 9001, 9000),
             ("zero usage", 15321, 0), ("primary metered, 6 MW for 4 h, all of it curtailed", 24000000, 0),
             ("largest provable excess, 2^25 - 1", 0, (1 << 25) - 1)]
    for i, (name, b, a) in enumerate(cases, 1):
        slot = "TST-%04d" % i
        key, salts = st.bytes(32), {k: st.bytes(16) for k in "BAX"}
        r = {k: fh.blinding(key, chan, season, agg, ev, slot, k, 1, salts[k]) for k in "BAX"}
        ctx = fh.context(chan, season, agg, ev, slot, 1, 1, 1)
        nonces = []

        def nonce():
            nonces.append(st.scalar())
            return nonces[-1]
        proof = fh.prove_credit(ctx, b, r["B"], a, r["A"], r["X"], nonce)
        cb, ca = fh.commit(b, r["B"]), fh.commit(a, r["A"])
        assert fh.verify_credit(ctx, cb, ca, proof) == fh.commit(max(0, b - a), r["X"])
        out.append({"name": name, "slot_key": key.hex(), "context": list(ctx), "baseline_wh": b, "actual_wh": a,
                    "credit_wh": max(0, b - a), "salt": {k: v.hex() for k, v in salts.items()},
                    "r": {k: fh.i32(v).hex() for k, v in r.items()}, "C_B": hx(cb), "C_A": hx(ca),
                    "X": proof[:33].hex(), "nonces_in_order_drawn": [fh.i32(n).hex() for n in nonces],
                    "proof": proof.hex(), "expect": "accept"})
    return out


def credit_rejects(good):
    """Each is a credit case with something wrong. All must be rejected."""
    st, out = Stream("FLEXHOURS-1.0 reject vectors"), []
    g = good[0]
    pf, ctx = bytes.fromhex(g["proof"]), g["context"]

    def case(name, code, proof=pf, context=ctx, cb=g["C_B"], ca=g["C_A"]):
        try:
            fh.verify_credit(tuple(context), fh.dec(bytes.fromhex(cb)), fh.dec(bytes.fromhex(ca)), proof)
        except fh.Reject as err:
            assert err.code == code, (name, err)
        else:
            raise AssertionError("accepted: " + name)
        out.append({"name": name, "context": list(context), "C_B": cb, "C_A": ca,
                    "proof": proof.hex(), "expect": "reject", "code": code})

    case("one bit of the last response flipped", "E07", pf[:-1] + bytes([pf[-1] ^ 1]))
    case("proof moved to another slot", "E07", context=ctx[:4] + ["TST-0002"] + ctx[5:])
    case("proof moved to another event", "E07", context=ctx[:3] + ["TE-02"] + ctx[4:])
    case("proof replayed at a later reading revision", "E07", context=ctx[:6] + ["2"] + ctx[7:])
    case("baseline and actual swapped", "E07", cb=g["C_A"], ca=g["C_B"])
    case("another customer's credit point substituted", "E07", bytes.fromhex(good[1]["X"]) + pf[33:])
    case("one byte short", "E02", pf[:-1])
    case("challenge not reduced (e = q)", "E02", pf[:825] + fh.i32(fh.Q) + pf[857:])
    case("credit point with prefix 04", "E02", b"\x04" + pf[1:])
    case("credit point is 33 zero bytes", "E02", bytes(33) + pf[33:])
    case("credit point x coordinate not on the curve", "E02", b"\x02" + fh.i32(_off_curve_x()) + pf[33:])
    # False claims pushed through the prover as if they were true.
    for name, b, a, c, t in (
            ("credit is the net, below zero (v0.4 rule)", 12643, 14572, -1929, 1929),
            ("credit is zero although energy was saved", 18250, 13900, 0, 4350),
            ("credit 1 kWh too high", 18250, 13900, 5350, 4350),
            ("difference of 2^25 Wh, one over the limit", 1 << 25, 0, 1 << 25, 0)):
        r_b, r_a, r_x = st.scalar(), st.scalar(), st.scalar()
        cb, ca = fh.commit(b, r_b), fh.commit(a, r_a)
        p = fh._prove(tuple(ctx), cb, ca, b - a, (r_b - r_a) % fh.Q, c, t, r_x, st.scalar)
        case(name, "E07", p, cb=hx(cb), ca=hx(ca))
    return out


def _off_curve_x():
    """Smallest x with no point above it."""
    return next(x for x in range(1, 99)
                if pow(x ** 3 + fh.A * x + fh.B, (fh.P - 1) // 2, fh.P) != 1)


def settlement_cases():
    """A small channel: one restated past event and two live ones, 24 customers."""
    st = Stream("FLEXHOURS-1.0 settlement vectors")
    ch = Channel("flexhours-test", ["TST"])
    log = []

    class Logged:
        """Records every call so the vectors are a replayable transaction list."""

        def __getattr__(self, name):
            f = getattr(ch, name)
            if name in ("get", "channel", "build_items", "state"):
                return f

            def call(caller, ts, h, *blob):
                f(caller, ts, h, *blob)
                log.append({"fn": name, "caller": caller, "ts": ts, "header": json.loads(json.dumps(h)),
                            **({"proofs": blob[0].hex()} if blob else {})})
            return call

    lg, t0 = Logged(), 1790000000
    he = HeadEnd(lg, st.bytes, st.scalar)
    for n, (ev, mode, rate) in enumerate((("TP-01", "RESTATED", 350), ("TE-01", "LIVE", 210), ("TE-02", "LIVE", 210))):
        t = t0 + n * 14 * 86400
        lg.put_event("VPL", t - 40000, {"event_id": ev, "season": "TESTP" if n == 0 else "TEST", "mode": mode,
                     "rate": rate, "notice_ts": t - 30000, "start_ts": t, "end_ts": t + 14400})
    slots = ["TST-%04d" % i for i in range(1, 25)]
    for season in ("TESTP", "TEST"):
        lg.put_roster("VPL", t0 - 90000, {"season": season, "agg": "TST", "version": 1, "slots": slots,
                      "file_sha256": st.bytes(32).hex()})

    def readings(seed):
        g = Stream(seed)
        base = {s: 8000 + int.from_bytes(g.bytes(2), "big") % 9000 for s in slots}
        act = {s: v * (60 + g.bytes(1)[0] % 50) // 100 for s, v in base.items()}
        return base, act

    packets, values = [], {}

    def event(ev, t, late=()):
        b, a = readings(ev)
        he.baselines(t - 35000, ev, "TST", b)
        first = {s: (0 if s in late else v) for s, v in a.items()}
        he.readings(t + 80000, ev, "TST", {s: v for s, v in first.items() if s not in late})
        if late:
            he.readings(t + 80000, ev, "TST", {s: 0 for s in late}, "PROVISIONAL", "R02")
            he.readings(t + 300000, ev, "TST", {s: a[s] for s in late}, "FINAL", "R02")
        he.credits(t + 700000, ev, "TST", slots)
        values[ev] = {s: {"baseline_wh": b[s], "actual_wh": a[s], "credit_wh": max(0, b[s] - a[s])} for s in slots}
        return b, a

    event("TP-01", t0)                                                  # restated, settled only as carry
    b1, a1 = event("TE-01", t0 + 14 * 86400, late=("TST-0007",))
    net = sum(v["baseline_wh"] - v["actual_wh"] for v in values["TP-01"].values())
    prior = fh.cents(350 * net)                                         # what a netting rule would have paid
    carry = [{"event_id": "TP-01", "slot": s} for s in slots]
    packets.append(he.settle(t0 + 24 * 86400, "TEST", "TST", "TE-01", "TE-01/TST/1", carry, prior))
    # After settlement one reading is corrected; it goes into the next event.
    he.readings(t0 + 25 * 86400, "TE-01", "TST", {"TST-0003": a1["TST-0003"] + 700}, "FINAL", "R01")
    he.credits(t0 + 25 * 86400, "TE-01", "TST", ["TST-0003"])
    values["TE-01"]["TST-0003 after correction"] = {
        "baseline_wh": b1["TST-0003"], "actual_wh": a1["TST-0003"] + 700,
        "credit_wh": max(0, b1["TST-0003"] - a1["TST-0003"] - 700)}
    event("TE-02", t0 + 28 * 86400)
    packets.append(he.settle(t0 + 38 * 86400, "TEST", "TST", "TE-02", "TE-02/TST/1",
                             [{"event_id": "TE-01", "slot": "TST-0003"}]))
    out = []
    for p in packets:
        d = check_packet(ch, "TST", p)
        lg.ack("TST", t0 + 39 * 86400, {"settlement_id": d["settlement_id"], "result": "OK", "code": "",
                                        "packet_sha256": hashlib.sha256(p).hexdigest()})
        out.append({"packet": p.decode("ascii"), "expect": "accept", "cents_due": d["cents_due"],
                    "cents_payable": d["cents_payable"]})
        bad = dict(json.loads(p), M=str(int(d["M"]) + 1000))
        try:
            fh.verify_settlement(("flexhours-test", "TEST", "TST", d["settlement_id"]),
                                 bytes.fromhex(d["items_digest"]), fh.dec(bytes.fromhex(d["C_M"])),
                                 int(bad["M"]), int(d["e"], 16), int(d["s"], 16))
            raise AssertionError("false total accepted")
        except fh.Reject as err:
            assert err.code == "E13"
        out.append({"name": "the packet above with M one cent higher; packet hash check skipped",
                    "M": bad["M"], "expect": "reject", "code": "E13"})
    return {"invented_readings": values, "transactions": log, "packets": out,
            "final_state": {k: ch.state[k] for k in sorted(ch.state)}}


def build():
    q = b"QUUX-V01-CS02-with-P256_XMD:SHA-256_SSWU_RO_"
    good = credit_cases()
    gate = [({"c%02d" % i: 10 for i in range(15)}, [], True), ({"c%02d" % i: 10 for i in range(14)}, [], False),
            ({**{"c%02d" % i: 10 for i in range(14)}, "c14": 0}, [], False),
            ({**{"c%02d" % i: 1 for i in range(85)}, "big": 15}, [], True),
            ({**{"c%02d" % i: 1 for i in range(84)}, "big": 15}, [], False),
            ({**{"c%02d" % i: 1 for i in range(84)}, "big": 15}, ["big"], True),
            ({**{"c%02d" % i: -10 for i in range(15)}}, [], True)]
    for c, ad, want in gate:
        assert fh.release_gate(c, ad) == want
    return {
        "about": "Flex Hours settlement protocol 1.0 test vectors. All customers, readings and keys are invented.",
        "protocol": fh.PROTOCOL,
        "parameters": {"curve": "P-256", "G": hx(fh.G), "H": hx(fh.H), "H_msg": fh.H_MSG.decode(),
                       "H_dst": fh.H_DST.decode(), "N_BITS": fh.N_BITS, "proof_len": fh.PROOF_LEN},
        "hash_to_curve_rfc9380_J_1_1": [{"dst": q.decode(), "msg": m, "point": hx(fh.hash_to_curve(m.encode(), q))}
                                        for m in ("", "abc")],
        "hash_to_scalar": [{"tag": t, "fields_hex": [f.hex() for f in fs], "scalar": fh.i32(fh.hash_to_scalar(t, *fs)).hex()}
                           for t, fs in (("TEST", []), ("TEST", [b""]), ("TEST", [b"a", b"bc"]), ("TEST", [b"ab", b"c"]))],
        "commit": [{"v": v, "r": fh.i32(r).hex(), "C": hx(fh.commit(v, r))}
                   for v, r in ((0, 1), (1, 1), (24000000, 2), (5, fh.Q - 1))],
        "credit_proofs": good,
        "credit_proofs_to_reject": credit_rejects(good),
        "rounding": [{"M": str(m), "cents": fh.cents(m)} for m in (0, 499, 500, 1499, 1500, 2500, 210 * 12345, -500, -499, -1500)],
        "release_gate": [{"amounts": c, "addendum": ad, "may_release": w} for c, ad, w in gate],
        "settlement": settlement_cases()}


if __name__ == "__main__":
    data = json.dumps(build(), indent=1, sort_keys=False)
    with open(OUT, "w", newline="\n") as f:
        f.write(data + "\n")
    print("wrote", OUT, len(data), "bytes, sha256", hashlib.sha256((data + "\n").encode()).hexdigest())
