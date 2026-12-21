# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build\_finder.py

[Open the file](output/build_finder.py) · Python code, 84 KB

```
#!/usr/bin/env python3
"""
build_finder.py  -  makes mutant_finder.html from the JMP data files.

    python3 build_finder.py --data FOLDER --out mutant_finder.html

FOLDER must hold one of each of these (the script finds them by name):

    *_targets.fa.gz            sequence of each gene, forward strand
    *_targets.gff3.gz          gene models
    jmp_calls_r*_*.tsv.gz      the calls, one row per line and position
    gene_groups.csv            symbol, aliases, A copy and B copy
    JMP_seed_stock_*.xlsx      seed stock workbook

For a new release put the new files in a folder of their own and run the same
command. If a folder holds two files of one kind the script stops and asks which
one to use (--calls, --gff, --fasta, --groups, --stock). Release names and dates
on the page are read from the file names and headers.

Needs Python 3.8 or later and openpyxl. Everything else is in the standard
library. The page itself is at the bottom of this file, between the PAGE marks.

The script checks the files against each other and stops on anything that would
put a wrong line on the page. It prints a short report; read it before sending
the page out.
"""
import argparse, collections, csv, datetime, glob, gzip, json, os, re, sys
from urllib.parse import unquote

# ---------------------------------------------------------------- the rules --
# Change a value here and rebuild.
NMD_MIN = 55            # a stop must end at least this many bases before the last
                        # exon-exon join for the message to be destroyed
RESTART_CODON = 30      # a stop at or before this codon ...
RESTART_KEEP = 0.90     # ... is kept apart if the next ATG would keep this much protein
SHARED_FAMILIES = 6     # same change in this many separate M1 plants = not a real call
THIN_HOM = 8            # homozygous call with fewer reads than this gets a caution
THIN_HET = 5            # heterozygous call with this many changed reads or fewer, same
STORE_MINIMUM = 40      # Store 2 rule 1: seeds that must stay in the packet
HOM_SHARE = {'M3': 1/4, 'M4': 3/8}   # share of homozygous seed from a heterozygous M2

BASES = 'TCAG'
CODON = dict(zip((a+b+c for a in BASES for b in BASES for c in BASES),
    'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
COMP = str.maketrans('ACGTN', 'TGCAN')
def revcomp(s): return s.translate(COMP)[::-1]
def stop(msg): sys.exit('\nSTOPPED: ' + msg + '\nNo page was written.')


# ------------------------------------------------------------ reading files --
def opener(p): return gzip.open(p, 'rt', encoding='utf-8') if p.endswith('.gz') else open(p, encoding='utf-8-sig')

def pick(folder, given, patterns, label, option):
    if given:
        if not os.path.exists(given): stop('%s file not found: %s' % (label, given))
        return given
    hits = sorted({h for p in patterns for h in glob.glob(os.path.join(folder, p))
                   if not os.path.basename(h).startswith('~$')})
    if not hits: stop('no %s file (%s) in %s' % (label, ' or '.join(patterns), folder))
    if len(hits) > 1:
        stop('more than one %s file in %s:\n  %s\nName the one to use with %s.' % (label, folder, '\n  '.join(hits), option))
    return hits[0]

def read_fasta(path):
    seqs, gid = {}, None
    for line in opener(path):
        line = line.strip()
        if not line: continue
        if line[0] == '>':
            m = re.match(r'>(\S+):(\d+)-(\d+)\s+(\S+)', line)
            if not m: stop('sequence header not understood: ' + line)
            gid = m.group(4); seqs[gid] = [m.group(1), int(m.group(2)), int(m.group(3)), []]
        else: seqs[gid][3].append(line.upper())
    for g, v in seqs.items():
        v[3] = ''.join(v[3])
        if len(v[3]) != v[2]-v[1]+1: stop('sequence length does not match its header: ' + g)
    return seqs

def read_gff(path):
    genes, txs, version = {}, {}, ''
    for line in opener(path):
        if line.startswith('#!annotation-version'): version = line.split(None, 1)[1].strip()
        if line[0] == '#' or not line.strip(): continue
        f = line.rstrip('\n').split('\t'); kind = f[2]
        at = {k: unquote(v) for k, v in (x.split('=', 1) for x in f[8].split(';') if '=' in x)}
        s, e = int(f[3]), int(f[4])
        if kind in ('gene', 'pseudogene'):
            genes[at['ID']] = dict(chrom=f[0], s=s, e=e, strand=f[6], tx=[], note=at.get('Note', ''),
                pseudo=kind == 'pseudogene' or at.get('biotype') == 'pseudogene', desc=at.get('description', ''))
        elif kind == 'mRNA' or 'transcript' in kind:
            txs[at['ID']] = dict(id=at['ID'], gene=at['Parent'], canon='canonical' in at.get('tag', ''), exons=[], cds=[])
        elif kind.endswith('exon'): txs[at['Parent']]['exons'].append((s, e))
        elif kind == 'CDS': txs[at['Parent']]['cds'].append((s, e))
    for t in txs.values(): genes[t['gene']]['tx'].append(t)
    for gid, g in genes.items():
        g['tx'].sort(key=lambda t: (not t['canon'], t['id']))
        if sum(t['canon'] for t in g['tx']) != 1: stop('gene without exactly one canonical transcript: ' + gid)
    return genes, version

def read_groups(path):
    out = []
    for r in csv.DictReader(opener(path)):
        ids = {c: (r[c+'_copy'].strip() if r[c+'_copy'].strip().startswith('Td') else '') for c in 'AB'}
        out.append(dict(id=r['group_id'].strip(), sym=r['symbol'].strip(), desc=r['description'].strip(),
            al=[a.strip() for a in r['aliases'].split(';') if a.strip()], comment=(r.get('comment') or '').strip(), **ids))
    return out

def read_stock(path):
    import openpyxl
    ws = openpyxl.load_workbook(path, data_only=True).worksheets[0]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    h = next((i for i, r in enumerate(rows) if r and str(r[0]).strip() == 'Line'), None)
    if h is None: stop('no header row starting with "Line" in the stock workbook')
    head = [str(x).strip() if x is not None else '' for x in rows[h]]
    need = ['Line', 'M1 plant', 'Seed gen.', 'Seeds on hand', 'Germ. %', 'Status']
    for n in need:
        if n not in head: stop('column "%s" is missing from the stock workbook' % n)
    counted = next((str(r[0]) for r in rows[:h] if r[0] and 'ounted' in str(r[0])), '')
    stock = collections.OrderedDict()
    for r in rows[h+1:]:
        if not r[0]: continue
        d = dict(zip(head, r)); ln = str(d['Line']).strip()
        if ln in stock: stop('line twice in the stock workbook: ' + ln)
        if d['Seed gen.'] not in HOM_SHARE: stop('%s: seed generation %r has no rule (HOM_SHARE)' % (ln, d['Seed gen.']))
        if not (isinstance(d['Seeds on hand'], (int, float)) and isinstance(d['Germ. %'], (int, float)) and 0 <= d['Germ. %'] <= 100):
            stop('%s: seed count or germination is not a number' % ln)
        if d['Status'] not in ('OK', 'HOLD', 'EXHAUSTED'): stop('%s: unknown status %r' % (ln, d['Status']))
        def day(x): return x.strftime('%Y-%m-%d') if isinstance(x, (datetime.date, datetime.datetime)) else str(x or '')
        stock[ln] = [ln, d['M1 plant'], d['Seed gen.'], str(d.get('Harvest') or ''), int(d['Seeds on hand']), d['Germ. %'],
                     day(d.get('Germ. test')), d.get('Drawer') or '', d['Status'], d.get('Remarks') or '']
    return stock, counted

def read_calls(path):
    calls, skipped, seen = [], 0, set()
    for r in csv.DictReader(opener(path), delimiter='\t'):
        ref, alt = r['ref'].upper(), r['alt'].upper()
        if len(ref) != 1 or len(alt) != 1 or ref not in 'ACGT' or alt not in 'ACGT': skipped += 1; continue
        gt = r['gt']
        if gt in ('1/1', '1|1'): h = (1, 1)
        elif gt == '0/1' or gt == '1/0': h = None
        elif gt == '0|1': h = (0, 1)
        elif gt == '1|0': h = (1, 0)
        else: stop('genotype not understood: %r' % gt)
        key = (r['line'], r['chrom'], r['pos'])
        if key in seen: stop('same line and position twice in the calls: %s %s:%s' % key)
        seen.add(key)
        ps = r.get('ps', '.')
        calls.append(dict(line=r['line'], chrom=r['chrom'], pos=int(r['pos']), ref=ref, alt=alt, hap=h,
                          hom=h == (1, 1), rd=int(r['ref_dp']), ad=int(r['alt_dp']), ps=None if ps in ('.', '') else ps))
    return calls, skipped


# ------------------------------------------------ what a change does (one tx) --
class Tx:
    """One transcript, with everything in 5' to 3' order of the gene."""
    def __init__(self, t, gene, seq):
        self.id, self.short, self.canon = t['id'], '.'+t['id'].rsplit('.', 1)[1], t['canon']
        self.rev = gene['strand'] == '-'; self.s0, self.q = seq[1], seq[3]
        self.ex = sorted(t['exons'], reverse=self.rev); self.cd = sorted(t['cds'], reverse=self.rev)
        walk = lambda blocks: [p for a, b in blocks for p in (range(b, a-1, -1) if self.rev else range(a, b+1))]
        self.cpos, epos = walk(self.cd), walk(self.ex)
        self.ci = {p: i for i, p in enumerate(self.cpos)}; self.ei = {p: i for i, p in enumerate(epos)}
        self.cds = ''.join(self.base(p) for p in self.cpos)
        self.prot = ''.join(CODON.get(self.cds[i:i+3], 'X') for i in range(0, len(self.cds), 3))
        self.lastjoin = len(epos) - (self.ex[-1][1]-self.ex[-1][0]+1) if len(self.ex) > 1 else None
        if self.cds:
            if len(self.cds) % 3 or self.prot[0] != 'M' or self.prot.find('*') != len(self.prot)-1:
                stop('coding sequence of %s does not read from ATG to one stop' % self.id)
            self.n = len(self.prot)-1
    def base(self, p):
        b = self.q[p-self.s0]; return b.translate(COMP) if self.rev else b
    def alt(self, b): return b.translate(COMP) if self.rev else b
    def down(self, p, k): return p-k if self.rev else p+k      # k bases further along the gene
    def dist(self, a, b): return a-b if self.rev else b-a      # how far b lies beyond a
    def exon_of(self, p): return next(i for i, (a, b) in enumerate(self.ex) if a <= p <= b)
    def next_met(self, n):                                     # first ATG codon after codon n
        i = self.prot.find('M', n); return i+1 if i >= 0 else None
    def intron(self, p):
        for j in range(len(self.ex)-1):
            a = self.ex[j][0] if self.rev else self.ex[j][1]; b = self.ex[j+1][1] if self.rev else self.ex[j+1][0]
            off, off2 = self.dist(a, p), self.dist(p, b)
            if off > 0 and off2 > 0: return j, off, off2, a, b
        return None
    def hgvs(self, p):                                         # c. position of a base
        if not self.cds: return None
        if p in self.ci: return str(self.ci[p]+1)
        def edge(x):
            if x in self.ci: return str(self.ci[x]+1)
            if x in self.ei:
                k = self.ei[x]; first, last = self.ei[self.cpos[0]], self.ei[self.cpos[-1]]
                return str(k-first) if k < first else '*'+str(k-last)
        if p in self.ei: return edge(p)
        i = self.intron(p)
        if i: return edge(i[3])+'+'+str(i[1]) if i[1] <= i[2] else edge(i[4])+'-'+str(i[2])
        start = self.ex[0][1] if self.rev else self.ex[0][0]; end = self.ex[-1][0] if self.rev else self.ex[-1][1]
        if self.dist(p, start) > 0: return str(-self.ei[self.cpos[0]]-self.dist(p, start))
        return '*'+str(len(self.ei)-1-self.ei[self.cpos[-1]]+self.dist(end, p))

pct = lambda x: '%d%%' % max(1, round(100*x))
SURE, MAYBE, PROT, NONE, FALSE_ = 0, 1, 2, 3, 4       # the five classes on the page

def codon_effect(t, k, new):
    """Effect of codon number k (from 0) becoming `new`.  -> class, what, why, protein change"""
    old = t.cds[3*k:3*k+3]; a, b = t.prot[k], CODON[new]; pc = '%s%d%s' % (a, k+1, b)
    if a == b: return NONE, 'Silent: the protein does not change', '', pc
    if k == 0:
        m = t.next_met(1)
        why = ('Start signal lost, but the cell can start again at amino acid %d and lose only the first %s of the protein.' % (m, pct((m-1)/t.n))
               if m else 'Start signal lost and no second start in frame.')
        return MAYBE, 'Start signal lost', why, 'M1?'
    if a == '*': return PROT, 'Normal stop lost: the protein gets extra length', '', pc
    if b != '*': return PROT, 'Changes one amino acid; effect on the protein not known', '', pc
    lost = 1-k/t.n; what = 'Premature stop: cuts off the last %s of the protein' % pct(lost)
    e = t.exon_of(t.cpos[3*k+2]); end = t.ei[t.cpos[3*k+2]]+1
    gap = t.lastjoin-end if t.lastjoin is not None else -1
    if gap < 0:
        return MAYBE, what, 'The stop is in the last exon, so the message is not destroyed. A protein missing its last %s may still be made, and may work.' % pct(lost), pc
    if gap < NMD_MIN:
        return MAYBE, what, 'The stop is only %d bases before the last exon join, too close to be sure the message is destroyed. A protein missing its last %s may be made.' % (gap, pct(lost)), pc
    if k+1 <= RESTART_CODON:
        m = t.next_met(k+1)
        if m and (t.n-m+1)/t.n >= RESTART_KEEP:
            return MAYBE, what, 'The stop comes right at the start. The cell can start again at amino acid %d and still make %s of the protein.' % (m, pct((t.n-m+1)/t.n)), pc
    return SURE, what, '', pc

def splice_effect(t, p, b):
    j, off, off2, a, bb = t.intron(p); n = j+1
    donor = off <= 2
    if donor: site = [t.base(t.down(a, 1)), t.base(t.down(a, 2))]; old = ''.join(site); site[off-1] = b
    else: site = [t.base(t.down(bb, -2)), t.base(t.down(bb, -1))]; old = ''.join(site); site[2-off2] = b
    new = ''.join(site)
    if donor and new == 'GT': return NONE, 'Splice site of intron %d made stronger (%s to the standard GT): the gene should work as before' % (n, old), ''
    first, last = t.ei[t.cpos[0]], t.ei[t.cpos[-1]]
    if t.ei[bb] <= first or t.ei[a] >= last: return NONE, 'Splice site of intron %d, outside the part that codes for protein' % n, ''
    what = 'Splice site destroyed (%s of intron %d, %s to %s)' % ('start' if donor else 'end', n, old, new)
    if donor and new == 'GC': return MAYBE, 'Splice site weakened (start of intron %d, GT to GC)' % n, 'GC works as a splice site in some normal genes, so some correct message is likely.'
    x = j if donor else j+1; lo, hi = t.ex[x]
    coding = sum(1 for q in range(lo, hi+1) if q in t.ci); whole = coding == hi-lo+1
    if whole and coding % 3 == 0:
        return MAYBE, what, 'If the cell skips exon %d, only %d amino acids are lost and the rest stays in frame. A shorter protein may still work.' % (x+1, coding//3)
    if whole:
        return MAYBE, what, 'Likely a knockout: skipping exon %d breaks the reading frame. But a cell can use another splice site nearby. Check the message (RT-PCR) before relying on it.' % (x+1)
    return MAYBE, what, 'Likely a knockout, but nobody can tell from the DNA how the cell will splice around it. Check the message (RT-PCR) before relying on it.'

def one_tx(t, p, b):
    """Effect of one base change on one transcript -> class, what, why, protein change"""
    if not t.cds: return NONE, 'In a gene copy that does not work anyway', '', ''
    if p in t.ci:
        i = t.ci[p]; k = i//3; c = list(t.cds[3*k:3*k+3]); c[i % 3] = b
        r = codon_effect(t, k, ''.join(c)); e = t.exon_of(p); lo, hi = t.ex[e]
        if p == (lo if t.rev else hi) and e < len(t.ex)-1 and r[0] in (PROT, NONE):
            r = (r[0], r[1]+'. Last base of exon %d: may also disturb splicing' % (e+1), r[2], r[3])
        return r
    if p in t.ei: return NONE, 'In the message but outside the protein (%s)' % ('leader' if t.ei[p] < t.ei[t.cpos[0]] else 'tail'), '', ''
    i = t.intron(p)
    if i:
        if i[1] <= 2 or i[2] <= 2: return splice_effect(t, p, b) + ('',)
        near = ', near the splice site: may weaken splicing' if i[1] <= 6 or i[2] <= 3 else ''
        return NONE, 'Inside intron %d%s' % (i[0]+1, near), '', ''
    start = t.ex[0][1] if t.rev else t.ex[0][0]
    return NONE, 'Before the gene starts (promoter side)' if t.dist(p, start) > 0 else 'After the gene ends', '', ''

def over_all_tx(txs, fn):
    """A knockout has to hit every transcript. txs[0] is the one used for numbering."""
    res = [(t, fn(t)) for t in txs]; c, what, why, pc = res[0][1]
    hit = [r for _, r in res if r[0] in (SURE, MAYBE)]
    if not hit or len(res) == 1: return c, what, why, pc
    spared = [t for t, r in res if r[0] not in (SURE, MAYBE)]
    if c in (SURE, MAYBE):
        if spared:
            o = spared[0]
            return MAYBE, what, 'The gene also makes a second form of its message (%s) that leaves this spot out. That form stays intact and gives a protein of %d amino acids instead of %d.' % (o.short, o.n, txs[0].n), pc
        if c == MAYBE: return MAYBE, what, why, pc
        worst = next(((t, r) for t, r in res if r[0] == MAYBE), None)
        return (MAYBE, what, 'Sure for the main form of the message, not for the second form (%s, which has its own numbering). ' % worst[0].short + worst[1][2], pc) if worst else (SURE, what, why, pc)
    t, r = next((t, r) for t, r in res if r[0] in (SURE, MAYBE))
    return MAYBE, r[1]+' in message form %s only' % t.short, 'The main form of the message is not touched.', pc


# -------------------------------------------------------------- putting it up --
def build(args):
    f = dict(fasta=pick(args.data, args.fasta, ['*_targets.fa.gz', '*_targets.fa'], 'sequence', '--fasta'),
             gff=pick(args.data, args.gff, ['*_targets.gff3.gz', '*_targets.gff3'], 'gene model', '--gff'),
             calls=pick(args.data, args.calls, ['jmp_calls_r*.tsv.gz', 'jmp_calls_r*.tsv'], 'calls', '--calls'),
             groups=pick(args.data, args.groups, ['gene_groups*.csv'], 'gene group', '--groups'),
             stock=pick(args.data, args.stock, ['JMP_seed_stock_*.xlsx'], 'seed stock', '--stock'))
    seqs = read_fasta(f['fasta']); genes, annot = read_gff(f['gff']); groups = read_groups(f['groups'])
    stock, counted = read_stock(f['stock']); calls, skipped = read_calls(f['calls'])

    # --- do the files belong together?
    ids = [g[c] for g in groups for c in 'AB' if g[c]]
    if len(ids) != len(set(ids)): stop('a gene is in two groups')
    if set(ids) != set(genes) or set(ids) != set(seqs):
        stop('the gene lists of the group, gene model and sequence files differ: ' + ', '.join(sorted((set(ids) ^ set(genes)) | (set(ids) ^ set(seqs)))[:10]))
    T = {g: [Tx(t, genes[g], seqs[g]) for t in genes[g]['tx']] for g in genes}
    spans = collections.defaultdict(list)
    for g, s in seqs.items(): spans[s[0]].append((s[1], s[2], g))
    outside = 0; bygene = collections.defaultdict(list)
    for c in calls:
        g = next((g for a, b, g in spans.get(c['chrom'], ()) if a <= c['pos'] <= b), None)
        if not g: outside += 1; continue
        s = seqs[g]
        if s[3][c['pos']-s[1]] != c['ref']:
            stop('the reference base of %s %s:%d is %s in the calls and %s in the sequence. Calls and sequence are from different assemblies.' % (c['line'], c['chrom'], c['pos'], c['ref'], s[3][c['pos']-s[1]]))
        bygene[g].append(c)
    nostock = sorted({c['line'] for c in calls}-set(stock))
    for ln in nostock: stock[ln] = [ln, '', 'M3', '', 0, 0, '', '', 'NOT COUNTED', 'not in the stock workbook']
    lines = sorted(stock); lix = {l: i for i, l in enumerate(lines)}

    # --- calls that cannot be real: same change in many unrelated M1 plants
    fam = collections.defaultdict(set)
    for c in calls: fam[c['chrom'], c['pos'], c['alt']].add(stock[c['line']][1] or c['line'])
    shared = {k: len(v) for k, v in fam.items() if len(v) >= SHARED_FAMILIES}
    partner = {g[c]: g['B' if c == 'A' else 'A'] for g in groups for c in 'AB' if g[c]}
    def partner_has(g, p, alt):
        """Does the other gene copy carry this very base at the matching place?"""
        o = partner.get(g)
        if not o: return False
        s, q = seqs[g], seqs[o][3]; w = 30; i = p-s[1]; win, a = s[3][max(0, i-w):i+w+1], alt
        if i < w or len(win) < 2*w+1: return False
        if genes[g]['strand'] != genes[o]['strand']: q = revcomp(q)
        best = max(range(len(q)-2*w), key=lambda j: sum(x == y for x, y in zip(win, q[j:j+2*w+1])))
        return q[best+w] == a and sum(x == y for x, y in zip(win, q[best:best+2*w+1])) >= 50

    S, sidx = [], {}                                        # text table, each text once
    def txt(s):
        if s not in sidx: sidx[s] = len(S); S.append(s)
        return sidx[s]
    G, tally, gix = [], collections.Counter(), {}
    sharedlog, twins = [], []
    for grp_i, grp in enumerate(groups):
        for cp in 'AB':
            gid = grp[cp]
            if not gid: continue
            g, txs, t0 = genes[gid], T[gid], T[gid][0]
            V, vix, H = [], {}, []
            def variant(key, make):
                if key not in vix: vix[key] = len(V); V.append(make())
                return vix[key]
            def c_name(p, ref, alt):
                h = t0.hgvs(p); return 'c.%s%s>%s' % (h, t0.alt(ref), t0.alt(alt)) if h else ''
            byline = collections.defaultdict(list)
            for c in bygene[gid]: byline[c['line']].append(c)
            for ln in sorted(byline):
                cs = sorted(byline[ln], key=lambda c: c['pos']); used, notes = set(), {}
                real = [c for c in cs if (c['chrom'], c['pos'], c['alt']) not in shared]
                # two changes in one codon have to be read together, on the chromosome copy they sit on
                cod = collections.defaultdict(list)
                for c in real:
                    if c['pos'] in t0.ci: cod[t0.ci[c['pos']]//3].append(c)
                for k, m in cod.items():
                    if len(m) < 2: continue
                    known = all(c['hom'] or (c['hap'] and c['ps'] == m[0]['ps']) for c in m) or sum(not c['hom'] for c in m) == 1
                    haps = [c['hap'] or (0, 1) for c in m]
                    both = [i for i in (0, 1) if sum(h[i] for h in haps) > 1]
                    name = lambda c: one_tx(t0, c['pos'], t0.alt(c['alt']))[3]
                    if not known:
                        for c in m: notes[id(c)] = 'A second change (%s) sits in the same codon; the data do not say whether they are on the same chromosome copy' % ', '.join(name(x) for x in m if x is not c)
                    elif not both:
                        for c in m: notes[id(c)] = 'The other change in this codon (%s) is on the other chromosome copy, so the two do not combine' % ', '.join(name(x) for x in m if x is not c)
                    elif all(h == haps[0] for h in haps):
                        key = tuple((c['pos'], c['alt']) for c in m)
                        def make(m=m, k=k):
                            def eff(t):
                                kk = t.ci[m[0]['pos']]//3 if m[0]['pos'] in t.ci else None
                                if kk is None or any(c['pos'] not in t.ci or t.ci[c['pos']]//3 != kk for c in m): return one_tx(t, m[0]['pos'], t.alt(m[0]['alt']))
                                new = list(t.cds[3*kk:3*kk+3])
                                for c in m: new[t.ci[c['pos']] % 3] = t.alt(c['alt'])
                                return codon_effect(t, kk, ''.join(new))
                            cl, what, why, pc = over_all_tx(txs, eff)
                            order = sorted(m, key=lambda c: t0.ci[c['pos']])
                            what += '. Two changes in one codon, read together (alone: %s)' % ' and '.join(name(c) for c in order)
                            twins.append((ln, gid, pc, cl))
                            return [[c['pos'] for c in m], ' + '.join(c['ref']+'>'+c['alt'] for c in m), cl, txt(what), txt(why), pc, ' + '.join(c_name(c['pos'], c['ref'], c['alt']) for c in order)]
                        v = variant(key, make)
                        H.append([lix[ln], v, 1 if m[0]['hom'] else 0, min(m, key=lambda c: c['ad'])['rd'], min(c['ad'] for c in m)])
                        used.update(id(c) for c in m)
                    else:
                        for c in m: notes[id(c)] = 'A second change in this codon (%s) is present on one chromosome copy; read the two together' % ', '.join(name(x) for x in m if x is not c)
                for c in cs:
                    if id(c) in used: continue
                    def make(c=c):
                        cl, what, why, pc = over_all_tx(txs, lambda t: one_tx(t, c['pos'], t.alt(c['alt'])))
                        k = (c['chrom'], c['pos'], c['alt'])
                        if k in shared:
                            o = partner_has(gid, c['pos'], c['alt'])
                            why = 'The same change is reported in %d unrelated lines. Random mutation does not do that. ' % shared[k] + (
                                'The other gene copy has this very base at the same place, so these are its reads landing here by mistake.' if o else
                                'It is a reading error or a difference that was there before treatment.')
                            what = 'Not a real mutation. Reported as: '+what[0].lower()+what[1:]
                            sharedlog.append((gid, c['pos'], shared[k], pc, o)); cl = FALSE_
                        return [c['pos'], c['ref']+'>'+c['alt'], cl, txt(what), txt(why), pc, c_name(c['pos'], c['ref'], c['alt'])]
                    v = variant((c['pos'], c['alt']), make)
                    h = [lix[ln], v, 1 if c['hom'] else 0, c['rd'], c['ad']]
                    if id(c) in notes: h.append(txt(notes[id(c)]))
                    H.append(h)
            for h in H: tally[V[h[1]][2]] += 1
            gix[gid] = len(G)
            G.append(dict(id=gid, g=grp_i, cp=cp, ch=g['chrom'], s=g['s'], e=g['e'], st=g['strand'], a=seqs[gid][1], b=seqs[gid][2],
                note=(g['note'] or 'annotated as a pseudogene') if g['pseudo'] else '',
                tx=[dict(n=t.short, ex=t.ex, cd=t.cd, p=t.prot, c=t.cds) for t in txs], v=V, h=H))
    for grp in groups:
        for c in 'AB': grp[c] = gix[grp[c]] if grp[c] else -1
    rel = re.search(r'_(r\d+)_(\d{4}-\d\d-\d\d)', os.path.basename(f['calls']))
    sdate = re.search(r'(\d{4}-\d\d-\d\d)', os.path.basename(f['stock']) + ' ' + counted)
    asm = re.match(r'([A-Za-z]+_v[\d.]+)_', os.path.basename(f['fasta']))
    meta = dict(release=rel.group(1) if rel else os.path.basename(f['calls']), callsDate=rel.group(2) if rel else '',
        annotation=annot, assembly=asm.group(1) if asm else '', stockDate=sdate.group(1) if sdate else '',
        files={k: os.path.basename(v) for k, v in f.items()}, nCalls=len(calls)-outside, nGenes=len(G), nGroups=len(groups), nLines=len(lines),
        rules=dict(nmd=NMD_MIN, restart=RESTART_CODON, keep=RESTART_KEEP, shared=SHARED_FAMILIES, thinHom=THIN_HOM, thinHet=THIN_HET, store=STORE_MINIMUM, share=HOM_SHARE))
    data = dict(meta=meta, lines=[stock[l] for l in lines], groups=groups, genes=G, text=S)
    blob = json.dumps(data, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/')
    page = PAGE.replace('/*DATA*/', blob)
    with open(args.out, 'w', encoding='utf-8') as fh: fh.write(page)
    size = os.path.getsize(args.out)/1e6

    # --- report
    print('Calls %s (%s), annotation %s, stock count %s' % (meta['release'], meta['callsDate'], annot, meta['stockDate']))
    print('%d lines, %d genes in %d groups, %d calls used' % (len(lines), len(G), len(groups), len(calls)-outside))
    if skipped: print('NOTE: %d calls that are not single-base changes were left out' % skipped)
    if outside: print('NOTE: %d calls outside the gene intervals were left out' % outside)
    if nostock: print('WARNING: %d lines have calls but no stock entry: %s' % (len(nostock), ', '.join(nostock[:10])))
    print('Rows on the page: %d count-on knockouts, %d possible knockouts, %d protein changes, %d others, %d false calls' % tuple(tally[i] for i in range(5)))
    print('Two changes read together in one codon: %d, of which %d give a count-on knockout' % (len(twins), sum(x[3] == SURE for x in twins)))
    print('Changes rejected because %d or more unrelated lines share them: %d' % (SHARED_FAMILIES, len(sharedlog)))
    for gid, p, n, pc, o in sharedlog: print('   %-20s %d  %-7s %3d M1 plants%s' % (gid, p, pc, n, '  (base of the other gene copy)' if o else ''))
    print('Wrote %s, %.1f MB' % (args.out, size))
    if size > 15: print('WARNING: over the 15 MB limit of DS-REQ-0117 item 2')


# ---------------------------------------------------------------- the page --
# PAGE starts
PAGE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JMP mutant finder</title>
<link rel="icon" href="data:,">
<style>
:root{--ink:#1d2329;--mute:#56616c;--line:#d5dbe1;--bg:#f5f6f8;--sure:#a3161a;--sureb:#fbeceb;--maybe:#8a5200;--maybeb:#fdf3e0;--maybem:#e08e00;--prot:#1f5fa8;--good:#1b6b3a;--goodb:#e7f4ec;--brand:#17405e}
*{box-sizing:border-box}
body{margin:0;font:16px/1.42 "Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
header{background:var(--brand);color:#fff;padding:10px 22px 12px;position:sticky;top:0;z-index:5;box-shadow:0 1px 5px #0004}
.bar{display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap}
header h1{font-size:21px;margin:7px 8px 0 0;font-weight:650;white-space:nowrap;cursor:pointer}
#q{flex:1 1 420px;font-family:inherit;font-size:19px;line-height:1.3;padding:8px 12px;border:0;border-radius:6px;resize:none;height:42px;overflow:auto;color:var(--ink)}
button{font:inherit;cursor:pointer;border-radius:6px;border:1px solid #b9c3cc;background:#fff;color:var(--brand);padding:6px 13px}
button:hover{background:#eaf1f6}
button.go{height:42px;background:#f3b63f;border-color:#f3b63f;color:#222;font-weight:650;padding:0 22px}
.conf{display:flex;align-items:center;gap:7px;height:42px;white-space:nowrap}
.conf input{width:68px;font-family:inherit;font-size:18px;padding:6px;border:0;border-radius:6px;text-align:right}
.rel{font-size:13.5px;color:#d5e3ee;margin-top:6px}
main{padding:16px 22px 60px;max-width:1500px;margin:auto}
h2{font-size:25px;margin:4px 0 2px}h3{font-size:19px;margin:24px 0 4px}h2 small,h3 small{font-weight:400;color:var(--mute);font-size:15px}
p{margin:6px 0}.mute{color:var(--mute)}.tools{float:right;display:flex;gap:8px}
.card{background:#fff;border:1px solid var(--line);border-radius:9px;padding:13px 17px;margin:11px 0}
.sum{display:grid;grid-template-columns:1fr 1fr;gap:12px}.sum .card{margin:8px 0;font-size:17px}
.sum .big{font-size:20px;font-weight:650;margin-bottom:3px}
.cp{display:inline-block;min-width:27px;text-align:center;border-radius:5px;font-weight:700;color:#fff;background:#3c6e91;padding:1px 6px}.cp.B{background:#6a4c93}
table{border-collapse:collapse;width:100%;background:#fff;font-size:15px}
th{background:#e9edf1;text-align:left;vertical-align:top;padding:7px 9px;font-size:15px;border-bottom:2px solid #c3ccd4}
th span{display:block;font-weight:400;font-size:12.5px;color:var(--mute);line-height:1.25}
td{vertical-align:top;padding:8px 9px;border-bottom:1px solid var(--line)}
tr.hl td{background:#fff6cf!important}
.tw{border:1px solid var(--line);border-radius:8px;overflow:auto}
.ln{font-size:18px;font-weight:700;white-space:nowrap}.sub{font-size:13px;color:var(--mute);line-height:1.3}
.sow{font-size:20px;font-weight:700;white-space:nowrap}
a{color:#0d5a94;text-decoration:none;cursor:pointer}a:hover{text-decoration:underline}
.sure h3,h3.sure{color:var(--sure)}h3.maybe{color:var(--maybe)}
.code{font-weight:700;font-size:16px}.warn{color:#9a4b00;font-weight:600;font-size:13.5px;line-height:1.3;display:block;margin-top:3px}
.bad{color:var(--sure);font-weight:650}.ok{color:var(--good);font-weight:650}
.msg{border-left:6px solid #7a8894;background:#fff;padding:9px 14px;margin:8px 0;border-radius:4px;font-size:16.5px}
.msg.warn2{border-color:var(--maybem);background:var(--maybeb)}.msg.bad2{border-color:var(--sure);background:var(--sureb)}.msg.good2{border-color:var(--good);background:var(--goodb)}
details{margin:12px 0}summary{cursor:pointer;font-size:17px;font-weight:600;padding:9px 13px;background:#fff;border:1px solid var(--line);border-radius:8px}
summary small{font-weight:400;color:var(--mute);font-size:14.5px}
.chips a{display:inline-block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:4px 13px;margin:3px 4px 3px 0}
.ex{display:grid;grid-template-columns:270px 1fr;gap:7px 18px;font-size:17px}.ex a{font-family:Consolas,Menlo,monospace;font-size:16px;background:#eef3f7;border-radius:5px;padding:3px 9px;white-space:pre-wrap}
svg text{font-family:"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.legend{font-size:14px;color:var(--mute);display:flex;gap:20px;flex-wrap:wrap;margin:3px 0 0}.legend svg{vertical-align:-4px;margin-right:4px}
.mk{cursor:pointer}
#toast{position:fixed;bottom:22px;left:50%;transform:translateX(-50%);background:#222;color:#fff;padding:10px 20px;border-radius:7px;display:none;z-index:9}
footer{font-size:13.5px;color:var(--mute);border-top:1px solid var(--line);margin-top:34px;padding-top:10px}
@media(max-width:900px){.sum{grid-template-columns:1fr}.ex{grid-template-columns:1fr}}
@media print{header{position:static}.tools,button{display:none}}
</style>
</head>
<body>
<header>
 <div class="bar">
  <h1 id="home" title="Back to the start">JMP mutant finder</h1>
  <textarea id="q" rows="1" spellcheck="false" autocomplete="off" aria-label="Search" placeholder="Gene, line number, region, change such as W112*, or a pasted list of genes"></textarea>
  <button class="go" id="go">Find</button>
  <label class="conf">Be <input id="conf" type="number" min="50" max="99.9" step="1" value="95" aria-label="How sure, in percent"> % sure</label>
 </div>
 <div class="rel" id="rel"></div>
</header>
<main id="out">Loading…</main>
<div id="toast"></div>
<script type="application/json" id="data">/*DATA*/</script>
<script id="core">'use strict';
/* ---------- the finder itself: no page code in here ---------- */
const SURE=0, MAYBE=1, PROT=2, NONE=3, FALSE_=4;
const CLASS_NAME=['Knockout you can count on','Might be a knockout','Changes the protein','Protein not expected to change','False call, do not use'];
const AA3={Ala:'A',Arg:'R',Asn:'N',Asp:'D',Cys:'C',Gln:'Q',Glu:'E',Gly:'G',His:'H',Ile:'I',Leu:'L',Lys:'K',Met:'M',Phe:'F',Pro:'P',Ser:'S',Thr:'T',Trp:'W',Tyr:'Y',Val:'V',Ter:'*',Stop:'*',End:'*'};
const AA1={}; for(const k in AA3) if(!AA1[AA3[k]]) AA1[AA3[k]]=k;
const AAWORD={A:'alanine',R:'arginine',N:'asparagine',D:'aspartate',C:'cysteine',Q:'glutamine',E:'glutamate',G:'glycine',H:'histidine',I:'isoleucine',L:'leucine',K:'lysine',M:'methionine',F:'phenylalanine',P:'proline',S:'serine',T:'threonine',W:'tryptophan',Y:'tyrosine',V:'valine','*':'stop'};

function makeFinder(DB){
const R=DB.meta.rules, L=DB.lines.map((r,i)=>({i,id:r[0],m1:r[1],gen:r[2],harvest:r[3],seeds:r[4],germ:r[5],tested:r[6],drawer:r[7],status:r[8],remark:r[9]}));
const lineIx=new Map(L.map(l=>[l.id,l])), byM1=new Map();
for(const l of L){ if(!l.m1) continue; if(!byM1.has(l.m1)) byM1.set(l.m1,[]); byM1.get(l.m1).push(l.id); }
for(const l of L) l.sibs=(byM1.get(l.m1)||[]).filter(x=>x!==l.id);
const GRP=DB.groups, GENES=DB.genes;
GRP.forEach((g,i)=>{g.i=i; g.name=g.sym||g.id;});
GENES.forEach((g,i)=>{g.i=i; g.grp=GRP[g.g]; g.name=g.grp.name+' '+g.cp+' copy';});
const geneId=new Map(GENES.map(g=>[g.id.toLowerCase(),g]));
const hitsByLine=L.map(()=>[]); GENES.forEach(g=>g.h.forEach((h,k)=>hitsByLine[h[0]].push([g.i,k])));

/* names */
const dash=s=>s.replace(/[‐-―−]/g,'-');
const norm=s=>dash(s).toLowerCase().replace(/[^a-z0-9]/g,'');
const names=new Map(); const addName=(s,g)=>{const k=norm(s); if(!k) return; if(!names.has(k)) names.set(k,new Set()); names.get(k).add(g.i);};
for(const g of GRP){ addName(g.id,g); for(const a of [g.sym,...g.al]){ if(!a) continue; addName(a,g); const b=a.replace(/(\s+(candidate|locus)|-like)$/i,''); if(b!==a) addName(b,g); if(/^T[ad][A-Z]/.test(a)) addName(a.slice(2),g);} }
function look(s){ const k=norm(s), out=new Set(names.get(k)||[]); const t=dash(s).trim(); if(/^T[ad][-_]?[A-Z]/.test(t)) for(const x of names.get(norm(t.slice(2)))||[]) out.add(x); return [...out]; }
function resolve(raw){
  const s=dash(String(raw)).trim().replace(/[.,;:]+$/,'').replace(/^the\s+/i,'').replace(/\s*\(?\b(gene|copy)\)?$/i,'').trim();
  const out=[], add=(g,c)=>{ if(!out.some(o=>o.g===g&&(o.c===c||o.c===null))) out.push({g,c}); };
  if(!s) return {hits:[],exact:false,text:s};
  let m=s.match(/^(?:TdJAC\.?)?([1-7][AB]\d\dG\d{6})(?:\.\d+)?$/i);
  if(m){ const g=geneId.get(('tdjac.'+m[1]).toLowerCase()); return {hits:g?[{g:g.g,c:g.cp}]:[],exact:!!g,text:s,id:true}; }
  look(s).forEach(g=>add(g,null));
  if((m=s.match(/^(.+?)[-_ .(]+([AB])1?\)?$/i))) look(m[1]).forEach(g=>add(g,m[2].toUpperCase()));
  if((m=s.match(/^(.+?)([AB])1$/i))) look(m[1]).forEach(g=>add(g,m[2].toUpperCase()));
  if((m=s.match(/^(.+?)[-_ ]([AB])(\d.*)$/i))) look(m[1]+m[3]).forEach(g=>add(g,m[2].toUpperCase()));
  if((m=s.match(/^(.+?)[-_ ]?([1-7][AB])$/i))) look(m[1]).forEach(g=>{ for(const c of ['A','B']){ const x=GRP[g][c]; if(x>=0&&GENES[x].ch===m[2].toUpperCase()) add(g,c);} });
  if(out.length) return {hits:out,exact:true,text:s};
  /* nothing exact: offer what it could be */
  let stem=s, cp=null; if((m=s.match(/^(.+?)[-_ ]([AB])\d?$/i))){ stem=m[1]; cp=m[2].toUpperCase(); }
  const k=norm(stem), near=new Set();
  if(k.length>=2) for(const [n,gs] of names) if(n.startsWith(k)) gs.forEach(g=>near.add(g));
  if(k.length>=4) for(const g of GRP) if(norm(g.desc).includes(k)) near.add(g.i);
  if(!near.size&&k.length>=3) for(const [n,gs] of names) if(edit(n,k)<=1) gs.forEach(g=>near.add(g));
  return {hits:[...near].sort((a,b)=>a-b).map(g=>({g,c:cp})),exact:false,text:s};
}
function edit(a,b){ if(Math.abs(a.length-b.length)>1) return 9; let p=[...Array(b.length+1).keys()]; for(let i=1;i<=a.length;i++){ const q=[i]; for(let j=1;j<=b.length;j++) q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]!==b[j-1])); p=q; } return p[b.length]; }

/* seed */
function need(p,conf){ if(p<=0) return null; if(p>=1) return 1; return Math.max(1,Math.ceil(Math.log(1-conf/100)/Math.log(1-p)-1e-9)); }
function seed(l,hom,conf){
  const share=hom?1:R.share[l.gen], p=share*l.germ/100, n=need(p,conf);
  const can=l.status==='OK'?Math.max(0,l.seeds-R.store):0;
  let v='ok', say;
  if(l.status==='EXHAUSTED'||(l.seeds===0&&l.status==='OK')){ v='none'; say='No seed left'; }
  else if(l.status==='HOLD'){ v='hold'; say='On hold, cannot leave the store'; }
  else if(l.status!=='OK'){ v='none'; say='Not in the stock count'; }
  else if(can===0){ v='low'; say='None: '+l.seeds+' left and '+R.store+' must stay. Regrow first'; }
  else if(n===null||n>can){ v='short'; say='Only '+can+', not enough'; }
  else say='Yes, up to '+can;
  return {share,p,n,can,v,say,got:can>0?100*(1-Math.pow(1-p,can)):0};
}
/* one line of a result */
function row(g,k,conf){
  const h=g.h[k], v=g.v[h[1]], l=L[h[0]], hom=h[2]===1, pos=Array.isArray(v[0])?v[0]:[v[0]], cau=[];
  const total=h[3]+h[4];
  if(v[2]!==FALSE_){
    if(hom&&h[4]<R.thinHom) cau.push('Few reads: could be heterozygous. Check by PCR first');
    if(!hom&&h[4]<=R.thinHet) cau.push('Only '+h[4]+' reads show the change. Check by PCR first');
    if(!/^(C>T|G>A)( \+ (C>T|G>A))*$/.test(v[1])) cau.push('Not the usual EMS change. Check by PCR first');
  }
  return {line:l.id,l,g,vi:h[1],k,hom,ref:h[3],alt:h[4],total,pos,chg:v[1],cls:v[2],what:DB.text[v[3]],why:DB.text[v[4]],pc:v[5],c:v[6],note:h.length>5?DB.text[h[5]]:'',cau,plan:seed(l,hom,conf)};
}
const order={ok:0,short:1,low:2,hold:3,none:4};
function rank(a,b){ return a.cls-b.cls || order[a.plan.v]-order[b.plan.v] || (b.hom-a.hom) || (a.cau.length>0)-(b.cau.length>0) || (a.plan.n||999)-(b.plan.n||999) || b.plan.can-a.plan.can || (a.line<b.line?-1:1); }
const byPos=(a,b)=>a.g.i-b.g.i||a.pos[0]-b.pos[0]||(a.line<b.line?-1:1);
function geneRows(g,conf,only){ const r=g.h.map((_,k)=>k).filter(k=>!only||only.has(L[g.h[k][0]].id)).map(k=>row(g,k,conf)); return split(r); }

… (the rest is in the original file)
```

## finder\_note.docx

[Open the file](output/finder_note.docx) · Word document, 39 KB

For Graciela Dean and Kelly Fontenot. 10 December 2026. Calls release 3, gene models 2.1.2, seed count 23 November 2026.

The finder predicts knockouts from DNA. Nobody has measured the protein. It puts a line under “Knockouts you can count on” only when the change should destroy the gene’s message in every form the gene makes. Everything less certain is shown apart, with the reason.

#### How it decides

**Count on it (719 entries in 273 genes).** All four of these must be true:

- The change makes a premature stop. Two changes in one codon on the same chromosome are read together. JM1073 (SBE2a), JM0115 (HKT1;5) and JM1504 (SVP1) are knockouts only when read this way.

- The stop ends at least 55 bases before the last exon join. Cells normally destroy such a message. A later stop can leave a shortened protein that works.

- It hits every form of the message in the gene models. JM1414 fails here: ASN2-A1 has a second form, found in developing grain, that skips the stop.

- It is not right at the start (first 30 amino acids) with a second start signal that would restore 90% or more of the protein.

**Might be a knockout (819 entries).** Late stops, stops that miss one form of the message, lost start signals, and destroyed splice sites. Most splice-site changes probably are knockouts, but DNA alone does not show how the cell will splice around them. An RT-PCR on the message settles it. If you would rather count some splice sites as sure, that is one rule in the script and the wording around it. I left them out because a wrong line costs a season.

**False calls (19 changes, 567 entries).** A change reported in six or more unrelated lines is rejected. By chance that should not happen even once in this panel. All 19 are always heterozygous, and all 19 match the base in the other gene copy, so they are reads that landed on the wrong copy. Two of them look like stops: Lpx-1 A copy (44 lines) and TGW6 A copy (29 lines).

**Already dead.** The B copies of Lpx-1, NAM-1 and TGW6 do not work in Jacumba itself. One A-copy knockout is enough for these.

**Sister plants.** 35 pairs of lines come from one M1 plant each. A mutation they share is counted once as a separate event.

#### How it gets the number of seeds to sow

The number is the smallest n for which 1 − (1 − p)ⁿ reaches the confidence asked for. Here p is the share of seed that is homozygous times the germination in the stock workbook.

| **Sequenced M2 plant** | **Seed in the packet** | **Share homozygous**                                               | **Example**             | **Sow for 95%** |
|------------------------|------------------------|--------------------------------------------------------------------|-------------------------|-----------------|
| Homozygous             | M3 or M4               | all                                                                | JM0790, 62% germination | 4               |
| Heterozygous           | M3                     | 1 in 4                                                             | JM0725, 90% germination | 12              |
| Heterozygous           | M4                     | 3 in 8 (1/4 from homozygous M3 plants, 1/8 from heterozygous ones) | JM0661, 88% germination | 8               |

The store can release the packet count less 40 seeds, and nothing from a packet on hold. The finder shows this next to the number to sow and says so when the two do not fit. JM0725 needs 12 and can give 9.

The M4 figure is an average. A bulk made from only 30 plants can be richer or poorer than 3 in 8, which takes about one point off the 95%. Where one plant decides a season, sow one or two more.

#### What a user should not conclude

- **That the plant in the tray is the plant that was sequenced.** Seed from a heterozygous line is mixed. Genotype every plant before crossing.

- **That one knockout removes the trait.** The other gene copy usually covers for it. For both copies, genotype 47 F2 plants for 95% confidence.

- **That a gene with no knockout listed is intact in a line.** Insertions and deletions are not in release 3, sites with few reads can be missed, and the finder does not judge amino-acid swaps.

- **That a trait seen in the field comes from a change listed here.** The panel is 273 genes. Each line carries many other mutations, so knockouts need at least two independent lines or a backcross before a claim is made.

- **That a low-read call is settled.** The page marks heterozygous calls with five changed reads and homozygous calls with fewer than eight. Confirm those by PCR. JM0741 and JM0116 in this week’s answers are two of them.

- **That old numbers carry over.** Positions and lists from releases 1 and 2 do not apply. The finder says so when an amino-acid number does not match ours.

#### Keeping it current

Put the release 4 files in a new folder and run: python3 build_finder.py --data FOLDER --out mutant_finder.html. The script stops if the files do not belong together and prints a report to read before the page goes out. I tested it with a made-up release 4. The thresholds above are at the top of the script. The finder does not track withdrawals: rebuild it after each stock count.

Check: I worked out the effect of every single-change call and every seed number a second time with separate code. The two agreed except for six special cases, which I looked at one by one; the finder’s version stands.

## mutant\_finder.html

[Open the file](output/mutant_finder.html) · web page, 5.2 MB

```
JMP mutant finder 

   JMP mutant finder

   Find 
   Be   % sure 

 Loading…
```

## request\_answers.xlsx

[Open the file](output/request_answers.xlsx) · Excel workbook, 29 KB

**Sheet: Answers**

| JMP request queue: answers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Mutation calls release 3 (6 Nov 2026), gene models 2.1.2, seed count 23 Nov 2026. Seed numbers are for 95% confidence. Genotype every plant before crossing. |   |   |   |   |   |   |   |   |   |
| No. | From | Request | Can it be done? | Answer | Line numbers | To repeat it, type this in the finder | Longer list on sheet | Received | Answered |
| 1 | Mason Howell | SBE2a double null for the high-amylose line. Give me one A-copy line and one B-copy line to cross, from seed we can actually draw. And how many F2 plants must I genotype to be 95% sure of at least one that is homozygous for both? | Yes | Cross JM0661 (A copy) with JM1073 (B copy).<br>JM0661 is heterozygous. Sow 8 seeds, genotype the seedlings and cross one that is homozygous. JM1073 is homozygous. Sow 2. The store can release both.<br>In the F2, genotype 47 plants to be 95% sure of at least one homozygous for both (1 plant in 16). … | JM0661, JM1073 | SBE2a |   | 2026-11-20 | 2026-12-10 |
| 2 | Mason Howell | Lipoxygenase, for pasta colour. How many lines have lost Lpx-1, which one do I start from, and do I have to stack anything on top of it? | Yes | Two lines carry a real Lpx-1 knockout: JM0192 (homozygous) and JM0382 (heterozygous).<br>Start from JM0192. Every seed has the knockout on both chromosomes. Sow 2; the store can release up to 250.<br>You do not have to stack anything for Lpx-1. The B copy is already dead in Jacumba, so JM0192 has … | JM0192 (then JM0382) | Lpx-1 |   | 2026-11-20 | 2026-12-10 |
| 3 | Justin Flores | GW2-A1. The reviewer wants three independent knockouts showing the grain-width effect. Which three do I grow? | Not as asked | We have two independent GW2-A1 knockouts, not three. Grow these:<br>JM1000: homozygous. Sow 2.<br>JM1084: heterozygous. Sow 14 and genotype to find the homozygous plants. The store can release up to 58.<br>JM1001 looks like a third but is a sister plant of JM1000 and has the same mutation, so a … | JM1000, JM1084 | GW2 |   | 2026-11-20 | 2026-12-10 |
| 4 | Mason Howell | PPO-A1. JM1513 is homozygous, sits on a splice site and there is a mountain of seed, so I want to bulk it for the browning trial. Good to go? If something else is better, say which. | No, use JM1381 | Do not bulk JM1513. Its change turns an unusual splice signal (GC) into the normal one (GT), so the gene should work as well as before.<br>Use JM1381. It has a premature stop you can count on. It is heterozygous: sow 12, genotype, and bulk only from homozygous plants. The store can release up to … | JM1381 (JM1116 after a check) | PPO-1 |   | 2026-11-23 | 2026-12-10 |
| 5 | Wei Tran | ASN2-A1 knockouts for the acrylamide work, best first. JM1414 was top of the list in the old spreadsheet. | Partly: one line | 1. JM0741 is the only ASN2-A1 knockout you can count on. It is heterozygous: sow 13 and genotype. The store can release up to 100. Only 5 of 10 reads show the change, so confirm it by PCR first.<br>2. JM1414 should not be top of the list. Its stop is real and homozygous, but it sits in exon 6. The … | JM0741 (JM1414 not reliable) | ASN2 |   | 2026-11-23 | 2026-12-10 |
| 6 | Wei Tran | From my old notebook, NAM-A1: W112X, p.(Arg203Ter), Q315\*. Which line is each one, and is it a real knockout? | Partly: two of three | W112X is JM1231. It is a real knockout, heterozygous. Sow 12 and genotype; the store can release up to 126.<br>p.(Arg203Ter) is most likely JM0225, but the number differs. In our numbering amino acid 203 is leucine. Your notebook seems to count from the shorter form of the protein, which starts 38 … | JM1231 (JM0225 not reliable; no line for Q315\*) | NAM-A1: W112X, p.(Arg203Ter), Q315\* |   | 2026-11-24 | 2026-12-10 |
| 7 | Mason Howell | Sgp-1, A copy and B copy. Best single line for each. I would like them homozygous already if we have that. | Yes | A copy: JM0599. B copy: JM0947. Both are homozygous already and both are knockouts you can count on.<br>Sow 2 seeds of each. The store can release up to 165 of JM0599 and 110 of JM0947.<br>Each line has lost one copy only. To lose both, cross them and genotype 47 F2 plants.<br>The finder lists this … | JM0599, JM0947 | Sgp-1 |   | 2026-11-24 | 2026-12-10 |
| 8 | Dakota Hanson | Mildew nursery, Mlo-1: JM0725, JM0519 and JM0790. How many seeds of each do I sow to be 95% sure of at least one plant homozygous for the Mlo-1 mutation, and will the store release that many? | Partly: not JM0725 | JM0725: you need 12. The store can give only 9, because 40 of its 49 seeds must stay. Nine seeds give 90%, not 95%.<br>JM0519: sow 8. The store will release them.<br>JM0790: sow 4. The store will release them. It is homozygous; the number is 4 because only 62% of the seed germinates.<br>Best … | JM0790 (4 seeds), JM0519 (8 seeds) | Mlo-1 JM0725 JM0519 JM0790 |   | 2026-11-30 | 2026-12-10 |
| 9 | Wei Tran | Every change we have in the VRN-A1 promoter piece in wei\_tran\_VRN-A1\_region.bed. Line, position, change, zygosity. | Yes | There are 22 changes in 22 lines. The full list is on sheet "9 VRN-A1 promoter".<br>Homozygous (4): JM1274, JM0655, JM0070 and JM0494.<br>Heterozygous (18): JM0015, JM0218, JM0309, JM0517, JM0597, JM0605, JM0609, JM0615, JM0636, JM0701, JM0782, JM0936, JM0953, JM1094, JM1180, JM1187, JM1307, … | 22 lines, see sheet | the line from the BED file, pasted in | 9 VRN-A1 promoter | 2026-12-01 | 2026-12-10 |
| 10 | Justin Flores | For the winter crossing meeting: Psy, Wx, FT1, GPC, PDS, TGW6, CKX6, HKT1;5. For each A and B copy, how many lines carry a premature stop I can rely on, and their numbers. Stops only, leave splice sites out of the count. | Yes | Lines with a premature stop you can rely on (splice sites not counted):<br>Psy-1: A copy none; B copy 1 (JM1109).<br>Psy-2: A copy 2 (JM0606, JM1460); B copy 1 (JM0262).<br>Wx: A copy 5 (JM0213, JM0319, JM0424, JM0833, JM0869); B copy 6 (JM0202, JM0206, JM0554, JM0596, JM0826, JM0940).<br>FT1 (VRN3 … | 37 lines, see sheet | Psy, Wx, FT1, GPC, PDS, TGW6, CKX6, HKT1;5 | 10 Stops by gene copy | 2026-12-01 | 2026-12-10 |
| 11 | Dakota Hanson | JM0673 is stunted in the Brawley row. List everything it carries in the panel genes and tell me whether it has lost any of them outright. | Yes | JM0673 has not lost any panel gene outright. Its 59 entries are on sheet "11 JM0673".<br>18 swap one amino acid each. Six of those are homozygous: Wx-1 B copy (R30K), PDS A copy (R463C), NRT2.1 B copy (L118F), HG072 A copy (S274F), HG105 B copy (T133I), HG124 A copy (R46K). Nobody can say from the … | JM0673 | JM0673 | 11 JM0673 | 2026-12-02 | 2026-12-10 |
| 12 | Raymond Perry | I have one 18-cell insert left in the January crossing tray, one seed per cell. Targets are double nulls (no working A or B copy) for SBE2a, Lpx-1, Sgp-1 and GW2. For every parent I need 95% confidence of at least one plant already homozygous for the knockout. Tell me which lines and how many cells … | Partly: three of four | SBE2a, Lpx-1 and Sgp-1 go in. GW2 waits.<br>Cells needed: JM0661 8 and JM1073 2 (SBE2a); JM0192 2 (Lpx-1); JM0599 2 and JM0947 2 (Sgp-1). That is 16 of 18. Lpx-1 needs one parent only, because its B copy is already dead in Jacumba.<br>Use the 2 spare cells for one more seed each of JM0661 (9) and … | JM0661, JM1073, JM0192, JM0599, JM0947 (JM1000, JM0116 wait) | SBE2a, Lpx-1, Sgp-1, GW2 | 12 Crossing tray | 2026-12-03 | 2026-12-10 |

**Sheet: 9 VRN-A1 promoter**

| Request 9: changes in the VRN-A1 promoter piece, 5A: 217,025,130 to 217,025,629 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 22 changes. Positions count from 1, both ends included. Changes are on the forward strand, which is also the strand of the gene. |   |   |   |   |   |   |   |   |
| Line | Chromosome | Position | Change | Zygosity of the sequenced plant | Reads with the change | All reads there | Bases before the gene starts | Caution |
| JM1274 | 5A | 217025130 | C&gt;T | homozygous | 33 | 34 | 500 |   |
| JM0015 | 5A | 217025162 | C&gt;T | heterozygous | 12 | 28 | 468 |   |
| JM0615 | 5A | 217025162 | C&gt;T | heterozygous | 20 | 34 | 468 |   |
| JM0655 | 5A | 217025181 | C&gt;T | homozygous | 36 | 36 | 449 |   |
| JM0218 | 5A | 217025197 | C&gt;T | heterozygous | 21 | 41 | 433 |   |
| JM0597 | 5A | 217025215 | G&gt;A | heterozygous | 7 | 21 | 415 |   |
| JM1513 | 5A | 217025300 | G&gt;A | heterozygous | 17 | 29 | 330 |   |
| JM0070 | 5A | 217025331 | C&gt;T | homozygous | 38 | 38 | 299 |   |
| JM0605 | 5A | 217025347 | G&gt;A | heterozygous | 17 | 35 | 283 |   |
| JM0609 | 5A | 217025363 | G&gt;A | heterozygous | 10 | 22 | 267 |   |
| JM1187 | 5A | 217025430 | G&gt;A | heterozygous | 20 | 36 | 200 |   |
| JM0936 | 5A | 217025442 | G&gt;A | heterozygous | 18 | 31 | 188 |   |
| JM1180 | 5A | 217025452 | C&gt;T | heterozygous | 16 | 35 | 178 |   |
| JM0309 | 5A | 217025470 | G&gt;A | heterozygous | 18 | 28 | 160 |   |
| JM0636 | 5A | 217025474 | C&gt;T | heterozygous | 11 | 16 | 156 |   |
| JM0782 | 5A | 217025490 | G&gt;A | heterozygous | 13 | 32 | 140 |   |
| JM0953 | 5A | 217025492 | C&gt;T | heterozygous | 5 | 16 | 138 | Only 5 reads show the change. Check by PCR first |
| JM0517 | 5A | 217025495 | G&gt;A | heterozygous | 16 | 26 | 135 |   |
| JM1307 | 5A | 217025575 | G&gt;A | heterozygous | 7 | 18 | 55 |   |
| JM1094 | 5A | 217025596 | C&gt;T | heterozygous | 8 | 18 | 34 |   |
| JM0494 | 5A | 217025624 | G&gt;A | homozygous | 17 | 17 | 6 |   |
| JM0701 | 5A | 217025629 | C&gt;T | heterozygous | 11 | 21 | 1 |   |

**Sheet: 10 Stops by gene copy**

| Request 10: premature stops you can rely on, by gene copy |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Splice-site changes and late stops are not counted. All lines here are independent mutations. Sheet "10 Stops by line" has one row for each line. |   |   |   |   |   |   |
| You asked for | Gene in the finder | Copy | Lines with a stop you can rely on | Line numbers | Of these, homozygous | Remark |
| Psy | Psy-1 | A | 0 | none |   |   |
| Psy | Psy-1 | B | 1 | JM1109 | JM1109 |   |
| Psy | Psy-2 | A | 2 | JM0606, JM1460 | JM1460 |   |
| Psy | Psy-2 | B | 1 | JM0262 |   |   |
| Wx | Wx-1 | A | 5 | JM0213, JM0319, JM0424, JM0833, JM0869 | JM0319, JM0424 |   |
| Wx | Wx-1 | B | 6 | JM0202, JM0206, JM0554, JM0596, JM0826, JM0940 | JM0206, JM0596, JM0826, JM0940 |   |
| FT1 | VRN3 | A | 0 | none |   |   |
| FT1 | VRN3 | B | 0 | none |   |   |
| GPC | NAM-1 | A | 1 | JM1231 |   |   |
| GPC | NAM-1 | B | 0 | none needed |   | Copy already dead in Jacumba |
| PDS | PDS | A | 3 | JM0430, JM1433, JM1439 |   |   |
| PDS | PDS | B | 2 | JM0573, JM0649 | JM0573 |   |
| TGW6 | TGW6 | A | 3 | JM0227, JM0496, JM1082 | JM0227, JM1082 |   |
| TGW6 | TGW6 | B | 0 | none needed |   | Copy already dead in Jacumba |
| CKX6 | CKX6 | A | 2 | JM0347, JM0815 | JM0347 |   |
| CKX6 | CKX6 | B | 6 | JM0049, JM0129, JM0344, JM1045, JM1114, JM1531 | JM0344 |   |
| HKT1;5 | HKT1;5 | A | 2 | JM0054, JM0138 | JM0138 |   |
| HKT1;5 | HKT1;5 | B | 3 | JM0115, JM0566, JM1412 |   |   |

**Sheet: 10 Stops by line**

| Request 10: the same lines, one row each |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Seed numbers are for 95% confidence of at least one plant homozygous for the stop. |   |   |   |   |   |   |   |   |   |   |
| Gene | Copy | Line | Stop | Zygosity of the sequenced plant | Reads with the change | Seeds on hand | Store can release | Seeds to sow for 95% | Enough seed? | Caution |
| Psy-1 | B | JM1109 | W193\* | homozygous | 21 of 21 | 202 | 162 | 2 | yes |   |
| Psy-2 | A | JM1460 | Q68\* | homozygous | 28 of 28 | 200 | 160 | 2 | yes |   |
| Psy-2 | A | JM0606 | Q103\* | heterozygous | 17 of 22 | 264 | 224 | 12 | yes |   |
| Psy-2 | B | JM0262 | Q68\* | heterozygous | 16 of 27 | 130 | 90 | 9 | yes |   |
| Wx-1 | A | JM0424 | W418\* | homozygous | 23 of 23 | 497 | 457 | 2 | yes |   |
| Wx-1 | A | JM0319 | Q458\* | homozygous | 29 of 29 | 362 | 322 | 2 | yes |   |
| Wx-1 | A | JM0213 | Q334\* | heterozygous | 8 of 13 | 1185 | 1145 | 7 | yes |   |
| Wx-1 | A | JM0869 | Q449\* | heterozygous | 9 of 15 | 498 | 458 | 7 | yes |   |
| Wx-1 | A | JM0833 | Q164\* | heterozygous | 13 of 21 | 255 | 215 | 11 | yes |   |
| Wx-1 | B | JM0940 | Q449\* | homozygous | 16 of 16 | 405 | 365 | 2 | yes |   |
| Wx-1 | B | JM0206 | Q258\* | homozygous | 12 of 12 | 395 | 355 | 2 | yes |   |
| Wx-1 | B | JM0596 | Q246\* | homozygous | 11 of 11 | 388 | 348 | 2 | yes |   |
| Wx-1 | B | JM0826 | Q266\* | homozygous | 10 of 10 | 86 | 46 | 2 | yes |   |
| Wx-1 | B | JM0202 | Q63\* | heterozygous | 10 of 29 | 107 | 67 | 13 | yes |   |
| Wx-1 | B | JM0554 | W417\* | heterozygous | 27 of 54 | 253 | 213 | 14 | yes |   |
| NAM-1 | A | JM1231 | W112\* | heterozygous | 6 of 16 | 166 | 126 | 12 | yes |   |
| PDS | A | JM1433 | Q425\* | heterozygous | 14 of 22 | 268 | 228 | 9 | yes |   |
| PDS | A | JM0430 | Q179\* | heterozygous | 25 of 56 | 102 | 62 | 12 | yes |   |
| PDS | A | JM1439 | W231\* | heterozygous | 10 of 21 | 143 | 103 | 13 | yes |   |
| PDS | B | JM0573 | W468\* | homozygous | 35 of 35 | 185 | 145 | 2 | yes |   |
| PDS | B | JM0649 | Q58\* | heterozygous | 17 of 32 | 795 | 755 | 8 | yes |   |
| TGW6 | A | JM0227 | W187\* | homozygous | 30 of 30 | 303 | 263 | 1 | yes |   |
| TGW6 | A | JM1082 | Q112\* | homozygous | 27 of 27 | 147 | 107 | 1 | yes |   |
| TGW6 | A | JM0496 | Q51\* | heterozygous | 19 of 42 | 160 | 120 | 13 | yes |   |
| CKX6 | A | JM0347 | Q361\* | homozygous | 34 of 34 | 162 | 122 | 2 | yes |   |
| CKX6 | A | JM0815 | R277\* | heterozygous | 5 of 8 | 653 | 613 | 8 | yes | Only 5 reads show the change. Check by PCR first |
| CKX6 | B | JM0344 | Q464\* | homozygous | 14 of 14 | 250 | 210 | 2 | yes |   |
| CKX6 | B | JM0049 | R243\* | heterozygous | 33 of 60 | 372 | 332 | 7 | yes |   |
| CKX6 | B | JM1531 | Q464\* | heterozygous | 12 of 23 | 174 | 134 | 7 | yes |   |
| CKX6 | B | JM1114 | Q60\* | heterozygous | 14 of 33 | 304 | 264 | 8 | yes |   |
| CKX6 | B | JM0129 | Q334\* | heterozygous | 13 of 22 | 207 | 167 | 8 | yes |   |
| CKX6 | B | JM1045 | Q177\* | heterozygous | 7 of 17 | 36 | 0 | 13 | no: None: 36 left and 40 must stay. Regrow first |   |
| HKT1;5 | A | JM0138 | W42\* | homozygous | 42 of 42 | 229 | 189 | 2 | yes |   |
| HKT1;5 | A | JM0054 | Q132\* | heterozygous | 14 of 30 | 329 | 289 | 9 | yes |   |
| HKT1;5 | B | JM0115 | R62\* | heterozygous | 10 of 17 | 206 | 166 | 7 | yes |   |
| HKT1;5 | B | JM1412 | Q193\* | heterozygous | 9 of 27 | 416 | 376 | 8 | yes |   |
| HKT1;5 | B | JM0566 | W205\* | heterozygous | 7 of 13 | 313 | 273 | 8 | yes |   |

**Sheet: 11 JM0673**

| Request 11: everything JM0673 carries in the panel genes |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 59 entries: 18 change a protein, 40 are not expected to, 1 is a false call. Sequenced plant, not the plants in the row: heterozygous changes will differ from plant to plant. |   |   |   |   |   |   |   |   |   |   |   |
| Group | Gene | Copy | Chromosome | Position | Change | Protein change | What it does | Where | Zygosity | Reads with the change | Remark |
| Changes the protein | Wx-1 | A | 7A | 95,635,781 | C&gt;T | R139W | Changes one amino acid; effect on the protein not known | exon 3 of 11 | heterozygous | 6 of 21 | The other change in this codon (R139Q) is on the other chromosome copy, so the two do not combine |
| Changes the protein | Wx-1 | A | 7A | 95,635,782 | G&gt;A | R139Q | Changes one amino acid; effect on the protein not known | exon 3 of 11 | heterozygous | 10 of 16 | The other change in this codon (R139W) is on the other chromosome copy, so the two do not combine |
| Changes the protein | Wx-1 | B | 4A | 689,335,597 | G&gt;A | R30K | Changes one amino acid; effect on the protein not known | exon 1 of 11 | homozygous | 34 of 34 |   |
| Changes the protein | PDS | A | 4A | 129,605,159 | G&gt;A | R463C | Changes one amino acid; effect on the protein not known | exon 11 of 13 | homozygous | 18 of 18 |   |
| Changes the protein | HKT1;5 | B | 5B | 337,982,531 | G&gt;A | P510S | Changes one amino acid; effect on the protein not known | exon 3 of 3 | heterozygous | 18 of 30 |   |
| Changes the protein | ISA1 | B | 7B | 174,349,027 | G&gt;A | V685I | Changes one amino acid; effect on the protein not known | exon 16 of 18 | heterozygous | 8 of 22 |   |
| Changes the protein | PHYC | B | 5B | 152,077,795 | G&gt;A | A310T | Changes one amino acid; effect on the protein not known | exon 1 of 4 | heterozygous | 14 of 31 |   |
| Changes the protein | PHYC | B | 5B | 152,078,946 | G&gt;A | R555Q | Changes one amino acid; effect on the protein not known | exon 2 of 4 | heterozygous | 12 of 23 |   |
| Changes the protein | NRT2.1 | B | 6B | 86,886,407 | G&gt;A | L118F | Changes one amino acid; effect on the protein not known | exon 1 of 2 | homozygous | 11 of 11 |   |
| Changes the protein | PDI | B | 4B | 549,907,780 | C&gt;T | R216Q | Changes one amino acid; effect on the protein not known | exon 6 of 10 | heterozygous | 14 of 32 |   |
| Changes the protein | HG071 | A | 5A | 274,685,546 | G&gt;A | G53E | Changes one amino acid; effect on the protein not known | exon 2 of 10 | heterozygous | 9 of 25 |   |
| Changes the protein | HG072 | A | 4A | 460,784,538 | C&gt;T | S274F | Changes one amino acid; effect on the protein not known | exon 5 of 11 | homozygous | 17 of 17 |   |
| Changes the protein | HG076 | B | 1B | 291,817,107 | G&gt;A | R146H | Changes one amino acid; effect on the protein not known | exon 2 of 3 | heterozygous | 14 of 33 |   |
| Changes the protein | HG081 | B | 3B | 556,461,775 | G&gt;A | S50N | Changes one amino acid; effect on the protein not known | exon 1 of 4 | heterozygous | 24 of 41 |   |
| Changes the protein | HG096 | B | 4B | 62,273,564 | C&gt;T | M50I | Changes one amino acid; effect on the protein not known | exon 1 of 8 | heterozygous | 16 of 22 |   |
| Changes the protein | HG102 | B | 4B | 227,780,635 | C&gt;T | T136I | Changes one amino acid; effect on the protein not known | exon 1 of 3 | heterozygous | 14 of 26 |   |
| Changes the protein | HG105 | B | 7B | 545,563,276 | C&gt;T | T133I | Changes one amino acid; effect on the protein not known | exon 1 of 4 | homozygous | 7 of 7 | Few reads: could be heterozygous. Check by PCR first |
| Changes the protein | HG124 | A | 1A | 247,699,341 | C&gt;T | R46K | Changes one amino acid; effect on the protein not known | exon 1 of 6 | homozygous | 31 of 31 |   |
| Protein not expected to change | Lpx-1 | B | 4B | 369,145,347 | G&gt;A |   | In a gene copy that does not work anyway | exon 7 of 7 | homozygous | 23 of 24 |   |
| Protein not expected to change | GW2 | A | 6A | 363,916,668 | C&gt;T |   | Inside intron 7 | intron 7 | heterozygous | 19 of 41 |   |
| Protein not expected to change | GW2 | B | 6B | 76,248,579 | A&gt;G |   | Inside intron 5 | intron 5 | heterozygous | 8 of 22 | Not the usual EMS change. Check by PCR first |
| Protein not expected to change | ASN2 | A | 3A | 326,462,494 | G&gt;A |   | In the message but outside the protein (leader) | exon 1 of 9 | heterozygous | 16 of 32 |   |
| Protein not expected to change | ASN2 | B | 3B | 311,201,397 | G&gt;A |   | Inside intron 5 | intron 5 | heterozygous | 5 of 8 | Only 5 reads show the change. Check by PCR first |
| Protein not expected to change | SSIIa | B | 7B | 500,277,697 | G&gt;A |   | Inside intron 8 | intron 8 | heterozygous | 12 of 22 |   |
| Protein not expected to change | SBE2b | B | 2B | 772,904,848 | C&gt;T |   | Inside intron 18 | intron 18 | heterozygous | 15 of 31 |   |
| Protein not expected to change | SBE1 | B | 7B | 16,570,918 | C&gt;T |   | Inside intron 9 | intron 9 | heterozygous | 17 of 32 |   |
| Protein not expected to change | SBE1 | B | 7B | 16,573,558 | C&gt;T |   | In the message but outside the protein (tail) | exon 14 of 14 | homozygous | 12 of 12 |   |
| Protein not expected to change | SSIIIa | B | 1B | 368,102,387 | G&gt;A |   | Inside intron 14 | intron 14 | heterozygous | 18 of 40 |   |
| Protein not expected to change | Wx-1 | A | 7A | 95,639,027 | G&gt;A | E490E | Silent: the protein does not change | exon 11 of 11 | homozygous | 22 of 22 |   |
| Protein not expected to change | VRN3 | A | 7A | 55,280,470 | G&gt;A |   | Before the gene starts (promoter side) | 543 bases before the gene starts | heterozygous | 8 of 14 |   |
| Protein not expected to change | PDS | B | 4B | 573,100,127 | C&gt;T |   | Inside intron 3 | intron 3 | heterozygous | 18 of 48 |   |
| Protein not expected to change | TGW6 | B | 3B | 255,959,689 | C&gt;T |   | In a gene copy that does not work anyway | intron 1 | homozygous | 29 of 29 |   |
| Protein not expected to change | Lpx-2 | B | 5B | 370,975,414 | C&gt;T |   | Before the gene starts (promoter side) | 388 bases before the gene starts | homozygous | 11 of 11 |   |
| Protein not expected to change | ISA1 | B | 7B | 174,341,754 | G&gt;A |   | Inside intron 3 | intron 3 | homozygous | 19 of 19 |   |
| Protein not expected to change | CWI-1 | B | 2B | 570,659,765 | C&gt;T |   | Before the gene starts (promoter side) | 15 bases before the gene starts | heterozygous | 6 of 14 |   |
| Protein not expected to change | PHYB | B | 4B | 320,724,754 | C&gt;T |   | Inside intron 3 | intron 3 | homozygous | 23 of 23 |   |
| Protein not expected to change | FUL2 | A | 2A | 528,796,188 | C&gt;T |   | Inside intron 2 | intron 2 | heterozygous | 22 of 39 |   |
| Protein not expected to change | MRP3 | B | 4B | 31,275,111 | G&gt;A |   | Inside intron 10 | intron 10 | heterozygous | 8 of 17 |   |
| Protein not expected to change | HG064 | B | 1B | 438,358,227 | C&gt;T |   | Inside intron 5 | intron 5 | homozygous | 36 of 36 |   |
| Protein not expected to change | HG066 | B | 2B | 558,150,821 | G&gt;A |   | Inside intron 7 | intron 7 | homozygous | 12 of 12 |   |
| Protein not expected to change | HG075 | A | 5A | 376,174,517 | C&gt;T |   | Before the gene starts (promoter side) | 275 bases before the gene starts | homozygous | 23 of 23 |   |
| Protein not expected to change | HG076 | A | 1A | 165,816,742 | C&gt;T | N78N | Silent: the protein does not change | exon 2 of 3 | homozygous | 35 of 35 |   |
| Protein not expected to change | HG083 | B | 3B | 244,617,401 | C&gt;T | N612N | Silent: the protein does not change | exon 9 of 10 | homozygous | 15 of 15 |   |
| Protein not expected to change | HG086 | B | 6B | 469,561,961 | C&gt;T |   | Before the gene starts (promoter side) | 372 bases before the gene starts | heterozygous | 10 of 18 |   |
| Protein not expected to change | HG094 | A | 6A | 525,958,315 | C&gt;T | G373G | Silent: the protein does not change | exon 6 of 10 | homozygous | 40 of 40 |   |
| Protein not expected to change | HG097 | B | 6B | 383,604,415 | C&gt;T |   | Before the gene starts (promoter side) | 811 bases before the gene starts | heterozygous | 14 of 31 |   |
| Protein not expected to change | HG103 | A | 7A | 437,899,000 | G&gt;A |   | In the message but outside the protein (leader) | exon 1 of 12 | homozygous | 39 of 39 |   |
| Protein not expected to change | HG104 | A | 3A | 137,035,495 | C&gt;T |   | Inside intron 2 | intron 2 | homozygous | 24 of 24 |   |
| Protein not expected to change | HG104 | B | 3B | 359,227,161 | C&gt;T |   | Inside intron 5 | intron 5 | heterozygous | 9 of 19 |   |
| Protein not expected to change | HG113 | B | 6B | 153,829,297 | G&gt;A |   | Before the gene starts (promoter side) | 105 bases before the gene starts | heterozygous | 14 of 40 |   |
| Protein not expected to change | HG120 | A | 5A | 402,111,006 | G&gt;A | L136L | Silent: the protein does not change | exon 2 of 13 | heterozygous | 19 of 36 |   |
| Protein not expected to change | HG120 | B | 5B | 517,126,306 | C&gt;T |   | Before the gene starts (promoter side) | 64 bases before the gene starts | homozygous | 20 of 20 |   |
| Protein not expected to change | HG126 | B | 3B | 554,841,524 | C&gt;T |   | Before the gene starts (promoter side) | 599 bases before the gene starts | heterozygous | 14 of 36 |   |
| Protein not expected to change | HG129 | B | 7B | 609,230,528 | G&gt;A |   | Inside intron 8 | intron 8 | homozygous | 23 of 23 |   |
| Protein not expected to change | HG130 | B | 7B | 541,691,623 | A&gt;T | I622I | Silent: the protein does not change | exon 9 of 14 | heterozygous | 21 of 37 | Not the usual EMS change. Check by PCR first |
| Protein not expected to change | HG131 | B | 7B | 90,750,942 | C&gt;T | L63L | Silent: the protein does not change | exon 1 of 4 | heterozygous | 9 of 19 |   |
| Protein not expected to change | HG134 | B | 5B | 462,342,023 | G&gt;A |   | In the message but outside the protein (leader) | exon 1 of 7 | heterozygous | 22 of 48 |   |

… (2 more rows in the original file)

**Sheet: 12 Crossing tray**

| Request 12: one 18-cell insert, one seed per cell |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Needed = cells for 95% confidence of at least one plant homozygous for the knockout, for each parent. |   |   |   |   |   |   |   |   |   |   |   |
| Target | Copy | Line | Now or later | Cells needed | Cells to plant | Chance with the cells planted (or needed) | Sequenced plant was | Seed | Germination | Store can release | Remark |
| SBE2a | A | JM0661 | Plant now | 8 | 9 | 0.973 | heterozygous | M4 | 0.88 | 220 | Genotype the seedlings; keep the homozygous ones |
| SBE2a | B | JM1073 | Plant now | 2 | 3 | 0.992 | homozygous | M3 | 0.8 | 140 | Any seedling will do |
| Lpx-1 | A | JM0192 | Plant now | 2 | 2 | 0.992 | homozygous | M4 | 0.91 | 250 | B copy already dead, so no B parent needed |
| Sgp-1 | A | JM0599 | Plant now | 2 | 2 | 0.994 | homozygous | M4 | 0.92 | 165 | Any seedling will do |
| Sgp-1 | B | JM0947 | Plant now | 2 | 2 | 0.983 | homozygous | M3 | 0.87 | 110 | Any seedling will do |
| GW2 | A | JM1000 | Waits | 2 | 0 | 0.99 | homozygous | M4 | 0.9 | 200 | Any seedling will do |
| GW2 | B | JM0116 | Waits | 13 | 0 | 0.955 | heterozygous | M3 | 0.85 | 170 | Only 5 reads show the change: confirm by PCR first. Genotype the seedlings |
| Total planted |   |   |   | 16 | 18 |   |   |   |   |   |   |

**Sheet: Lines named**

| Every line named in answers 1 to 8 and 12, with its details |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| So that a booking can be checked without opening the finder. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Request | Line | Advice | Gene | Copy | Change | Group in the finder | Why | Zygosity | Reads with the change | Seed | Seeds on hand | Germination | Store can release | Seeds to sow for 95% |
| 1 | JM0661 | Use | SBE2a | A | W245\* | Knockout to count on | Premature stop: cuts off the last 72% of the protein | heterozygous | 16 of 39 | M4 | 260 | 0.88 | 220 | 8 |
| 1 | JM1073 | Use | SBE2a | B | R318\* | Knockout to count on | Premature stop: cuts off the last 63% of the protein. Two changes in one codon, read together (alone: R318W and R318R) | homozygous | 31 of 31 | M3 | 180 | 0.8 | 140 | 2 |
| 1 | JM0900 | Too few seeds | SBE2a | A | Q195\* | Knockout to count on | Premature stop: cuts off the last 77% of the protein | heterozygous | 8 of 12 | M3 | 47 | 0.92 | 7 | 12 |
| 1 | JM0707 | No seed | SBE2a | B | Q161\* | Knockout to count on | Premature stop: cuts off the last 81% of the protein | heterozygous | 15 of 32 | M3 | 0 | 0.86 | 0 | no seed |
| 1 | JM0372 | Do not use as a knockout | SBE2a | A | splice site | Might be a knockout | If the cell skips exon 7, only 39 amino acids are lost and the rest stays in frame. A shorter protein may still work. | homozygous | 29 of 29 | M4 | 410 | 0.95 | 370 | 1 |
| 1 | JM0919 | Do not use as a knockout | SBE2a | A | Q828\* | Might be a knockout | The stop is in the last exon, so the message is not destroyed. A protein missing its last 4% may still be made, and may work. | homozygous | 33 of 33 | M4 | 335 | 0.93 | 295 | 2 |
| 1 | JM0437 | Do not use as a knockout | SBE2a | B | Q845\* | Might be a knockout | The stop is in the last exon, so the message is not destroyed. A protein missing its last 2% may still be made, and may work. | homozygous | 22 of 22 | M4 | 520 | 0.94 | 480 | 2 |
| 2 | JM0192 | Use | Lpx-1 | A | R436\* | Knockout to count on | Premature stop: cuts off the last 49% of the protein | homozygous | 42 of 42 | M4 | 290 | 0.91 | 250 | 2 |
| 2 | JM0382 | Second choice | Lpx-1 | A | W112\* | Knockout to count on | Premature stop: cuts off the last 87% of the protein | heterozygous | 8 of 18 | M3 | 120 | 0.84 | 80 | 13 |
| 3 | JM1000 | Use | GW2 | A | Q119\* | Knockout to count on | Premature stop: cuts off the last 72% of the protein | homozygous | 11 of 11 | M4 | 240 | 0.9 | 200 | 2 |
| 3 | JM1001 | Same mutation as JM1000 | GW2 | A | Q119\* | Knockout to count on | Premature stop: cuts off the last 72% of the protein | heterozygous | 35 of 49 | M3 | 155 | 0.87 | 115 | 13 |
| 3 | JM1084 | Use | GW2 | A | W256\* | Knockout to count on | Premature stop: cuts off the last 40% of the protein | heterozygous | 13 of 32 | M3 | 98 | 0.81 | 58 | 14 |
| 3 | JM0449 | Do not use as a knockout | GW2 | A | Q407\* | Might be a knockout | The stop is in the last exon, so the message is not destroyed. A protein missing its last 4% may still be made, and may work. | homozygous | 22 of 22 | M4 | 365 | 0.94 | 325 | 2 |
| 4 | JM1381 | Use | PPO-1 | A | Q262\* | Knockout to count on | Premature stop: cuts off the last 55% of the protein | heterozygous | 20 of 40 | M3 | 132 | 0.9 | 92 | 12 |
| 4 | JM1116 | After an RT-PCR check | PPO-1 | A | splice site | Might be a knockout | Likely a knockout: skipping exon 2 breaks the reading frame. But a cell can use another splice site nearby. Check the message (RT-PCR) before relying on it. | homozygous | 17 of 17 | M4 | 175 | 0.89 | 135 | 2 |
| 4 | JM1513 | Do not use as a knockout | PPO-1 | A | splice site | Protein not expected to change | Splice site of intron 3 made stronger (GC to the standard GT): the gene should work as before | homozygous | 19 of 19 | M4 | 640 | 0.96 | 600 | 1 |
| 5 | JM0741 | Use, after a PCR check | ASN2 | A | Q213\* | Knockout to count on | Premature stop: cuts off the last 63% of the protein | heterozygous | 5 of 10 | M3 | 140 | 0.88 | 100 | 13 |
| 5 | JM1414 | Do not use as a knockout | ASN2 | A | W327\* | Might be a knockout | The gene also makes a second form of its message (.2) that leaves this spot out. That form stays intact and gives a protein of 538 amino acids instead of 580. | homozygous | 22 of 22 | M4 | 385 | 0.95 | 345 | 1 |
| 6 | JM1231 | Use | NAM-1 | A | W112\* | Knockout to count on | Premature stop: cuts off the last 73% of the protein | heterozygous | 6 of 16 | M3 | 166 | 0.9 | 126 | 12 |
| 6 | JM0225 | Do not use as a knockout | NAM-1 | A | R241\* | Might be a knockout | The stop is in the last exon, so the message is not destroyed. A protein missing its last 41% may still be made, and may work. | homozygous | 37 of 37 | M4 | 222 | 0.86 | 182 | 2 |
| 6 | JM0370 | Do not use as a knockout | NAM-1 | A | Q315Q | Protein not expected to change | Silent: the protein does not change | heterozygous | 12 of 26 | M3 | 102 | 0.98 | 62 | 11 |
| 7 | JM0599 | Use | Sgp-1 (SSIIa) | A | Q682\* | Knockout to count on | Premature stop: cuts off the last 15% of the protein | homozygous | 63 of 63 | M4 | 205 | 0.92 | 165 | 2 |
| 7 | JM0947 | Use | Sgp-1 (SSIIa) | B | Q193\* | Knockout to count on | Premature stop: cuts off the last 76% of the protein | homozygous | 30 of 30 | M3 | 150 | 0.87 | 110 | 2 |
| 8 | JM0725 | Too few seeds | Mlo-1 | A | Q148\* | Knockout to count on | Premature stop: cuts off the last 72% of the protein | heterozygous | 12 of 23 | M3 | 49 | 0.9 | 9 | 12 |
| 8 | JM0519 | Use | Mlo-1 | B | W224\* | Knockout to count on | Premature stop: cuts off the last 58% of the protein | heterozygous | 9 of 19 | M4 | 188 | 0.85 | 148 | 8 |
| 8 | JM0790 | Use | Mlo-1 | A | R309\* | Knockout to count on | Premature stop: cuts off the last 42% of the protein | homozygous | 25 of 25 | M4 | 96 | 0.62 | 56 | 4 |
| 12 | JM0116 | Later, after a PCR check | GW2 | B | Q162\* | Knockout to count on | Premature stop: cuts off the last 62% of the protein | heterozygous | 5 of 14 | M3 | 210 | 0.85 | 170 | 13 |
