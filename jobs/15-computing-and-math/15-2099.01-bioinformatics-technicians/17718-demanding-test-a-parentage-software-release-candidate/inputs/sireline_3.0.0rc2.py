#!/usr/bin/env python3
"""SireLine 3.0.0rc2 - parentage and pedigree kinship for managed populations.

Single-file distribution. Standard library only, Python 3.8 or later.
(c) 2019-2026 Tinicum Scientific Software, Essington PA
"""
import argparse
import csv
import json
import math
import random
import sys
from collections import Counter, namedtuple

__version__ = "3.0.0rc2"

Locus = namedtuple("Locus", "name sex_linked")
Score = namedtuple("Score", "bird lod mismatch typed")


class Table:
    """CSV reader with case-insensitive headers."""

    def __init__(self, path):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            self.rows = [{k.strip().upper(): (v or "").strip() for k, v in r.items()}
                         for r in csv.DictReader(fh)]

    def __iter__(self):
        return iter(self.rows)


class Panel:
    """Marker panel and run settings."""

    def __init__(self, path):
        with open(path, encoding="utf-8") as fh:
            raw = json.load(fh)
        self.loci = [Locus(l["name"], bool(l.get("sex_linked")))
                     for l in raw["loci"] if l.get("active", True)]
        self.sex_system = raw.get("sex_system", "XY")
        self.error_rate = raw["error_rate"]
        self.missing_rate = raw.get("missing_rate", 0.0)
        self.sampling_rate = raw.get("candidate_sampling_rate", 1.0)
        self.simulations = raw.get("simulations", 2000)
        self.seed = raw.get("seed", 1)

    def copies(self, locus, sex):
        """Gene copies carried at a locus: 1 for the hemizygous sex, else 2."""
        if not locus.sex_linked:
            return 2
        return 1 if sex == ("F" if self.sex_system == "ZW" else "M") else 2


class Genotypes:
    """Genotype table. A bird's call is a tuple of one or two alleles, or None."""

    def __init__(self, path, panel):
        self.panel = panel
        self.sex, self.calls = {}, {}
        for r in Table(path):
            b = r["ID"]
            self.sex[b] = r["SEX"]
            self.calls[b] = {l.name: self._parse(r.get(l.name.upper(), ""), panel.copies(l, r["SEX"]))
                             for l in panel.loci}
        self.freqs = {}
        for l in panel.loci:
            n = Counter(a for c in self.calls.values() if c[l.name] for a in c[l.name])
            tot = sum(n.values())
            self.freqs[l.name] = {a: n[a] / tot for a in sorted(n)}

    @staticmethod
    def _parse(text, copies):
        if text in ("", "0/0"):
            return None
        call = tuple(sorted(int(x) for x in text.split("/")))
        return call[:1] if copies == 1 else call


# -- transmission ------------------------------------------------------

def gamete(call):
    """Allele distribution of the gamete produced by a genotype."""
    out = {}
    for a in call:
        out[a] = out.get(a, 0.0) + 1.0 / len(call)
    return out


def combine(child, g1, g2):
    a, b = child
    if a == b:
        return g1.get(a, 0.0) * g2.get(a, 0.0)
    return g1.get(a, 0.0) * g2.get(b, 0.0) + g1.get(b, 0.0) * g2.get(a, 0.0)


def child_prob(child, sire, dam, pop):
    """P(child call | parents). A parent of None is drawn from the population."""
    gs = gamete(sire) if sire else pop
    gd = gamete(dam) if dam else pop
    if len(child) == 1:
        return gd.get(child[0], 0.0)
    return combine(child, gs, gd)


def locus_lr(child, known, cand, role, pop, e):
    def prob(k, c):
        return child_prob(child, c, k, pop) if role == "sire" else child_prob(child, k, c, pop)

    po = prob(None, None)
    q = 1.0 - e
    if known is None:
        return q * q * prob(None, cand) / po + 1.0 - q * q
    tk, tc = prob(known, None), prob(None, cand)
    two_plus = e * e * (3.0 - 2.0 * e)
    num = q ** 3 * prob(known, cand) + e * q * q * (tk + tc + po) + two_plus * po
    den = q ** 3 * tk + e * q * q * (tk + 2.0 * po) + two_plus * po
    return num / den


def score(bird, child, known, cand, role, freqs, e):
    lod, mismatch, typed = 0.0, 0, 0
    for name, pop in freqs.items():
        o, c = child[name], cand[name]
        if o is None or c is None:
            continue
        k = known[name] if known else None
        typed += 1
        fit = child_prob(o, c, k, pop) if role == "sire" else child_prob(o, k, c, pop)
        mismatch += fit == 0.0
        lod += math.log(locus_lr(o, k, c, role, pop, e))
    return Score(bird, lod, mismatch, typed)


def pick(scores):
    """Top candidate and delta. No candidate is returned when every LOD is <= 0."""
    order = sorted(scores, key=lambda s: s.lod, reverse=True)
    if not order or order[0].lod <= 0.0:
        return None, 0.0
    runner = order[1].lod if len(order) > 1 else 0.0
    return order[0], order[0].lod - max(runner, 0.0)


# -- confidence --------------------------------------------------------

class Simulator:
    """Critical delta by simulation of unrelated candidates."""

    def __init__(self, genotypes):
        self.panel = genotypes.panel
        self.freqs = genotypes.freqs
        self.pools = {n: (list(p), list(p.values())) for n, p in self.freqs.items()}
        self.cache = {}

    def critical(self, n_cand, role, has_known, sex):
        key = (n_cand, role, has_known, sex)
        if key not in self.cache:
            self.cache[key] = self._run(*key)
        return self.cache[key]

    def _run(self, n_cand, role, has_known, sex):
        rng = random.Random(self.panel.seed)
        P = self.panel
        other = {"sire": "M", "dam": "F"}

        def rand_call(l, sx):
            alleles, w = self.pools[l.name]
            return tuple(sorted(rng.choices(alleles, w, k=P.copies(l, sx))))

        def person(sx):
            return {l.name: rand_call(l, sx) for l in P.loci}

        def observe(g, sx):
            out = {}
            for l in P.loci:
                if rng.random() < P.missing_rate:
                    out[l.name] = None
                elif rng.random() < P.error_rate:
                    out[l.name] = rand_call(l, sx)
                else:
                    out[l.name] = g[l.name]
            return out

        res = []
        for _ in range(P.simulations):
            sire, dam = person("M"), person("F")
            child = {}
            for l in P.loci:
                d = rng.choice(dam[l.name])
                if P.copies(l, sex) == 1:
                    child[l.name] = (d,)
                else:
                    child[l.name] = tuple(sorted((rng.choice(sire[l.name]), d)))
            parent, mate = (sire, dam) if role == "sire" else (dam, sire)
            o = observe(child, sex)
            k = observe(mate, "F" if role == "sire" else "M") if has_known else None
            pool = [("true", observe(parent, other[role]))] if rng.random() < P.sampling_rate else []
            while len(pool) < n_cand:
                pool.append(("other", observe(person(other[role]), other[role])))
            top, delta = pick([score(n, o, k, c, role, self.freqs, P.error_rate) for n, c in pool])
            if top:
                res.append((delta, top.bird == "true"))
        res.sort(key=lambda r: -r[0])
        crit, good = {95: None, 80: None}, 0
        for i, (delta, ok) in enumerate(res, 1):
            good += ok
            for level in crit:
                if 100.0 * good / i >= level:
                    crit[level] = delta
        return crit


# -- commands ----------------------------------------------------------

def cmd_freq(args):
    panel = Panel(args.panel)
    g = Genotypes(args.genotypes, panel)
    w = csv.writer(args.out)
    w.writerow(["LOCUS", "N", "K", "HO", "HE"])
    for l in panel.loci:
        calls = [c[l.name] for c in g.calls.values() if c[l.name]]
        dip = [c for c in calls if len(c) == 2]
        copies = sum(len(c) for c in calls)
        p = g.freqs[l.name]
        he = (1.0 - sum(x * x for x in p.values())) * copies / (copies - 1.0)
        ho = sum(c[0] != c[1] for c in dip) / len(dip) if dip else 0.0
        w.writerow([l.name, len(calls), len(p), "%.4f" % ho, "%.4f" % he])


def cmd_assign(args):
    panel = Panel(args.panel)
    g = Genotypes(args.genotypes, panel)
    sim = Simulator(g)
    w = csv.writer(args.out)
    w.writerow(["CASE", "CHICK", "ROLE", "KNOWN_PARENT", "BEST", "LOD", "MISMATCH", "LOCI",
                "DELTA", "CRIT95", "CRIT80", "CALL"])
    det = csv.writer(args.detail) if args.detail else None
    if det:
        det.writerow(["CASE", "CHICK", "CANDIDATE", "LOD", "MISMATCH", "LOCI"])
    for r in Table(args.cases):
        role = r["ROLE"].lower()
        chick, known = r["CHICK"], r["KNOWN_PARENT"]
        scores = [score(c, g.calls[chick], g.calls[known] if known else None, g.calls[c],
                        role, g.freqs, panel.error_rate)
                  for c in r["CANDIDATES"].split(";")]
        if det:
            for s in scores:
                det.writerow([r["CASE"], chick, s.bird, "%.4f" % s.lod, s.mismatch, s.typed])
        crit = sim.critical(len(scores), role, bool(known), g.sex[chick])
        top, delta = pick(scores)
        call = "none"
        if top:
            for level in (80, 95):
                if crit[level] is not None and delta >= crit[level]:
                    call = "%d%%" % level
        fmt = lambda x: "" if x is None else "%.4f" % x
        w.writerow([r["CASE"], chick, r["ROLE"], known, top.bird if top else "",
                    fmt(top.lod if top else 0.0), top.mismatch if top else 0, top.typed if top else 0,
                    fmt(delta), fmt(crit[95]), fmt(crit[80]), call])


NO_PARENT = {"", "0", "NA", "WILD"}


class Pedigree:
    """Pedigree held in hatch order for the tabular method."""

    def __init__(self, path):
        rows = sorted(Table(path), key=lambda r: r["HATCH_DATE"] or "9999-12-31")
        listed = {r["ID"] for r in rows}
        extra = []
        for r in rows:
            for p in (r["SIRE"], r["DAM"]):
                if p not in NO_PARENT and p not in listed:
                    listed.add(p)
                    extra.append({"ID": p, "SIRE": "", "DAM": "", "HATCH_DATE": "", "STATUS": ""})
        self.rows = extra + rows
        self.n_extra = len(extra)
        self.index = {r["ID"]: i for i, r in enumerate(self.rows)}
        self.parents = [tuple(None if r[c] in NO_PARENT else self.index[r[c]] for c in ("SIRE", "DAM"))
                        for r in self.rows]

    def kinship(self):
        n = len(self.rows)
        K = [[0.0] * n for _ in range(n)]
        for i, (s, d) in enumerate(self.parents):
            row = K[i]
            for p in (s, d):
                if p is not None:
                    src = K[p]
                    for j in range(i):
                        row[j] += 0.5 * src[j]
            for j in range(i):
                K[j][i] = row[j]
            f = K[s][d] if s is not None and d is not None else 0.0
            row[i] = 0.5 * (1.0 + f)
        return K


def cmd_kin(args):
    ped = Pedigree(args.pedigree)
    K = ped.kinship()
    living = [i for i, r in enumerate(ped.rows) if r["STATUS"].upper() == "LIVING"]
    w = csv.writer(args.out)
    w.writerow(["ID", "F", "MK"])
    total = 0.0
    for i, r in enumerate(ped.rows):
        if i < ped.n_extra:
            continue
        mk = sum(K[i][j] for j in living) / len(living)
        if r["STATUS"].upper() == "LIVING":
            total += mk
        w.writerow([r["ID"], "%.6f" % (2.0 * K[i][i] - 1.0), "%.6f" % mk])
    mean = total / len(living)
    founders = sum(p == (None, None) for p in ped.parents)
    sys.stderr.write("animals %d  living %d  founders %d  mean MK %.6f  GD %.6f\n"
                     % (len(ped.rows) - ped.n_extra, len(living), founders, mean, 1.0 - mean))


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
