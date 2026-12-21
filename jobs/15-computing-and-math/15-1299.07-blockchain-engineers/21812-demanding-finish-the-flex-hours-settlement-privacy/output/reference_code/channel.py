"""
channel.py - the season 2 chaincode rules (spec s.8) as an in-memory model.

Each method is one chaincode function and takes what the specification says the
transaction carries. The state dictionary uses the state keys of spec s.8.1, and
a failed check raises Reject with the error code of spec s.8.3 and writes nothing.
"""
import re

import flexhours as fh
from flexhours import Reject

MAX_POINT_ROWS = 500        # BASE or READ rows in one transaction
MAX_PROOF_ROWS = 200        # credit proofs in one transaction
MAX_ITEMS = 2400            # items in one settlement, carry included
HEX = re.compile(r"^[0-9a-f]*$")


def _need(ok, code, text):
    if not ok:
        raise Reject(code, text)


def _point(h):
    _need(isinstance(h, str) and HEX.match(h) and len(h) == 66, "E02", "point hex")
    return fh.dec(bytes.fromhex(h))


def _salt(h):
    _need(isinstance(h, str) and HEX.match(h) and len(h) == 32, "E02", "salt hex")


class Channel:
    def __init__(self, channel, aggs):
        self.channel, self.aggs, self.state = channel, set(aggs), {}

    # -- helpers ----------------------------------------------------------
    def get(self, *key):
        return self.state.get("~".join(map(str, key)))

    def _put(self, writes):
        self.state.update({"~".join(map(str, k)): v for k, v in writes.items()})

    def _company(self, caller, agg=None):
        _need(caller == "VPL", "E01", "only the Company may call this")
        _need(agg is None or agg in self.aggs, "E05", "aggregator")

    def _event(self, event_id):
        ev = self.get("EVENT", event_id)
        _need(ev, "E05", "event")
        return ev

    @staticmethod
    def _rows(h, limit):
        rows = h["rows"]
        _need(0 < len(rows) <= limit, "E10", "batch size")
        _need(len({r["slot"] for r in rows}) == len(rows), "E04", "slot twice in batch")
        return rows

    # -- set-up -----------------------------------------------------------
    def put_event(self, caller, ts, h):
        self._company(caller)
        _need(not self.get("EVENT", h["event_id"]), "E04", "event exists")
        _need(h["mode"] in ("LIVE", "RESTATED") and h["rate"] > 0, "E02", "event fields")
        _need(h["notice_ts"] < h["start_ts"] < h["end_ts"], "E02", "event times")
        _need(h["mode"] == "RESTATED" or ts < h["notice_ts"], "E06", "after notice")
        self._put({("EVENT", h["event_id"]): dict(h)})

    def put_roster(self, caller, ts, h):
        self._company(caller, h["agg"])
        last = self.get("ROSTER", h["season"], h["agg"], "latest") or 0
        _need(h["version"] == last + 1, "E04", "roster version")
        _need(len(set(h["slots"])) == len(h["slots"]) > 0, "E02", "roster slots")
        _need(all(re.match("^%s-[0-9]{4}$" % h["agg"], s) for s in h["slots"]), "E02", "slot form")
        self._put({("ROSTER", h["season"], h["agg"], h["version"]): dict(h),
                   ("ROSTER", h["season"], h["agg"], "latest"): h["version"]})

    # -- before the event -------------------------------------------------
    def post_base(self, caller, ts, h):
        self._company(caller, h["agg"])
        ev, agg, w = self._event(h["event_id"]), h["agg"], {}
        _need(not self.get("CLOSED", h["event_id"], agg), "E06", "baselines closed")
        _need(ev["mode"] == "RESTATED" or ts < ev["notice_ts"], "E06", "after notice")
        v = self.get("ROSTER", ev["season"], agg, "latest")
        _need(v, "E05", "no roster")
        on = set(self.get("ROSTER", ev["season"], agg, v)["slots"])
        for r in self._rows(h, MAX_POINT_ROWS):
            _need(r["slot"] in on, "E05", "slot not on roster")
            _need(not self.get("BASE", h["event_id"], r["slot"]), "E04", "baseline exists")
            _point(r["C"]), _salt(r["salt"])
            w[("BASE", h["event_id"], r["slot"])] = {"rev": 1, "salt": r["salt"], "C": r["C"]}
        self._put(w)

    def close_base(self, caller, ts, h):
        self._company(caller, h["agg"])
        ev = self._event(h["event_id"])
        _need(not self.get("CLOSED", h["event_id"], h["agg"]), "E04", "already closed")
        _need(ev["mode"] == "RESTATED" or ts < ev["notice_ts"], "E06", "after notice")
        _need(h["roster_version"] == self.get("ROSTER", ev["season"], h["agg"], "latest"),
              "E04", "not the latest roster")
        slots = self.get("ROSTER", ev["season"], h["agg"], h["roster_version"])["slots"]
        _need(h["n"] == len(slots) and all(self.get("BASE", h["event_id"], s) for s in slots),
              "E08", "roster and baselines differ")
        self._put({("CLOSED", h["event_id"], h["agg"]):
                   {"roster_version": h["roster_version"], "n": h["n"], "ts": ts}})

    # -- after the event --------------------------------------------------
    def post_read(self, caller, ts, h):
        self._company(caller, h["agg"])
        ev, w = self._event(h["event_id"]), {}
        _need(self.get("CLOSED", h["event_id"], h["agg"]), "E03", "baselines not closed")
        _need(ts >= ev["end_ts"], "E03", "event not over")
        for r in self._rows(h, MAX_POINT_ROWS):
            _need(r["slot"].startswith(h["agg"] + "-") and self.get("BASE", h["event_id"], r["slot"]),
                  "E05", "slot not in event")
            old = self.get("READ", h["event_id"], r["slot"])
            _need(r["rev"] == (old["rev"] if old else 0) + 1, "E04", "reading revision")
            _need(not old or old["C"] != r["C"], "E04", "commitment repeated")
            _need((r["status"], r["code"]) in (("FINAL", ""), ("FINAL", "R01"), ("FINAL", "R02"),
                  ("FINAL", "R03"), ("PROVISIONAL", "R02"), ("PROVISIONAL", "R03"),
                  ("SUBSTITUTE", "R02"), ("SUBSTITUTE", "R03")), "E02", "status and code")
            _point(r["C"]), _salt(r["salt"])
            w[("READ", h["event_id"], r["slot"])] = {k: r[k] for k in ("rev", "salt", "C", "status", "code")}
        self._put(w)

    def post_credit(self, caller, ts, h, blob):
        self._company(caller, h["agg"])
        ev, w = self._event(h["event_id"]), {}
        rows = self._rows(h, MAX_PROOF_ROWS)
        _need(len(blob) == fh.PROOF_LEN * len(rows), "E02", "proof bytes")
        for i, r in enumerate(rows):
            _need(r["slot"].startswith(h["agg"] + "-"), "E05", "slot of another aggregator")
            b, a = (self.get(k, h["event_id"], r["slot"]) for k in ("BASE", "READ"))
            old = self.get("CREDIT", h["event_id"], r["slot"])
            _need(b and a, "E05", "no baseline or reading")
            _need(a["status"] != "PROVISIONAL", "E09", "reading is provisional")
            _need((r["base_rev"], r["read_rev"]) == (b["rev"], a["rev"]), "E04", "not the latest reading")
            _need(r["credit_rev"] == (old["rev"] if old else 0) + 1, "E04", "credit revision")
            _salt(r["salt"])
            ctx = fh.context(self.channel, ev["season"], h["agg"], h["event_id"], r["slot"],
                             r["base_rev"], r["read_rev"], r["credit_rev"])
            x = fh.verify_credit(ctx, _point(b["C"]), _point(a["C"]),
                                 blob[i * fh.PROOF_LEN:(i + 1) * fh.PROOF_LEN])
            w[("CREDIT", h["event_id"], r["slot"])] = {
                "rev": r["credit_rev"], "base_rev": r["base_rev"], "read_rev": r["read_rev"],
                "salt": r["salt"], "X": fh.enc(x).hex()}
        self._put(w)

    # -- settlement -------------------------------------------------------
    def build_items(self, agg, event_id, carry):
        """The items of a settlement, from state alone. Anyone can call this."""
        items, pts, marks, whole = [], [], {}, {}

        def current(ev_id, slot):
            c, a = self.get("CREDIT", ev_id, slot), self.get("READ", ev_id, slot)
            _need(c and a and c["read_rev"] == a["rev"], "E08", "credit missing or out of date")
            return c

        def put(ev, slot, rec, sign):
            items.append((ev["season"], ev["event_id"], slot, rec["rev"], sign, ev["rate"]))
            pts.append((sign, ev["rate"], _point(rec["X"])))

        def slots_of(ev):
            c = self.get("CLOSED", ev["event_id"], agg)
            _need(c, "E03", "baselines not closed")
            return self.get("ROSTER", ev["season"], agg, c["roster_version"])["slots"]

        if event_id is not None:
            ev = self._event(event_id)
            _need(ev["mode"] == "LIVE", "E12", "a restated event is settled only as carry")
            for s in slots_of(ev):
                _need(not self.get("SETTLED", event_id, s), "E11", "event already settled")
                c = current(event_id, s)
                put(ev, s, c, 1)
                marks[("SETTLED", event_id, s)] = {"rev": c["rev"], "X": c["X"]}
        _need(len({(c["event_id"], c["slot"]) for c in carry}) == len(carry), "E12", "carry item twice")
        for c in carry:
            ev, s = self._event(c["event_id"]), c["slot"]
            _need(c["event_id"] != event_id and s.startswith(agg + "-"), "E12", "carry item")
            cur, was = current(c["event_id"], s), self.get("SETTLED", c["event_id"], s)
            _need(not was or cur["rev"] > was["rev"], "E12", "nothing to carry")
            put(ev, s, cur, 1)
            if was:
                put(ev, s, was, -1)
            else:
                whole.setdefault(c["event_id"], set()).add(s)   # restated, or held by the gate
            marks[("SETTLED", c["event_id"], s)] = {"rev": cur["rev"], "X": cur["X"]}
        for e, got in whole.items():
            _need(got == set(slots_of(self._event(e))), "E12", "unsettled event carried in part")
        _need(items, "E08", "nothing to settle")
        _need(len(items) <= MAX_ITEMS, "E10", "too many items")
        return items, fh.settlement_point(pts), marks, any(self._event(e)["mode"] == "RESTATED" for e in whole)

    def settle(self, caller, ts, h):
        self._company(caller, h["agg"])
        _need(not self.get("SETTLE", h["settlement_id"]), "E11", "settlement exists")
        ev = self._event(h["event_id"]) if h["event_id"] is not None else None
        _need(ev is None or ev["season"] == h["season"], "E02", "season")
        items, cm, marks, restated = self.build_items(h["agg"], h["event_id"], h["carry"])
        _need(h["prior_paid_cents"] == 0 or (restated and h["prior_paid_cents"] > 0),
              "E12", "prior payment without a restated event")
        _need(HEX.match(h["packet_sha256"]) and len(h["packet_sha256"]) == 64, "E02", "packet hash")
        w = dict(marks)
        w[("SETTLE", h["settlement_id"])] = dict(
            h, n_items=len(items), items_digest=fh.items_digest(items).hex(), C_M=fh.enc(cm).hex())
        self._put(w)

    def ack(self, caller, ts, h):
        st = self.get("SETTLE", h["settlement_id"])
        _need(st, "E05", "settlement")
        _need(caller == st["agg"], "E01", "only the aggregator being settled")
        _need(not self.get("ACK", h["settlement_id"]), "E04", "already acknowledged")
        _need(h["result"] in ("OK", "DISPUTE"), "E02", "result")
        _need(h["packet_sha256"] == st["packet_sha256"] or h["result"] == "DISPUTE", "E02", "packet hash")
        self._put({("ACK", h["settlement_id"]): dict(h, ts=ts)})
