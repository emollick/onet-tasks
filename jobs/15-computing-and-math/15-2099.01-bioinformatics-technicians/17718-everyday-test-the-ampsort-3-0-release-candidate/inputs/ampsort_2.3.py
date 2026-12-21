#!/usr/bin/env python3
"""
ampsort 2.3 - split merged MiFish reads by tag pair, trim tags + primers
Angels Gate Environmental Genomics     (in production since 2024-08)

usage: python3 ampsort_2.3.py reads.fastq samplesheet.csv outdir [--min-meanq Q]

2.3  2024-08-19  DG  --min-meanq option (was fixed at 25)
2.2  2024-03-04  DG  length window 140-200
2.1  2023-10-30  CD  one mismatch allowed in tags
2.0  2023-06-12  DG  first Python version, replaces the awk script
"""
import csv
import os
import sys

FWD = "GTCGGTAAAACTCGTGCCAGC"          # MiFish-U-F
REV = "CATAGTGGGGTATCTAATCCCAGTTTG"    # MiFish-U-R
TAG_MM = 1
PRIMER_MM = 2
MIN_LEN = 140
MAX_LEN = 200


def rc(s):
    return s.translate(str.maketrans("ACGT", "TGCA"))[::-1]


def mm(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)


def nearest(bases, tags):
    hits = [t for t in tags if mm(bases, t) <= TAG_MM]
    return hits[0] if len(hits) == 1 else None


def main():
    args = sys.argv[1:]
    minq = 25.0
    if "--min-meanq" in args:
        i = args.index("--min-meanq")
        minq = float(args[i + 1])
        del args[i:i + 2]
    if len(args) != 3:
        sys.exit(__doc__)
    reads, sheet, outdir = args

    pairs, order = {}, []
    with open(sheet, newline="") as fh:
        for row in csv.DictReader(fh):
            pairs[(row["tag_f"].strip(), row["tag_r"].strip())] = row["sample_id"].strip()
            order.append(row["sample_id"].strip())
    tags_f = sorted({p[0] for p in pairs})
    tags_r = sorted({p[1] for p in pairs})
    nf, nr = len(tags_f[0]), len(tags_r[0])
    rev_rc = rc(REV)

    os.makedirs(outdir, exist_ok=True)
    out = {s: open(os.path.join(outdir, s + ".fastq"), "w", newline="\n") for s in order}
    assigned = dict.fromkeys(order, 0)
    passed = dict.fromkeys(order, 0)
    total = 0

    with open(reads) as fh:
        while True:
            head = fh.readline().rstrip("\n")
            if not head:
                break
            seq = fh.readline().rstrip("\n").upper()
            fh.readline()
            qual = fh.readline().rstrip("\n")
            total += 1
            a = nf + len(FWD)
            b = len(seq) - nr - len(rev_rc)
            if b < a:
                continue
            key = (nearest(seq[:nf], tags_f), nearest(rc(seq[-nr:]), tags_r))
            if key not in pairs:
                continue
            if mm(seq[nf:a], FWD) > PRIMER_MM or mm(seq[b:-nr], rev_rc) > PRIMER_MM:
                continue
            s = pairs[key]
            assigned[s] += 1
            ins, q = seq[a:b], qual[a:b]
            if len(ins) < MIN_LEN or len(ins) > MAX_LEN:
                continue
            if sum(ord(c) - 33 for c in q) / len(q) < minq:
                continue
            passed[s] += 1
            out[s].write("%s\n%s\n+\n%s\n" % (head, ins, q))

    for fh in out.values():
        fh.close()
    with open(os.path.join(outdir, "summary.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["sample_id", "assigned", "passed"])
        for s in order:
            w.writerow([s, assigned[s], passed[s]])
    print("%d reads, %d assigned, %d passed" % (total, sum(assigned.values()), sum(passed.values())))


if __name__ == "__main__":
    main()
