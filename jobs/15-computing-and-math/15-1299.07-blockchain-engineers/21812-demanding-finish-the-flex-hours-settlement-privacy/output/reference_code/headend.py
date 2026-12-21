"""
headend.py - the Company's side (make a settlement) and the aggregator's side
(check it). Keys here are held in memory; in production the blinding keys never
leave the HSM and blinding() is an HSM call.
"""
import hashlib
import json
import secrets

import flexhours as fh
from channel import MAX_POINT_ROWS, MAX_PROOF_ROWS, Channel


def batches(rows, n):
    return [rows[i:i + n] for i in range(0, len(rows), n)]


class HeadEnd:
    def __init__(self, ch, rand=secrets.token_bytes, nonce=fh.fresh_nonce):
        self.ch, self.rand, self.nonce = ch, rand, nonce
        self.keys, self.val = {}, {}        # slot key; opening of every record

    def _blind(self, ev, agg, slot, kind, rev):
        if (ev["season"], slot) not in self.keys:
            self.keys[(ev["season"], slot)] = self.rand(32)
        key = self.keys[(ev["season"], slot)]
        salt = self.rand(16)
        return salt.hex(), fh.blinding(key, self.ch.channel, ev["season"], agg,
                                       ev["event_id"], slot, kind, rev, salt)

    def _record(self, ev, agg, slot, kind, rev, v):
        salt, r = self._blind(ev, agg, slot, kind, rev)
        self.val[(ev["event_id"], slot, kind, rev)] = (v, r)
        return {"slot": slot, "salt": salt, "C": fh.enc(fh.commit(v, r)).hex()}

    def baselines(self, ts, event_id, agg, wh):
        ev = self.ch.get("EVENT", event_id)
        rows = [self._record(ev, agg, s, "B", 1, v) for s, v in wh.items()]
        for b in batches(rows, MAX_POINT_ROWS):
            self.ch.post_base("VPL", ts, {"event_id": event_id, "agg": agg, "rows": b})
        self.ch.close_base("VPL", ts, {"event_id": event_id, "agg": agg, "n": len(wh),
                           "roster_version": self.ch.get("ROSTER", ev["season"], agg, "latest")})

    def readings(self, ts, event_id, agg, wh, status="FINAL", code=""):
        ev, rows = self.ch.get("EVENT", event_id), []
        for s, v in wh.items():
            old = self.ch.get("READ", event_id, s)
            rev = (old["rev"] if old else 0) + 1
            rows.append(dict(self._record(ev, agg, s, "A", rev, v), rev=rev, status=status, code=code))
        for b in batches(rows, MAX_POINT_ROWS):
            self.ch.post_read("VPL", ts, {"event_id": event_id, "agg": agg, "rows": b})

    def credits(self, ts, event_id, agg, slots):
        """Proves and posts. Returns the transactions, for size checks and vectors."""
        ev, sent = self.ch.get("EVENT", event_id), []
        for group in batches(list(slots), MAX_PROOF_ROWS):
            rows, blob = [], b""
            for s in group:
                a_rev = self.ch.get("READ", event_id, s)["rev"]
                old = self.ch.get("CREDIT", event_id, s)
                x_rev = (old["rev"] if old else 0) + 1
                (b, r_b), (a, r_a) = self.val[(event_id, s, "B", 1)], self.val[(event_id, s, "A", a_rev)]
                salt, r_x = self._blind(ev, agg, s, "X", x_rev)
                self.val[(event_id, s, "X", x_rev)] = (max(0, b - a), r_x)
                ctx = fh.context(self.ch.channel, ev["season"], agg, event_id, s, 1, a_rev, x_rev)
                blob += fh.prove_credit(ctx, b, r_b, a, r_a, r_x, self.nonce)
                rows.append({"slot": s, "base_rev": 1, "read_rev": a_rev, "credit_rev": x_rev, "salt": salt})
            h = {"event_id": event_id, "agg": agg, "rows": rows}
            self.ch.post_credit("VPL", ts, h, blob)
            sent.append((h, blob))
        return sent

    def settle(self, ts, season, agg, event_id, settlement_id, carry=(), prior_paid_cents=0,
               customer_of=None, addendum=(), enforce_gate=True):
        """Builds the packet, applies the release gate, posts SETTLE, returns the packet bytes."""
        items, cm, _, _ = self.ch.build_items(agg, event_id, list(carry))
        m = rho = 0
        who = {}
        for _, e, slot, rev, sign, rate in items:
            v, r = self.val[(e, slot, "X", rev)]
            m, rho = m + sign * rate * v, (rho + sign * rate * r) % fh.Q
            c = customer_of[(e, slot)] if customer_of else slot
            who[c] = who.get(c, 0) + sign * rate * v
        if enforce_gate and not fh.release_gate(who, addendum):
            raise fh.Reject("GATE", "this amount may not be released; hold and carry (spec s.7)")
        dig = fh.items_digest(items)
        e, s = fh.prove_settlement((self.ch.channel, season, agg, settlement_id), dig, cm, m, rho, self.nonce)
        packet = json.dumps({
            "protocol": fh.PROTOCOL, "type": "SETTLEMENT", "channel": self.ch.channel, "season": season,
            "agg": agg, "settlement_id": settlement_id, "event_id": event_id,
            "items_digest": dig.hex(), "C_M": fh.enc(cm).hex(), "M": str(m),
            "cents_due": fh.cents(m), "prior_paid_cents": prior_paid_cents,
            "cents_payable": fh.cents(m) - prior_paid_cents,
            "e": fh.i32(e).hex(), "s": fh.i32(s).hex(), "salt": self.rand(32).hex()},
            indent=1, sort_keys=True).encode()
        self.ch.settle("VPL", ts, {"settlement_id": settlement_id, "season": season, "event_id": event_id, "agg": agg,
                       "carry": list(carry), "prior_paid_cents": prior_paid_cents,
                       "packet_sha256": hashlib.sha256(packet).hexdigest()})
        return packet


def check_packet(ch: Channel, agg, packet: bytes):
    """Aggregator or Commission staff. Uses the channel and the packet, nothing
    else. Returns the packet's fields if every check in spec s.6.4 passes."""
    p = json.loads(packet)
    st = ch.get("SETTLE", p["settlement_id"])
    if not st or st["packet_sha256"] != hashlib.sha256(packet).hexdigest():
        raise fh.Reject("E13", "packet is not the one on the ledger")
    same = {"protocol": fh.PROTOCOL, "type": "SETTLEMENT", "channel": ch.channel, "agg": agg,
            "season": st["season"], "event_id": st["event_id"], "items_digest": st["items_digest"], "C_M": st["C_M"],
            "prior_paid_cents": st["prior_paid_cents"]}
    if any(p[k] != v for k, v in same.items()):
        raise fh.Reject("E13", "packet and ledger differ")
    m = int(p["M"])
    if str(m) != p["M"]:
        raise fh.Reject("E02", "M encoding")
    due = fh.verify_settlement((ch.channel, p["season"], agg, p["settlement_id"]),
                               bytes.fromhex(p["items_digest"]), fh.dec(bytes.fromhex(p["C_M"])), m,
                               fh.dec_scalar(bytes.fromhex(p["e"])), fh.dec_scalar(bytes.fromhex(p["s"])))
    if p["cents_due"] != due or p["cents_payable"] != due - p["prior_paid_cents"]:
        raise fh.Reject("E13", "cents do not follow from M")
    return p


def recheck_credits(ch: Channel, sent):
    """An aggregator or staff re-running every credit proof from its own copy."""
    for h, blob in sent:
        ev = ch.get("EVENT", h["event_id"])
        for i, r in enumerate(h["rows"]):
            b, c = ch.get("BASE", h["event_id"], r["slot"]), ch.get("CREDIT", h["event_id"], r["slot"])
            a = ch.get("READ", h["event_id"], r["slot"])
            if (c["rev"], a["rev"]) != (r["credit_rev"], r["read_rev"]):
                continue                        # superseded by a later revision
            ctx = fh.context(ch.channel, ev["season"], h["agg"], h["event_id"], r["slot"],
                             r["base_rev"], r["read_rev"], r["credit_rev"])
            x = fh.verify_credit(ctx, fh.dec(bytes.fromhex(b["C"])), fh.dec(bytes.fromhex(a["C"])),
                                 blob[i * fh.PROOF_LEN:(i + 1) * fh.PROOF_LEN])
            if fh.enc(x).hex() != c["X"]:
                raise fh.Reject("E07", "credit on ledger differs from proof")
