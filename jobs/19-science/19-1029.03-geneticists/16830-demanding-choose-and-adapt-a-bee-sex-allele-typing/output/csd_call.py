#!/usr/bin/env python3
"""
csd_call.py - turn one nanopore library into csd allele calls.  Needs Python 3.8+ only.

  python csd_call.py --reads  <run folder>/fastq_pass
                     --samples L1_samples.csv
                     --panel  LAbasin_csd_fem_panel_v3.fasta
                     --out    L1

--reads    folder holding barcode01, barcode02 ... (FASTQ or FASTQ.GZ inside)
--samples  csv with the header  barcode,sample,type   type = pool | single | blank
             pool   = many drones of one hive in one tube
             single = one virgin or one worker
             blank  = any control that should be empty
--new      optional: the new-allele file(s) this program wrote for earlier libraries
             (L1_new.fasta L2_new.fasta ...); those alleles are then known by name

Writes <out>_calls.csv and <out>_new.fasta.

What it does to each barcode
  1 keeps reads that start and end with the csd primers, turns them the same way
    round and cuts the primers off
  2 throws away reads nearer to fem than to csd
  3 sorts the rest into groups of like reads and builds a consensus for each
  4 applies the share rule: single >= 20 % of csd reads; pool >= 10 % is called,
    3-10 % is flagged
  5 translates the hypervariable region (HVR) and gives the specificity group:
    same protein, or same length with 4 or fewer changes = same group
"""
import argparse, csv, gzip, glob, os, random, re, sys
from collections import Counter, defaultdict

PRIMERS = {"BT": ("AAAMGCRTTAGAATCCATTGATTC", "TGGTGGACCAATATATCTAAATCTT"),
           "K":  ("GCAAACTTGATGCATCGTAATGTC", "GGTCTGAATCGATAAGCATTAGGTG")}
MAXREADS, MINREADS, MINALLELE = 500, 200, 50
SINGLE_MIN, POOL_CALL, POOL_FLAG = 0.20, 0.10, 0.03
BLANK_MAX = 0.02          # a blank may hold up to 2 % of the median sample's reads
CLOSE = 4                 # this many HVR changes or fewer, same length = same group

IUPAC = {'A':'A','C':'C','G':'G','T':'T','R':'AG','Y':'CT','M':'AC','K':'GT','S':'CG','W':'AT'}
COMP = str.maketrans('ACGTRYMKSWN', 'TGCAYRKMSWN')
def rc(s): return s.translate(COMP)[::-1]
_b = 'TCAG'; _a = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
CODON = {x+y+z: _a[16*i+4*j+k] for i,x in enumerate(_b) for j,y in enumerate(_b) for k,z in enumerate(_b)}
def translate(s): return ''.join(CODON.get(s[i:i+3], 'X') for i in range(0, len(s)-2, 3))

def peq(p):
    d = {'A':0,'C':0,'G':0,'T':0,'N':0}
    for i, c in enumerate(p):
        for b in IUPAC.get(c, ''): d[b] |= 1 << i
    return d
def myers(eq, m, text, semi):
    """edit distance; semi=True finds the pattern anywhere -> (distance, end position)"""
    mask = (1 << m) - 1; top = 1 << (m-1)
    pv, mv, sc = mask, 0, m; best, end = m, 0
    for j, c in enumerate(text):
        e = eq.get(c, 0); xv = e | mv
        xh = ((((e & pv) + pv) ^ pv) | e) & mask
        ph = mv | (~(xh | pv) & mask); mh = pv & xh
        if ph & top: sc += 1
        elif mh & top: sc -= 1
        ph = (ph << 1) & mask; mh = (mh << 1) & mask
        if not semi: ph |= 1
        pv = mh | (~(xv | ph) & mask); mv = ph & xv
        if semi and sc < best: best, end = sc, j + 1
    return (best, end) if semi else sc
class Pat:
    def __init__(s, p): s.p, s.m, s.eq = p, len(p), peq(p)
    def find(s, t): return myers(s.eq, s.m, t, True)
    def dist(s, t): return myers(s.eq, s.m, t, False)

def align(ref, q, band=45):
    """global banded alignment; returns query bases placed on each ref base and insertions after it"""
    n, m = len(ref), len(q); band = max(band, abs(n-m)+25); INF = 10**9
    back, prev = [], None
    for i in range(n+1):
        lo, hi = max(0, i-band), min(m, i+band); cur = {}; bk = {}
        for j in range(lo, hi+1):
            if i == 0: cur[j] = j; bk[j] = 2; continue
            b, w = INF, 0
            if j and j-1 in prev:
                b = prev[j-1] + (ref[i-1] != q[j-1])
            if j in prev and prev[j]+1 < b: b, w = prev[j]+1, 1
            if j and j-1 in cur and cur[j-1]+1 < b: b, w = cur[j-1]+1, 2
            cur[j] = b; bk[j] = w
        back.append(bk); prev = cur
    col, ins = ['-']*n, ['']*(n+1); i, j = n, m
    while i or j:
        w = back[i][j] if i else 2
        if w == 0: i -= 1; j -= 1; col[i] = q[j]
        elif w == 1: i -= 1
        else: j -= 1; ins[i] = q[j] + ins[i]
    return col, ins

def consensus(seed, reads):
    for _ in range(2):
        cols, inss = [Counter() for _ in seed], [Counter() for _ in range(len(seed)+1)]
        for r in reads[:120]:
            c, ins = align(seed, r)
            for k, b in enumerate(c): cols[k][b] += 1
            for k, b in enumerate(ins): inss[k][b] += 1
        out = [inss[0].most_common(1)[0][0]]; split = 0; n = len(reads[:120])
        for k, c in enumerate(cols):
            out.append(c.most_common(1)[0][0].replace('-', '')); out.append(inss[k+1].most_common(1)[0][0])
            subs = [v for b, v in c.most_common() if b != '-']
            if len(subs) > 1 and subs[1] > 0.25*n: split += 1
        new = ''.join(out)
        if new == seed: break
        seed = new
    return seed, split

def load_panel(path):
    P, name = {}, None
    for l in open(path):
        l = l.strip()
        if l.startswith('>'):
            name = l[1:].split()[0]; h = re.search(r'HVR(?:-like)?=(\d+)-(\d+)', l)
            P[name] = [int(h.group(1)), int(h.group(2)), '']
        elif name: P[name][2] += l.upper()
    return P
def insert_of(full, F, R):
    d1, e = F.find(full); d2, e2 = Pat(rc(R.p)).find(full)
    return e, e2 - R.m
def close_prot(a, b):
    return a == b or (len(a) == len(b) and sum(x != y for x, y in zip(a, b)) <= CLOSE)

def reads_in(folder):
    for f in sorted(glob.glob(os.path.join(folder, '*.fastq*')) + glob.glob(os.path.join(folder, '*.fq*'))):
        with (gzip.open(f, 'rt') if f.endswith('.gz') else open(f)) as h:
            for k, l in enumerate(h):
                if k % 4 == 1: yield l.strip().upper()

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ('reads', 'samples', 'panel', 'out'): ap.add_argument('--'+a, required=True)
    ap.add_argument('--new', nargs='*', default=[]); ap.add_argument('--primers', choices=PRIMERS, default='BT',
        help='BT = normal pair, K = rescue pair KF/KR')
    o = ap.parse_args(); random.seed(1)
    F, R = (Pat(p) for p in PRIMERS[o.primers]); Frc, Rrc = Pat(rc(F.p)), Pat(rc(R.p))
    refs = {}                                   # name -> (insert, hvr start, hvr end)
    for n, (a, b, s) in load_panel(o.panel).items():
        i, j = insert_of(s, F, R); refs[n] = (s[i:j], a-1-i, b-i)
    for path in o.new:
        for n, (a, b, s) in load_panel(path).items(): refs[n] = (s, a-1, b)
    group, prot = {}, {}
    def add_group(n):
        s, a, b = refs[n]; prot[n] = translate(s[a:b])
        for k in group:
            if close_prot(prot[k], prot[n]): group[n] = group[k]; return
        group[n] = ('S' + n[5:]) if n.startswith('LAcsd') else ('S-' + n)
    for n in sorted(refs):
        if 'fem' not in n.lower(): add_group(n)
    pats = {n: Pat(r[0]) for n, r in refs.items()}
    newfa, newnum = [], sum(n.startswith('NEW') for n in refs)
    rows, csdcount = [], {}
    samples = [r for r in csv.DictReader(open(o.samples, encoding='utf-8-sig')) if (r.get('barcode') or '').strip()]
    for rec in samples:
        bc = rec['barcode'].strip().lower(); typ = rec['type'].strip().lower(); name = rec['sample'].strip()
        bc = 'barcode%02d' % int(re.sub(r'\D', '', bc))
        if typ not in ('pool', 'single', 'blank'): sys.exit('type must be pool, single or blank: ' + name)
        total, ins = 0, []
        for s in reads_in(os.path.join(o.reads, bc)):
            total += 1
            for q, fw, rv in ((s, F, Rrc), (rc(s), F, Rrc)):
                d, e = fw.find(q[:160]); tail = q[-160:]; d2, e2 = rv.find(tail)
                if d <= 5 and d2 <= 5:
                    a, b = e, len(q) - len(tail) + e2 - R.m
                    if 170 < b-a < 600: ins.append(q[a:b])
                    break
        kept = len(ins); random.shuffle(ins); ins = ins[:MAXREADS]
        known, loose, fem = defaultdict(list), [], 0
        for s in ins:
            d, n = min((p.dist(s), n) for n, p in pats.items())
            if 'fem' in n.lower(): fem += 1
            elif d <= 0.03*len(s): known[n].append(s)
            else: loose.append((n, s))
        clusters = [(refs[n][0], v) for n, v in known.items() if len(v) >= 3]
        loose += [(n, s) for n, v in known.items() if len(v) < 3 for s in v]
        left = [s for _, s in loose]
        while len(left) >= 6:                   # groups that match nothing in the panel
            probe = left[:40]; best, mem = None, []
            for c in probe[:20]:
                p = Pat(c); g = [s for s in left if p.dist(s) <= 0.06*len(c)]
                if len(g) > len(mem): best, mem = c, g
            if len(mem) < max(6, 0.02*len(ins)): break
            clusters.append((best, mem)); ms = set(map(id, mem)); left = [s for s in left if id(s) not in ms]
        ncsd = len(ins) - fem
        est = round(kept * ncsd / len(ins)) if ins else 0
        csdcount[name] = est
        merged = {}
        for seed, v in clusters:
            c, split = consensus(seed, v)
            hit = None
            for k in merged:
                if Pat(k).dist(c) <= 2: hit = k; break
            if hit: merged[hit][0].extend(v); merged[hit][1] = max(split, merged[hit][1])
            else: merged[c] = [list(v), split]
        # stray reads beyond the 3 % door go to the nearest consensus
        for s in left:
            if merged:
                d, k = min((Pat(k).dist(s), k) for k in merged)
                if d <= 0.08*len(s): merged[k][0].append(s)
        found, notes = [], []
        for c, (v, split) in sorted(merged.items(), key=lambda x: -len(x[1][0])):
            share = len(v)/ncsd if ncsd else 0
            if share < (POOL_FLAG if typ == 'pool' else 0.05): continue
            d, n = min((p.dist(c), n) for n, p in pats.items() if 'fem' not in n.lower())
            ref, a, b = refs[n]; col, insr = align(ref, c)
            hv = ''.join((insr[k] if k > a else '') + (col[k] if col[k] != '-' else '') for k in range(a, b))
            p = translate(hv); bad = len(hv) % 3 or '*' in p
            if d == 0: lab, grp = n, group[n]
            else:
                ok = share >= (POOL_CALL if typ == 'pool' else SINGLE_MIN)
                lab = 'new?'; grp = next((group[k] for k in sorted(group) if close_prot(prot[k], p)), '?')
                if ok and not bad and len(v) >= MINALLELE and typ != 'blank':
                    newnum += 1; lab = 'NEW%02d' % newnum
                    start = len(''.join(insr[k] + (col[k] if col[k] != '-' else '') for k in range(a))) + 1 + len(insr[a])
                    if c[start-1:start-1+len(hv)] != hv: start = c.find(hv) + 1
                    refs[lab] = (c, start-1, start-1+len(hv)); pats[lab] = Pat(c); add_group(lab); grp = group[lab]
                    newfa.append('>%s found_in=%s|HVR=%d-%d|nearest=%s,%d changes|group=%s\n%s\n' %
                                 (lab, name, start, start+len(hv)-1, n, d, grp, c))
                    notes.append('%s is new: confirm it in a second PCR' % lab)
            if bad: notes.append('%s HVR not in frame: repeat' % lab)
            if split >= 2: notes.append('%s may be two close alleles' % lab)
            found.append([lab, share, grp, p, len(v)])
        line = [bc, name, typ, total, est, '%.1f' % (100*fem/len(ins)) if ins else '']
        rows.append([line, found, notes, ncsd])
    med = sorted(csdcount[r['sample'].strip()] for r in samples if r['type'].strip().lower() != 'blank') or [0]
    med = med[len(med)//2]
    out = csv.writer(open(o.out + '_calls.csv', 'w', newline=''))
    out.writerow(['barcode','sample','type','reads','csd_reads','fem_%','RESULT','allele_1','share_1_%','group_1',
                  'allele_2','share_2_%','group_2','other_alleles','notes','HVR_protein_1','HVR_protein_2'])
    for line, found, notes, ncsd in rows:
        typ = line[2]; cut = POOL_CALL if typ == 'pool' else SINGLE_MIN
        hit = [f for f in found if f[1] >= cut]; rest = [f for f in found if f[1] < cut]
        if typ == 'blank':
            res = 'BLANK OK' if line[4] <= max(20, BLANK_MAX*med) else 'BLANK DIRTY'
        elif ncsd < MINREADS: res = 'REPEAT'; notes.append('too few csd reads')
        elif len(hit) == 2:
            low = min(f[4] for f in hit) < MINALLELE or any('repeat' in n for n in notes)
            res = 'REPEAT' if low else 'CALLED'
            if hit[0][2] == hit[1][2]: res = 'REPEAT'; notes.append('both alleles fall in one specificity group: not expected in a queen')
            if any('two close' in n for n in notes): res = 'CHECK'
        elif len(hit) == 1: res = 'REPEAT'; notes.append('one allele only: the second was missed, NOT homozygous')
        elif len(hit) > 2: res = 'CHECK'; notes.append('more than two alleles: foreign brood or a mixed tube')
        else: res = 'REPEAT'
        if typ == 'pool' and rest:
            if res == 'CALLED': res = 'CHECK'
            notes.append('extra sequence at 3-10 %: type 8 single drones')
        pad = lambda k: ([hit[k][0], '%.0f' % (100*hit[k][1]), hit[k][2]] if len(hit) > k else ['', '', ''])
        oth = '; '.join('%s %.0f%%' % (f[0], 100*f[1]) for f in hit[2:] + rest)
        out.writerow(line + [res] + pad(0) + pad(1) + [oth, '; '.join(notes)] + [hit[k][3] if len(hit) > k else '' for k in (0, 1)])
        print('%-10s %-14s %-12s %s' % (line[0], line[1], res, ' / '.join('%s %.0f%%' % (f[0], 100*f[1]) for f in hit)))
    open(o.out + '_new.fasta', 'w').write(''.join(newfa))

if __name__ == '__main__': main()
