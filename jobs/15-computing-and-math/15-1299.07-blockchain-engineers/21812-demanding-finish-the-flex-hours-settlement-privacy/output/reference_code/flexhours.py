#!/usr/bin/env python3
"""
flexhours.py - Flex Hours settlement protocol 1.0, reference code.

Python 3.8 or later, standard library only. Section numbers are those of the
specification, "Flex Hours settlement protocol, version 1.0".

This code is the meaning of the specification in runnable form. It is written to
be read and compared against, not to be deployed: it is not constant time, so do
not run the proving half on a host that other people can time.
"""
import hashlib
import hmac
import secrets

PROTOCOL = "FLEXHOURS-1.0"

# ---------------------------------------------------------------------------
# NIST P-256                                                     spec s.4.1
# ---------------------------------------------------------------------------
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
Q = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
A = P - 3
B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
G = (0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
     0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)
INF = None                      # the point at infinity
_J0 = (1, 1, 0)                 # the same, in Jacobian coordinates


class Reject(Exception):
    """Raised by every check. .code is the error code in spec s.8.3."""

    def __init__(self, code, text):
        super().__init__(code + " " + text)
        self.code = code


def _dbl(p):
    x, y, z = p
    if not z:
        return p
    d, g = z * z % P, y * y % P
    b = x * g % P
    a = 3 * (x - d) * (x + d) % P
    x3 = (a * a - 8 * b) % P
    return x3, (a * (4 * b - x3) - 8 * g * g) % P, ((y + z) ** 2 - g - d) % P


def _addj(p, q):
    if not p[2]:
        return q
    if not q[2]:
        return p
    x1, y1, z1 = p
    x2, y2, z2 = q
    z11 = z1 * z1 % P
    if z2 == 1:
        u1, s1 = x1, y1
    else:
        z22 = z2 * z2 % P
        u1, s1 = x1 * z22 % P, y1 * z2 * z22 % P
    u2, s2 = x2 * z11 % P, y2 * z1 * z11 % P
    if u1 == u2:
        return _dbl(p) if s1 == s2 else _J0
    h, r = u2 - u1, s2 - s1
    h2 = h * h % P
    h3, v = h * h2 % P, u1 * h2 % P
    x3 = (r * r - h3 - 2 * v) % P
    return x3, (r * (v - x3) - s1 * h3) % P, z1 * z2 * h % P


def _aff(p):
    if not p[2]:
        return INF
    zi = pow(p[2], P - 2, P)
    z2 = zi * zi % P
    return p[0] * z2 % P, p[1] * z2 * zi % P


def _jac(p):
    return _J0 if p is INF else (p[0], p[1], 1)


def add(p, q):
    return _aff(_addj(_jac(p), _jac(q)))


def neg(p):
    return INF if p is INF else (p[0], (-p[1]) % P)


def sub(p, q):
    return add(p, neg(q))


def _mulj(k, p):
    """k * p for any point, 4-bit window."""
    k %= Q
    if not k or p is INF:
        return _J0
    tab = [_J0, _jac(p)]
    for i in range(2, 16):
        tab.append(_dbl(tab[i // 2]) if i % 2 == 0 else _addj(tab[i - 1], tab[1]))
    acc = _J0
    for shift in range(252, -4, -4):
        acc = _dbl(_dbl(_dbl(_dbl(acc))))
        w = (k >> shift) & 15
        if w:
            acc = _addj(acc, tab[w])
    return acc


class _Fixed:
    """k * base for a base point used many times: 64 tables of 15 points."""

    def __init__(self, base):
        self.t, b = [], _jac(base)
        for _ in range(64):
            row, acc = [_J0], _J0
            for _ in range(15):
                acc = _addj(acc, b)
                row.append(_jac(_aff(acc)))
            self.t.append(row)
            b = _dbl(_dbl(_dbl(_dbl(b))))

    def mulj(self, k):
        k %= Q
        acc, i = _J0, 0
        while k:
            if k & 15:
                acc = _addj(acc, self.t[i][k & 15])
            k >>= 4
            i += 1
        return acc


def mul(k, p):
    return _aff(_mulj(k, p))


def on_curve(p):
    return p is not INF and (p[1] * p[1] - (p[0] ** 3 + A * p[0] + B)) % P == 0


# ---------------------------------------------------------------------------
# Encodings                                                      spec s.4.2
# ---------------------------------------------------------------------------
def enc(p):
    """SEC1 compressed, 33 bytes. Infinity is 33 zero bytes (hash input only)."""
    if p is INF:
        return bytes(33)
    return bytes([2 + (p[1] & 1)]) + p[0].to_bytes(32, "big")


def dec(b):
    """Strict decode. Rejects infinity, other lengths, x >= p, off-curve x."""
    if len(b) != 33 or b[0] not in (2, 3):
        raise Reject("E02", "point encoding")
    x = int.from_bytes(b[1:], "big")
    if x >= P:
        raise Reject("E02", "point x not reduced")
    y2 = (x * x * x + A * x + B) % P
    y = pow(y2, (P + 1) // 4, P)
    if y * y % P != y2:
        raise Reject("E02", "point not on curve")
    return (x, y) if (y & 1) == (b[0] & 1) else (x, P - y)


def dec_scalar(b):
    k = int.from_bytes(b, "big")
    if len(b) != 32 or k >= Q:
        raise Reject("E02", "scalar encoding")
    return k


def i32(k):
    return k.to_bytes(32, "big")


def lp(x):
    """Two-byte big-endian length, then the bytes. Strings are ASCII."""
    if isinstance(x, str):
        x = x.encode("ascii")
    return len(x).to_bytes(2, "big") + x


def hash_to_scalar(tag, *fields):
    """Hs in the specification: SHA-512 over length-prefixed fields, mod q."""
    m = lp(PROTOCOL) + lp(tag) + b"".join(lp(f) for f in fields)
    return int.from_bytes(hashlib.sha512(m).digest(), "big") % Q


# ---------------------------------------------------------------------------
# Second generator H, RFC 9380 P256_XMD:SHA-256_SSWU_RO_         spec s.4.3
# ---------------------------------------------------------------------------
def _expand_xmd(msg, dst, n):
    ell = (n + 31) // 32
    dstp = dst + bytes([len(dst)])
    b0 = hashlib.sha256(bytes(64) + msg + n.to_bytes(2, "big") + b"\0" + dstp).digest()
    out = [hashlib.sha256(b0 + b"\1" + dstp).digest()]
    for i in range(2, ell + 1):
        x = bytes(a ^ b for a, b in zip(b0, out[-1]))
        out.append(hashlib.sha256(x + bytes([i]) + dstp).digest())
    return b"".join(out)[:n]


def _sswu(u):
    z = P - 10
    t = (z * z * pow(u, 4, P) + z * u * u) % P
    inv = pow(t, P - 2, P)
    x1 = (-B) * pow(A, P - 2, P) * (1 + inv) % P if inv else B * pow(z * A, P - 2, P) % P
    g1 = (x1 ** 3 + A * x1 + B) % P
    y = pow(g1, (P + 1) // 4, P)
    x = x1
    if y * y % P != g1:
        x = z * u * u * x1 % P
        g2 = (x ** 3 + A * x + B) % P
        y = pow(g2, (P + 1) // 4, P)
    return (x, y) if (y & 1) == (u & 1) else (x, P - y)


def hash_to_curve(msg, dst):
    ub = _expand_xmd(msg, dst, 96)
    u0, u1 = (int.from_bytes(ub[i:i + 48], "big") % P for i in (0, 48))
    return add(_sswu(u0), _sswu(u1))


H_MSG = b"VPL-FLEXHOURS-S2-H"
H_DST = b"FLEXHOURS-1.0-with-P256_XMD:SHA-256_SSWU_RO_"
H = hash_to_curve(H_MSG, H_DST)

_FG, _FH = _Fixed(G), _Fixed(H)


def commit(v, r):
    """C = v.G + r.H. v may be negative; it is taken mod q."""
    return _aff(_addj(_FG.mulj(v), _FH.mulj(r)))


# ---------------------------------------------------------------------------
# Blinding                                                       spec s.4.4
# ---------------------------------------------------------------------------
def blinding(key, channel, season, agg, event_id, slot, kind, rev, salt):
    """HMAC-SHA-512 under the slot's 32-byte blinding key, mod q.
    kind is 'B' baseline, 'A' actual, 'X' credit. salt is 16 fresh bytes."""
    if kind not in ("B", "A", "X") or len(salt) != 16 or len(key) != 32:
        raise ValueError("blinding input")
    m = b"".join(lp(f) for f in (PROTOCOL, "BLIND", channel, season, agg, event_id,
                                 slot, kind, str(rev), salt))
    r = int.from_bytes(hmac.new(key, m, hashlib.sha512).digest(), "big") % Q
    if r == 0:
        raise ValueError("zero blinding, draw a new salt")
    return r


# ---------------------------------------------------------------------------
# Credit proof: X commits to max(0, baseline - actual)           spec s.5
# ---------------------------------------------------------------------------
N_BITS = 25                             # |baseline - actual| < 2^25 Wh
PROOF_LEN = 33 + (N_BITS - 1) * 33 + 32 + (N_BITS + 1) * 96      # 3,353


def fresh_nonce():
    return secrets.randbelow(Q - 1) + 1


def context(channel, season, agg, event_id, slot, base_rev, read_rev, credit_rev):
    return (channel, season, agg, event_id, slot,
            str(base_rev), str(read_rev), str(credit_rev))


def _or_announce(stmt, e0, s0, s1, e):
    """K0 = s0.H - e0.Y0 and K1 = s1.H - e1.Y1 with e1 = e - e0."""
    y0, y1 = stmt
    k0 = _addj(_FH.mulj(s0), _mulj(-e0, y0))
    k1 = _addj(_FH.mulj(s1), _mulj(-(e - e0), y1))
    return _aff(k0), _aff(k1)


def _derive(cb, ca, cx, bits):
    """D, T and bit commitment 0 from the published points."""
    d = sub(cb, ca)
    t = sub(add(cx, cx), d)                     # T = 2X - D commits to |b - a|
    acc = _J0
    for c in reversed(bits):                    # sum of 2^i.C_i, i = 1..24
        acc = _dbl(_addj(acc, _jac(c)))
    c0 = _aff(_addj(_jac(t), _jac(neg(_aff(acc)))))
    return d, t, [c0] + list(bits)


def _challenge(ctx, cb, ca, cx, bits, ann):
    return hash_to_scalar("CREDIT", enc(H), *ctx, enc(cb), enc(ca), enc(cx),
                          *[enc(c) for c in bits], *[enc(k) for k in ann])


def prove_credit(ctx, b, r_b, a, r_a, r_x, nonce=fresh_nonce):
    """Returns the 3,353-byte proof. Its first 33 bytes are X."""
    d = b - a
    c = max(0, d)
    t = abs(d)
    if not (0 <= b < 1 << N_BITS and 0 <= a < 1 << N_BITS):
        raise ValueError("reading out of range")
    return _prove(ctx, commit(b, r_b), commit(a, r_a), d, (r_b - r_a) % Q, c, t, r_x, nonce)


def _prove(ctx, cb, ca, d, r_d, c, t, r_x, nonce):
    # Kept apart from prove_credit so that tests can feed it false claims.
    cx = commit(c, r_x)
    r_t = (2 * r_x - r_d) % Q
    rb = [0] + [nonce() for _ in range(1, N_BITS)]
    rb[0] = (r_t - sum(r << i for i, r in enumerate(rb))) % Q
    bits = [commit((t >> i) & 1, rb[i]) for i in range(1, N_BITS)]
    dd, _, cs = _derive(cb, ca, cx, bits)

    # 26 either/or statements. Each is (Y0, Y1), true branch, its blinding.
    stmts = [((ci, sub(ci, G)), (t >> i) & 1, rb[i]) for i, ci in enumerate(cs)]
    stmts.append(((cx, sub(cx, dd)), 0 if c == 0 else 1, r_x if c == 0 else (r_x - r_d) % Q))

    ann, hold = [], []
    for ys, true, r in stmts:
        k, e_f, s_f = nonce(), nonce(), nonce()
        real = _aff(_FH.mulj(k))
        fake = _aff(_addj(_FH.mulj(s_f), _mulj(-e_f, ys[1 - true])))
        ann += [real, fake] if true == 0 else [fake, real]
        hold.append((true, r, k, e_f, s_f))
    e = _challenge(ctx, cb, ca, cx, bits, ann)
    out = [enc(cx)] + [enc(x) for x in bits] + [i32(e)]
    for true, r, k, e_f, s_f in hold:
        e_t = (e - e_f) % Q
        s_t = (k + e_t * r) % Q
        out += [i32(e_t), i32(s_t), i32(s_f)] if true == 0 else [i32(e_f), i32(s_f), i32(s_t)]
    return b"".join(out)


def verify_credit(ctx, cb, ca, proof):
    """Returns X if the proof holds, otherwise raises Reject."""
    if len(proof) != PROOF_LEN:
        raise Reject("E02", "proof length")
    pts = [dec(proof[33 * i:33 * i + 33]) for i in range(N_BITS)]
    cx, bits, o = pts[0], pts[1:], 33 * N_BITS
    sc = [dec_scalar(proof[j:j + 32]) for j in range(o, PROOF_LEN, 32)]
    e, resp = sc[0], sc[1:]
    d, _, cs = _derive(cb, ca, cx, bits)
    stmts = [(ci, sub(ci, G)) for ci in cs] + [(cx, sub(cx, d))]
    ann = []
    for i, ys in enumerate(stmts):
        ann += _or_announce(ys, resp[3 * i], resp[3 * i + 1], resp[3 * i + 2], e)
    if _challenge(ctx, cb, ca, cx, bits, ann) != e:
        raise Reject("E07", "credit proof")
    return cx


# ---------------------------------------------------------------------------
# Settlement                                                     spec s.6
# ---------------------------------------------------------------------------
def items_digest(items):
    """items: (season, event_id, slot, credit_rev, sign, rate). Sorted, hashed."""
    m = lp(PROTOCOL) + lp("ITEMS")
    for s, e, slot, rev, sign, rate in sorted(items):
        for f in (s, e, slot, str(rev), "%+d" % sign, str(rate)):
            m += lp(f)
    return hashlib.sha256(m).digest()


def settlement_point(weighted):
    """weighted: (sign, rate, X). Returns the sum of sign.rate.X."""
    by = {}
    for sign, rate, x in weighted:
        w = sign * rate
        by[w] = _addj(by.get(w, _J0), _jac(x))
    acc = _J0
    for w, p in by.items():
        acc = _addj(acc, _mulj(w, _aff(p)))
    return _aff(acc)


def cents(m):
    """M (thousandths of a cent) to whole cents, halves away from zero."""
    return (m + 500) // 1000 if m >= 0 else -((-m + 500) // 1000)


def _settle_challenge(sctx, digest, cm, m, k):
    return hash_to_scalar("SETTLE", enc(H), *sctx, digest, enc(cm), str(m), enc(k))


def prove_settlement(sctx, digest, cm, m, rho, nonce=fresh_nonce):
    """sctx = (channel, season, agg, settlement_id). Returns (e, s)."""
    if cm != commit(m, rho):
        raise ValueError("M and rho do not open the settlement point")
    k = nonce()
    e = _settle_challenge(sctx, digest, cm, m, _aff(_FH.mulj(k)))
    return e, (k + e * rho) % Q


def verify_settlement(sctx, digest, cm, m, e, s):
    y = sub(cm, commit(m, 0))
    k = _aff(_addj(_FH.mulj(s), _mulj(-e, y)))
    if _settle_challenge(sctx, digest, cm, m, k) != e:
        raise Reject("E13", "settlement amount does not match the ledger")
    return cents(m)


# ---------------------------------------------------------------------------
# Opening one record for its customer or for Commission staff    spec s.6.5
# ---------------------------------------------------------------------------
def verify_opening(c_hex, v, r_hex):
    return (0 <= v < 1 << N_BITS
            and enc(commit(v, dec_scalar(bytes.fromhex(r_hex)))).hex() == c_hex)


# ---------------------------------------------------------------------------
# Release gate, CEUD-07 section 2                                spec s.7
# ---------------------------------------------------------------------------
def release_gate(contrib, addendum=()):
    """contrib: {customer: amount}. addendum: customers whose signed data
    addendum lifts the 15 percent limit for this recipient. Integers only."""
    nz = {k: abs(v) for k, v in contrib.items() if v}
    tot = sum(nz.values())
    big = max((v for k, v in nz.items() if k not in addendum), default=0)
    return len(nz) >= 15 and big * 100 <= 15 * tot
