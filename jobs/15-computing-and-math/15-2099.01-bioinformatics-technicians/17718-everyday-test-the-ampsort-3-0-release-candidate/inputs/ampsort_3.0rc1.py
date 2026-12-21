#!/usr/bin/env python3
"""
ampsort - sort tagged amplicon reads into samples and trim tags and primers

Angels Gate Environmental Genomics
3.0rc1   D. Gordon   2026-02-06

Input is one FASTQ of merged reads (plain or .gz) built like this:

    [tag_f][fwd primer][ insert ][revcomp(rev primer)][revcomp(tag_r)]

and a sample sheet (.csv) with at least sample_id, tag_f, tag_r.
Standard library only, Python 3.8 or later. See RELEASE_NOTES_3.0rc1.md.
"""
import argparse
import csv
import gzip
import os
import sys
from collections import Counter, defaultdict

VERSION = "3.0rc1"

# MiFish-U 12S
MIFISH_F = "GTCGGTAAAACTCGTGCCAGC"
MIFISH_R = "CATAGTGGGGTATCTAATCCCAGTTTG"

IUPAC = {
    "A": "A", "C": "C", "G": "G", "T": "T",
    "R": "AG", "Y": "CT", "S": "CG", "W": "AT", "K": "GT", "M": "AC",
    "B": "CGT", "D": "AGT", "H": "ACT", "V": "ACG", "N": "ACGT",
}

COMPLEMENT = str.maketrans("ACGTRYKMSWDHN", "TGCAYRMKSWHDN")

REASONS = ["no_tag", "tag_jump", "no_primer", "too_short", "too_long", "high_ee"]
SAMPLE_COLS = ["assigned", "too_short", "too_long", "high_ee", "passed"]
FLUSH_EVERY = 500


class SheetError(Exception):
    pass


class FastqError(Exception):
    pass


def log(msg):
    print(msg, file=sys.stderr)


# ---------------------------------------------------------------- sequence

def revcomp(seq):
    return seq.translate(COMPLEMENT)[::-1]


def primer_mismatches(primer, bases):
    """Mismatches between a primer (IUPAC) and read bases of the same length."""
    if len(primer) != len(bases):
        return len(primer)
    return sum(1 for p, b in zip(primer, bases) if b not in IUPAC[p])


def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)


def expected_errors(qual):
    return sum(10 ** (-(ord(c) - 33) / 10.0) for c in qual)


# ---------------------------------------------------------------- input

def open_text(path):
    if path.endswith(".gz"):
        return gzip.open(path, "rt", encoding="ascii")
    return open(path, "r", encoding="ascii")


def read_fastq(path):
    """Yield (header, seq, qual). Four-line records only."""
    with open_text(path) as fh:
        n = 0
        while True:
            head = fh.readline()
            if not head:
                return
            n += 1
            seq = fh.readline().rstrip("\r\n")
            plus = fh.readline()
            qual = fh.readline().rstrip("\r\n")
            if not head.startswith("@") or not plus.startswith("+"):
                raise FastqError("record %d is not a complete FASTQ record" % n)
            if len(seq) != len(qual):
                raise FastqError("record %d: sequence is %d long, quality is %d"
                                 % (n, len(seq), len(qual)))
            yield head.rstrip("\r\n")[1:], seq.upper(), qual


def read_sheet(path):
    """Return a list of (sample_id, tag_f, tag_r)."""
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in ("sample_id", "tag_f", "tag_r")
                   if c not in (reader.fieldnames or [])]
        if missing:
            raise SheetError("sample sheet has no column: " + ", ".join(missing))
        for row in reader:
            sid = (row["sample_id"] or "").strip()
            if not sid:
                continue
            tf = (row["tag_f"] or "").strip().upper()
            tr = (row["tag_r"] or "").strip().upper()
            for tag in (tf, tr):
                if not tag or set(tag) - set("ACGT"):
                    raise SheetError("sample %s: bad tag '%s'" % (sid, tag))
            rows.append((sid, tf, tr))
    if not rows:
        raise SheetError("sample sheet has no samples")
    names = Counter(r[0] for r in rows)
    twice = [s for s, k in names.items() if k > 1]
    if twice:
        raise SheetError("sample_id used more than once: " + ", ".join(twice))
    if len({len(r[1]) for r in rows}) > 1 or len({len(r[2]) for r in rows}) > 1:
        raise SheetError("all tag_f must be one length, and all tag_r one length")
    return rows


def shared_pairs(rows):
    """Pairs of samples that were given the same tag_f + tag_r."""
    seen = {}
    clashes = []
    for sid, tf, tr in rows:
        if (tf, tr) in seen:
            clashes.append((seen[(tf, tr)], sid))
        else:
            seen[(tf, tr)] = sid
    return clashes


def close_tags(tags, limit):
    tags = sorted(tags)
    return [(a, b) for i, a in enumerate(tags) for b in tags[i + 1:]
            if hamming(a, b) <= limit]


# ---------------------------------------------------------------- sorting

class Sorter:
    def __init__(self, rows, opts):
        self.opts = opts
        self.by_pair = {(tf, tr): sid for sid, tf, tr in rows}
        self.tags_f = sorted({r[1] for r in rows})
        self.tags_r = sorted({r[2] for r in rows})
        self.len_f = len(self.tags_f[0])
        self.len_r = len(self.tags_r[0])
        self.primer_f = opts.fwd_primer
        self.primer_r_rc = revcomp(opts.rev_primer)

    def best_tag(self, bases, tags):
        """Closest tag within --tag-mm, or None if there is none or a tie."""
        hits = sorted((hamming(bases, t), t) for t in tags)
        if hits[0][0] > self.opts.tag_mm:
            return None
        if len(hits) > 1 and hits[1][0] == hits[0][0]:
            return None
        return hits[0][1]

    def place(self, seq):
        """Find tags and primers. Return (status, sample, start, end)."""
        lf, lr = self.len_f, self.len_r
        start = lf + len(self.primer_f)
        end = len(seq) - lr - len(self.primer_r_rc)
        if end < start:
            return "no_tag", None, 0, 0
        tag_f = self.best_tag(seq[:lf], self.tags_f)
        tag_r = self.best_tag(revcomp(seq[-lr:]), self.tags_r)
        if tag_f is None or tag_r is None:
            return "no_tag", None, 0, 0
        sample = self.by_pair.get((tag_f, tag_r))
        if sample is None:
            return "tag_jump", None, 0, 0
        if (primer_mismatches(self.primer_f, seq[lf:start]) > self.opts.primer_mm
                or primer_mismatches(self.primer_r_rc, seq[end:-lr]) > self.opts.primer_mm):
            return "no_primer", None, 0, 0
        return "ok", sample, start, end

    def sort_read(self, head, seq, qual):
        """Return (status, sample, record). Record is None unless it passed."""
        status, sample, start, end = self.place(seq)
        if status != "ok" and self.opts.orient == "both":
            flipped = revcomp(seq)
            again = self.place(flipped)
            if again[0] == "ok":
                status, sample, start, end = again
                seq = flipped
                head = head + " orient=rc"
            elif status == "no_tag":
                status = again[0]
        if status != "ok":
            return status, None, None

        insert = seq[start:end]
        iqual = qual[start:end]
        size = len(insert)
        if size < self.opts.min_len:
            return "too_short", sample, None
        if size >= self.opts.max_len:
            return "too_long", sample, None
        if self.opts.max_ee is not None and expected_errors(iqual) > self.opts.max_ee:
            return "high_ee", sample, None
        return "passed", sample, "@%s\n%s\n+\n%s\n" % (head, insert, iqual)


# ---------------------------------------------------------------- output

class SampleWriter:
    """Buffers reads so a 384-sample run does not hold 384 files open."""

    def __init__(self, outdir, use_gzip):
        self.outdir = outdir
        self.use_gzip = use_gzip
        self.buffers = defaultdict(list)
        self.held = 0

    def add(self, sample, record):
        self.buffers[sample].append(record)
        self.held += 1
        if self.held >= FLUSH_EVERY:
            self.flush()

    def flush(self):
        for sample, records in self.buffers.items():
            if self.use_gzip:
                path = os.path.join(self.outdir, sample + ".fastq.gz")
                fh = gzip.open(path, "at", encoding="ascii")
            else:
                path = os.path.join(self.outdir, sample + ".fastq")
                fh = open(path, "a", encoding="ascii", newline="\n")
            with fh:
                fh.writelines(records)
        self.buffers.clear()
        self.held = 0


def write_summary(outdir, per_sample):
    with open(os.path.join(outdir, "summary.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["sample_id"] + SAMPLE_COLS)
        for sid in sorted(per_sample):
            w.writerow([sid] + [per_sample[sid][c] for c in SAMPLE_COLS])


def write_totals(outdir, totals):
    with open(os.path.join(outdir, "run_totals.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["category", "reads"])
        for key in ["total"] + REASONS + ["passed"]:
            w.writerow([key, totals[key]])


# ---------------------------------------------------------------- main

def primer_arg(text):
    text = text.strip().upper()
    if not text or set(text) - set(IUPAC):
        raise argparse.ArgumentTypeError("'%s' is not an IUPAC sequence" % text)
    return text


def max_ee_arg(text):
    if text.lower() == "off":
        return None
    return float(text)


def get_args(argv):
    p = argparse.ArgumentParser(
        prog="ampsort",
        description="Sort tagged amplicon reads into samples and trim tags and primers.")
    p.add_argument("reads", help="merged reads, .fastq or .fastq.gz")
    p.add_argument("sheet", help="sample sheet, .csv")
    p.add_argument("--out", default="ampsort_out", help="output folder [%(default)s]")
    p.add_argument("--fwd-primer", type=primer_arg, default=MIFISH_F, metavar="SEQ",
                   help="forward primer 5'-3', IUPAC codes allowed [MiFish-U-F]")
    p.add_argument("--rev-primer", type=primer_arg, default=MIFISH_R, metavar="SEQ",
                   help="reverse primer 5'-3', IUPAC codes allowed [MiFish-U-R]")
    p.add_argument("--orient", choices=["fwd", "both"], default="both",
                   help="read orientations to look for [%(default)s]")
    p.add_argument("--tag-mm", type=int, default=1, metavar="N",
                   help="mismatches allowed in each tag [%(default)s]")
    p.add_argument("--primer-mm", type=int, default=2, metavar="N",
                   help="mismatches allowed in each primer [%(default)s]")
    p.add_argument("--min-len", type=int, default=140, metavar="N",
                   help="shortest insert to keep [%(default)s]")
    p.add_argument("--max-len", type=int, default=200, metavar="N",
                   help="longest insert to keep [%(default)s]")
    p.add_argument("--max-ee", type=max_ee_arg, default=1.0, metavar="X",
                   help="most expected errors allowed in the insert, or 'off' [%(default)s]")
    p.add_argument("--gzip", action="store_true", help="write .fastq.gz")
    p.add_argument("--dry-run", action="store_true",
                   help="print the totals, write nothing")
    p.add_argument("--version", action="version", version="ampsort " + VERSION)
    return p.parse_args(argv)


def main(argv=None):
    opts = get_args(argv)

    try:
        rows = read_sheet(opts.sheet)
    except (SheetError, OSError) as err:
        log("ERROR: %s" % err)
        return 2

    clashes = shared_pairs(rows)
    if clashes:
        for a, b in clashes:
            log("ERROR: samples %s and %s have the same tag pair" % (a, b))
        return

    for side in (1, 2):
        for a, b in close_tags({r[side] for r in rows}, 2 * opts.tag_mm):
            log("WARNING: tags %s and %s are too close for --tag-mm %d"
                % (a, b, opts.tag_mm))

    sorter = Sorter(rows, opts)
    totals = Counter()
    per_sample = defaultdict(Counter)
    rejects = []
    writer = None
    if not opts.dry_run:
        os.makedirs(opts.out, exist_ok=True)
        writer = SampleWriter(opts.out, opts.gzip)

    try:
        for head, seq, qual in read_fastq(opts.reads):
            status, sample, record = sorter.sort_read(head, seq, qual)
            totals["total"] += 1
            totals[status] += 1
            if sample is not None:
                per_sample[sample]["assigned"] += 1
                per_sample[sample][status] += 1
            if status != "passed":
                rejects.append((head.split()[0], status, sample or "-"))
            elif writer:
                writer.add(sample, record)
    except (FastqError, OSError, EOFError) as err:
        log("ERROR: %s: %s" % (opts.reads, err))
        return 3

    if writer:
        writer.flush()
        write_summary(opts.out, per_sample)
        write_totals(opts.out, totals)
        with open(os.path.join(opts.out, "rejects.tsv"), "w", newline="") as fh:
            fh.write("read_id\treason\tsample_id\n")
            for r in rejects:
                fh.write("\t".join(r) + "\n")

    print("ampsort %s  %s" % (VERSION, os.path.basename(opts.reads)))
    for key in ["total"] + REASONS + ["passed"]:
        print("  %-10s %7d" % (key, totals[key]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
