#!/usr/bin/env python3
"""SireLine 2.4.1 - parentage and pedigree kinship for managed populations.

Single-file distribution. Standard library only, Python 3.8 or later.
(c) 2019-2025 Tinicum Scientific Software, Essington PA
"""
import argparse
import csv
import json
import math
import random
import sys

__version__ = "2.4.1"

MISSING_PARENT = ("", "WILD", "UNK")


# ---------------------------------------------------------------- input

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return [{k.strip().upper(): (v or "").strip() for k, v in row.items()}
                for row in csv.DictReader(fh)]


def read_panel(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def parse_genotype(text):
    if not text or "/" not in text:
        return None
    a, b = text.split("/")
    if a == "0" or b == "0":
        return None
    return tuple(sorted((int(a), int(b))))


def load_genotypes(path, loci):
    birds = {}
    for row in read_csv(path):
        birds[row["ID"]] = {
            "sex": row["SEX"],
            "g": {l: parse_genotype(row.get(l.upper(), "")) for l in loci},
        }
    return birds


# ---------------------------------------------------------------- freq

def allele_freqs(birds, locus):
    counts = {}
    n = 0
    for b in birds.values():
        g = b["g"][locus]
        if g is None:
            continue
        n += 1
        for a in g:
            counts[a] = counts.get(a, 0) + 1
    return {a: c / (2.0 * n) for a, c in counts.items()} if n else {}, n


def cmd_freq(args):
    panel = read_panel(args.panel)
    loci = [l["name"] for l in panel["loci"] if l.get("active", True)]
    birds = load_genotypes(args.genotypes, loci)
    w = csv.writer(args.out)
    w.writerow(["LOCUS", "N", "K", "HO", "HE"])
    for l in loci:
        p, n = allele_freqs(birds, l)
        het = sum(1 for b in birds.values() if b["g"][l] and b["g"][l][0] != b["g"][l][1])
        he = 1.0 - sum(x * x for x in p.values())
        w.writerow([l, n, len(p), "%.4f" % (het / n if n else 0), "%.4f" % he])


# ---------------------------------------------------------------- assign

def prob_random(o, p):
    a, b = o
    return p[a] ** 2 if a == b else 2 * p[a] * p[b]


def share(a, parent):
    return (parent[0] == a) * 0.5 + (parent[1] == a) * 0.5


def prob_one(o, parent, p):
    a, b = o
    if a == b:
        return share(a, parent) * p[a]
    return share(a, parent) * p[b] + share(b, parent) * p[a]


def prob_two(o, m, c):
    a, b = o
    if a == b:
        return share(a, m) * share(a, c)
    return share(a, m) * share(b, c) + share(b, m) * share(a, c)


def locus_lr(o, known, cand, p, e):
    po = prob_random(o, p)
    k = 1.0 - e
    if known is None:
        return k * k * prob_one(o, cand, p) / po + (1 - k * k)
    tm = prob_one(o, known, p)
    rest = 3 * e * e * k + e ** 3
    num = k ** 3 * prob_two(o, known, cand) + e * k * k * (tm + 2 * po) + rest * po
    den = k ** 3 * tm + e * k * k * (tm + 2 * po) + rest * po
    return num / den


def lod(o, known, cand, freqs, e):
    total, mism, typed = 0.0, 0, 0
    for l, p in freqs.items():
        go, gc = o[l], cand[l]
        if go is None or gc is None:
            continue
        gk = known[l] if known else None
        typed += 1
        ok = prob_two(go, gk, gc) if gk else prob_one(go, gc, p)
        if ok == 0:
            mism += 1
        total += math.log(locus_lr(go, gk, gc, p, e))
    return total, mism, typed


def best_and_delta(scores):
    ranked = sorted(scores, key=lambda s: -s[1])
    if not ranked or ranked[0][1] <= 0:
        return None, 0.0
    second = ranked[1][1] if len(ranked) > 1 else 0.0
    return ranked[0][0], ranked[0][1] - max(second, 0.0)


def draw(p, rng):
    u, c = rng.random(), 0.0
    for a, x in p.items():
        c += x
        if u <= c:
            return a
    return a


def critical_delta(freqs, ncand, has_known, panel):
    rng = random.Random(panel.get("seed", 1))
    e = panel["error_rate"]
    prop = panel.get("prop_sampled", 1.0)
    miss = panel.get("missing_rate", 0.0)

    def person():
        return {l: tuple(sorted((draw(p, rng), draw(p, rng)))) for l, p in freqs.items()}

    def observe(g):
        out = {}
        for l, p in freqs.items():
            if rng.random() < miss:
                out[l] = None
            elif rng.random() < e:
                out[l] = tuple(sorted((draw(p, rng), draw(p, rng))))
            else:
                out[l] = g[l]
        return out

    res = []
    for _ in range(panel.get("simulations", 2000)):
        m, f = person(), person()
        o = {l: tuple(sorted((rng.choice(m[l]), rng.choice(f[l])))) for l in freqs}
        obs_o, obs_m = observe(o), observe(m) if has_known else None
        present = rng.random() < prop
        cands = [("true", observe(f))] if present else []
        while len(cands) < ncand:
            cands.append(("x%d" % len(cands), observe(person())))
        sc = [(n, lod(obs_o, obs_m, c, freqs, e)[0]) for n, c in cands]
        top, d = best_and_delta(sc)
        if top is not None:
            res.append((d, top == "true"))
    return thresholds(res)


def thresholds(res):
    res.sort(key=lambda r: -r[0])
    crit = {95: None, 80: None}
    good = 0
    for i, (d, ok) in enumerate(res, 1):
        good += ok
        for lev in crit:
            if 100.0 * good / i >= lev:
                crit[lev] = d
    return crit


def cmd_assign(args):
    panel = read_panel(args.panel)
    use = [l for l in panel["loci"] if l.get("active", True)]
    skipped = [l["name"] for l in use if l.get("sex_linked")]
    loci = [l["name"] for l in use if not l.get("sex_linked")]
    birds = load_genotypes(args.genotypes, loci)
    freqs = {l: allele_freqs(birds, l)[0] for l in loci}
    cache = {}
    if skipped:
        sys.stderr.write("note: sex-linked loci not supported, skipped: %s\n" % ", ".join(skipped))
    w = csv.writer(args.out)
    w.writerow(["CASE", "CHICK", "ROLE", "KNOWN_PARENT", "BEST", "LOD", "MISMATCH", "LOCI",
                "DELTA", "CRIT95", "CRIT80", "CALL"])
    det = csv.writer(args.detail) if args.detail else None
    if det:
        det.writerow(["CASE", "CHICK", "CANDIDATE", "LOD", "MISMATCH", "LOCI"])
    for row in read_csv(args.cases):
        o = birds[row["CHICK"]]["g"]
        known = birds[row["KNOWN_PARENT"]]["g"] if row["KNOWN_PARENT"] else None
        scores = []
        for c in row["CANDIDATES"].split(";"):
            s = lod(o, known, birds[c]["g"], freqs, panel["error_rate"])
            scores.append((c, s[0], s[1], s[2]))
            if det:
                det.writerow([row["CASE"], row["CHICK"], c, "%.2f" % s[0], s[1], s[2]])
        key = (len(scores), known is not None)
        if key not in cache:
            cache[key] = critical_delta(freqs, key[0], key[1], panel)
        crit = cache[key]
        best, d = best_and_delta([(s[0], s[1]) for s in scores])
        call = "none"
        if best:
            if crit[95] is not None and d >= crit[95]:
                call = "95%"
            elif crit[80] is not None and d >= crit[80]:
                call = "80%"
        bs = next((s for s in scores if s[0] == best), ("", 0, 0, 0))
        w.writerow([row["CASE"], row["CHICK"], row["ROLE"], row["KNOWN_PARENT"], best or "",
                    "%.2f" % bs[1], bs[2], bs[3], "%.2f" % d,
                    "%.2f" % crit[95] if crit[95] is not None else "",
                    "%.2f" % crit[80] if crit[80] is not None else "", call])


# ---------------------------------------------------------------- kin

def cmd_kin(args):
    sys.setrecursionlimit(20000)
    rows = read_csv(args.pedigree)
    ped = {}
    for r in rows:
        s = None if r["SIRE"] in MISSING_PARENT else r["SIRE"]
        d = None if r["DAM"] in MISSING_PARENT else r["DAM"]
        ped[r["ID"]] = (s, d)
    for s, d in list(ped.values()):
        for x in (s, d):
            if x and x not in ped:
                ped[x] = (None, None)
    gen = {}

    def depth(x):
        if x not in gen:
            s, d = ped[x]
            gen[x] = 1 + max(depth(s) if s else -1, depth(d) if d else -1)
        return gen[x]

    for x in ped:
        depth(x)
    memo = {}

    def kin(a, b):
        if a is None or b is None:
            return 0.0
        if a == b:
            return 0.5
        key = (a, b) if a < b else (b, a)
        if key not in memo:
            if gen[a] < gen[b]:
                a, b = b, a
            s, d = ped[a]
            memo[key] = 0.5 * (kin(s, b) + kin(d, b))
        return memo[key]

    living = [r["ID"] for r in rows if r["STATUS"].upper() == "LIVING"]
    w = csv.writer(args.out)
    w.writerow(["ID", "F", "MK"])
    total = 0.0
    for r in rows:
        x = r["ID"]
        mk = sum(kin(x, y) for y in living) / len(living)
        if r["STATUS"].upper() == "LIVING":
            total += mk
        w.writerow([x, "%.4f" % kin(*ped[x]), "%.4f" % mk])
    mean = total / len(living)
    founders = sum(1 for v in ped.values() if v == (None, None))
    sys.stderr.write("animals %d  living %d  founders %d  mean MK %.4f  GD %.4f\n"
                     % (len(rows), len(living), founders, mean, 1 - mean))


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(prog="sireline")
    ap.add_argument("--version", action="version", version="SireLine " + __version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("freq", help="allele counts and heterozygosity")
    f.add_argument("genotypes")
    f.add_argument("panel")
    a = sub.add_parser("assign", help="parentage assignment")
    a.add_argument("genotypes")
    a.add_argument("cases")
    a.add_argument("panel")
    a.add_argument("--detail", type=argparse.FileType("w"), help="per-candidate scores")
    k = sub.add_parser("kin", help="inbreeding and mean kinship")
    k.add_argument("pedigree")
    for s in (f, a, k):
        s.add_argument("--out", type=argparse.FileType("w"), default=sys.stdout)
    args = ap.parse_args()
    {"freq": cmd_freq, "assign": cmd_assign, "kin": cmd_kin}[args.cmd](args)


if __name__ == "__main__":
    main()
