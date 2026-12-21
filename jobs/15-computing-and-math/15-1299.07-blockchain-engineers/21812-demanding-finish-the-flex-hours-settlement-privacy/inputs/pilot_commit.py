#!/usr/bin/env python3
"""
pilot_commit.py - Flex Hours pilot, head-end side (protocol v0.4)

Runs on the head-end adapter host. Standard library only so it can go on the
locked-down image. The Go chaincode (flexhours-cc 0.4.2) does the same maths.

  C. Wang   2025-11-18  first cut
  C. Wang   2025-12-09  derive blinding instead of storing it (HSM can do HMAC)
  C. Wang   2026-01-06  corrections, settlement record
"""
import csv
import hashlib
import hmac
import json

# ---- NIST P-256 -----------------------------------------------------------
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
Q = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
A = P - 3
B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
G = (0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
     0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)
INF = None


def _jdbl(p):
    x, y, z = p
    if not z:
        return p
    d = z * z % P
    g = y * y % P
    b = x * g % P
    a = 3 * (x - d) * (x + d) % P
    x3 = (a * a - 8 * b) % P
    return x3, (a * (4 * b - x3) - 8 * g * g) % P, ((y + z) ** 2 - g - d) % P


def _jadd(p, q):
    if not p[2]:
        return q
    if not q[2]:
        return p
    x1, y1, z1 = p
    x2, y2, z2 = q
    z11, z22 = z1 * z1 % P, z2 * z2 % P
    u1, u2 = x1 * z22 % P, x2 * z11 % P
    s1, s2 = y1 * z2 * z22 % P, y2 * z1 * z11 % P
    if u1 == u2:
        return _jdbl(p) if s1 == s2 else (1, 1, 0)
    h, r = u2 - u1, s2 - s1
    h2 = h * h % P
    h3, v = h * h2 % P, u1 * h2 % P
    x3 = (r * r - h3 - 2 * v) % P
    return x3, (r * (v - x3) - s1 * h3) % P, z1 * z2 * h % P


def _to_j(p):
    return (1, 1, 0) if p is INF else (p[0], p[1], 1)


def _to_a(p):
    if not p[2]:
        return INF
    zi = pow(p[2], -1, P)
    z2 = zi * zi % P
    return p[0] * z2 % P, p[1] * z2 * zi % P


def add(p, q):
    return _to_a(_jadd(_to_j(p), _to_j(q)))


def neg(p):
    return INF if p is INF else (p[0], (-p[1]) % P)


def mul(k, p):
    k %= Q
    acc, cur = (1, 1, 0), _to_j(p)
    while k:
        if k & 1:
            acc = _jadd(acc, cur)
        cur = _jdbl(cur)
        k >>= 1
    return _to_a(acc)


def enc(p):
    """SEC1 compressed, hex. Point at infinity is '00'."""
    if p is INF:
        return "00"
    return ("03" if p[1] & 1 else "02") + format(p[0], "064x")


def dec(s):
    if s == "00":
        return INF
    x = int(s[2:], 16)
    y = pow((x * x * x + A * x + B) % P, (P + 1) // 4, P)
    if (y * y - (x * x * x + A * x + B)) % P:
        raise ValueError("not on curve: " + s)
    if (y & 1) != (int(s[:2], 16) & 1):
        y = P - y
    return x, y


# ---- generators -----------------------------------------------------------
H_LABEL = b"VPL-FLEXHOURS-PILOT-H"


def make_h(label=H_LABEL):
    # public label -> H. Anyone can re-run this and get the same point.
    return mul(int.from_bytes(hashlib.sha256(label).digest(), "big"), G)


H = make_h()


# ---- commitments ----------------------------------------------------------
def blinding(meter_key: bytes, event_id: str, kind: str) -> int:
    """kind is 'B' (baseline) or 'A' (actual). See v0.4 s.4.2."""
    msg = f"{event_id}|{kind}".encode()
    return int.from_bytes(hmac.new(meter_key, msg, hashlib.sha256).digest(), "big") % Q


def commit(wh: int, r: int):
    return add(mul(wh, G), mul(r, H))


def commit_reading(meter_key, event_id, kind, wh):
    return enc(commit(wh, blinding(meter_key, event_id, kind)))


# ---- settlement -----------------------------------------------------------
def settle(rows):
    """rows: [(meter_key, event_id, baseline_wh, actual_wh), ...] for one
    aggregator and one event, latest revision of each reading.
    Returns (net_wh, R) which go on the ledger."""
    net = sum(b - a for _, _, b, a in rows)
    R = sum(blinding(k, e, "B") - blinding(k, e, "A") for k, e, _, _ in rows) % Q
    return net, R


def check_settlement(pairs, net, R):
    """pairs: [(C_B, C_A), ...] hex, read back from the ledger."""
    acc = INF
    for cb, ca in pairs:
        acc = add(acc, add(dec(cb), neg(dec(ca))))
    return acc == commit(net, R)


# ---- ledger check ---------------------------------------------------------
def check_ledger(ledger_path, roster):
    """roster: {meter_no: aggregator}. Re-checks every SETTLE record."""
    latest, settles = {}, []
    with open(ledger_path) as fh:
        for line in fh:
            t = json.loads(line)
            if t["type"] == "COMMIT":
                latest[(t["meter_no"], t["event_id"], t["kind"])] = t["C"]
            elif t["type"] == "SETTLE":
                settles.append(t)
    for s in settles:
        ms = [m for m, a in roster.items() if a == s["aggregator"]]
        pairs = [(latest[(m, s["event_id"], "B")], latest[(m, s["event_id"], "A")]) for m in ms]
        ok = check_settlement(pairs, s["net_wh"], int(s["R"], 16))
        print(s["event_id"], s["aggregator"], len(ms), s["net_wh"], "OK" if ok else "FAIL")


if __name__ == "__main__":
    import sys
    # usage: pilot_commit.py pilot_ledger_export.jsonl roster.csv
    with open(sys.argv[2], newline="") as fh:
        check_ledger(sys.argv[1], {r["meter_no"]: r["aggregator"] for r in csv.DictReader(fh)})
