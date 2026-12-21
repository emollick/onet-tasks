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
function split(rows){ const c=[[],[],[],[],[]]; rows.forEach(r=>c[r.cls].push(r)); c[0].sort(rank); c[1].sort(rank); for(const i of [2,3,4]) c[i].sort(byPos); return c; }
/* how many separate mutation events: lines from one M1 plant count once */
const events=rows=>new Set(rows.map(r=>(r.l.m1||r.line)+'|'+r.g.i+'|'+r.vi)).size;
const twin=(r,rows)=>rows.filter(x=>x!==r&&x.vi===r.vi&&x.g===r.g&&r.l.sibs.includes(x.line)).map(x=>x.line);

const nb=n=>n===1?'1 base':n.toLocaleString('en-US')+' bases';
/* where a position lies, in words */
function place(g,p){
  const t=g.tx[0], rev=g.st==='-', d=(a,b)=>rev?a-b:b-a, n=t.ex.length;
  const start=rev?t.ex[0][1]:t.ex[0][0], end=rev?t.ex[n-1][0]:t.ex[n-1][1];
  if(d(p,start)>0) return nb(d(p,start))+' before the gene starts';
  if(d(end,p)>0) return nb(d(end,p))+' after the gene ends';
  for(let i=0;i<n;i++) if(p>=t.ex[i][0]&&p<=t.ex[i][1]) return 'exon '+(i+1)+' of '+n;
  for(let i=0;i<n-1;i++){ const a=rev?t.ex[i][0]:t.ex[i][1], b=rev?t.ex[i+1][1]:t.ex[i+1][0]; if(d(a,p)>0&&d(p,b)>0) return 'intron '+(i+1); }
  return '';
}
/* protein and coding changes */
function parseChange(tok){
  const s=tok.replace(/[‐-―−]/g,'-').replace(/^[([]+|[;:.]+$/g,'').trim(); let m;
  if((m=s.match(/^(c\.)?([-*]?\d+(?:[-+]\d+)?)([ACGT])>([ACGT])$/i))) return {kind:'c',at:m[2],ref:m[3].toUpperCase(),alt:m[4].toUpperCase(),text:'c.'+m[2]+m[3].toUpperCase()+'>'+m[4].toUpperCase(),bare:!m[1]};
  const q=s.replace(/[()]/g,'');
  if((m=q.match(/^(p\.)?([A-Za-z]{3}|[A-Za-z])(\d{1,4})([A-Za-z]{3,4}|[A-Za-z*=])?$/))){
    const one=x=>{ if(!x) return ''; if(x==='*') return '*'; if(x==='=') return '='; if(x.length>1) return AA3[x[0].toUpperCase()+x.slice(1).toLowerCase()]||null; const u=x.toUpperCase(); return u==='X'?'*':(AA1[u]?u:null); };
    const a=one(m[2]); let b=one(m[4]); if(a===null||b===null||a==='*') return null; if(b==='=') b=a;
    return {kind:'p',ref:a,n:+m[3],alt:b,text:a+m[3]+b,bare:!m[1]};
  }
  return null;
}
function codonPos(g,t,n){ const rev=g.st==='-', want=[3*n-3,3*n-2,3*n-1], out=[]; let off=0; for(const [a,b] of t.cd){ const len=b-a+1; for(const w of want) if(w>=off&&w<off+len) out.push(rev?b-(w-off):a+(w-off)); off+=len; } return out; }
function cdsIndex(g,t,p){ const rev=g.st==='-'; let off=0; for(const [a,b] of t.cd){ if(p>=a&&p<=b) return off+(rev?b-p:p-a); off+=b-a+1; } return -1; }
const COMPL={A:'T',C:'G',G:'C',T:'A'};
/* look for one change in one gene copy; never silently move to another residue */
function findChange(g,q,conf){
  const out={g,q,found:[],near:[],say:[],ok:false,ours:''}, all=g.h.map((_,k)=>k), T0=g.tx[0];
  if(!T0.p){ out.say.push({t:'bad',s:g.name+' makes no protein in Jacumba ('+g.note+'), so it has no amino-acid numbering.'}); return out; }
  const at=ps=>all.filter(k=>{const v=g.v[g.h[k][1]], p=Array.isArray(v[0])?v[0]:[v[0]]; return p.some(x=>ps.includes(x));}).map(k=>row(g,k,conf));
  if(q.kind==='p'){
    const N=T0.p.length-1, places=[];
    g.tx.forEach((t,i)=>{ if(t.p[q.n-1]===q.ref&&q.n<t.p.length){ const ps=codonPos(g,t,q.n), idx=cdsIndex(g,T0,ps[0]); places.push({i,t,ps,n0:idx<0?null:Math.floor(idx/3)+1}); } });
    const main=places.find(p=>p.i===0), used=new Set();
    const report=(p,label)=>{ const ours=p.n0?q.ref+p.n0+q.alt:''; const here=at(p.ps).filter(r=>r.cls!==FALSE_), bad=at(p.ps).filter(r=>r.cls===FALSE_), hit=q.alt?here.filter(r=>r.pc===ours):here;
      if(p.i===0){ out.ok=true; out.ours=ours; }
      hit.forEach(r=>{ if(!used.has(r.k)){ used.add(r.k); r.via=label; r.ours=ours; out.found.push(r);} });
      here.filter(r=>!hit.includes(r)).forEach(r=>{ if(!used.has(r.k)){ used.add(r.k); r.via=label; out.near.push(r);} });
      return {ours,hit,here,bad}; };
    if(main){ const r=report(main,'our'); 
      if(r.hit.length) out.say.push({t:'good',s:'Amino acid '+q.n+' is '+AAWORD[q.ref]+' ('+q.ref+') in our numbering too. '+(q.alt?r.ours+' is in '+list(r.hit.map(x=>x.line))+'.':'')});
      else if(r.bad.length) out.say.push({t:'bad',s:r.ours+' is reported in '+r.bad.length+' lines but it is a false call. '+r.bad[0].why});
      else out.say.push({t:'bad',s:'Amino acid '+q.n+' is '+AAWORD[q.ref]+' ('+q.ref+') in our numbering, but no line in release '+DB.meta.release+' carries '+(q.alt?q.text:'a change there')+'.'}); }
    else { const p0=T0.p[q.n-1]; out.say.push({t:'warn',s: q.n>N ? 'Our protein has only '+N+' amino acids, so it has no number '+q.n+'.' : 'Numbering does not match. In our numbering amino acid '+q.n+' is '+AAWORD[p0]+' ('+p0+'), not '+AAWORD[q.ref]+' ('+q.ref+').'}); }
    for(const p of places){ if(p.i===0) continue; if(main&&p.n0===q.n) continue; const r=report(p,'form '+p.t.n);
      const head='In the other form of this gene\'s message ('+p.t.n+', protein of '+(p.t.p.length-1)+' amino acids) number '+q.n+' is '+AAWORD[q.ref]+'. That is the same spot as '+q.ref+p.n0+' in our numbering';
      if(r.hit.length) out.say.push({t:main?'info':'warn',s:head+', and '+(q.alt?r.ours+' is in ':'changes there are in ')+list(r.hit.map(x=>x.line))+'. '+(main?'If your source used that numbering, this is the one meant.':'This is probably what your source means.')});
      else out.say.push({t:'info',s:head+'. No line carries '+(q.alt?r.ours:'a change there')+'.'}); }
    if(!places.length) out.say.push({t:'bad',s:'None of our forms of this gene has '+AAWORD[q.ref]+' at number '+q.n+'. No line is given, because it would be a guess.'});
    if(!out.found.length&&q.alt){ const same=all.map(k=>row(g,k,conf)).filter(r=>r.cls!==FALSE_&&r.pc[0]===q.ref&&r.pc.slice(-1)===q.alt&&q.ref!==q.alt&&!used.has(r.k)); if(same.length&&same.length<12) out.say.push({t:'info',s:'Other '+q.ref+'-to-'+(q.alt==='*'?'stop':q.alt)+' changes in this gene copy: '+same.map(r=>r.pc+' in '+r.line).join(', ')+'. Check against your source before using one.'}); }
  } else {
    const num=/^\d+$/.test(q.at)?+q.at:null; let matched=false;
    const want='c.'+q.at+q.ref+'>'+q.alt, hits=all.map(k=>row(g,k,conf)).filter(r=>r.c.split(' + ').includes(want));
    const good=hits.filter(r=>r.cls!==FALSE_);
    if(good.length){ out.ok=matched=true; good.forEach(r=>out.found.push(r)); out.say.push({t:'good',s:want+' is in '+list(good.map(r=>r.line))+' in our numbering.'}); }
    else if(hits.length){ matched=true; out.say.push({t:'bad',s:want+' is reported in '+hits.length+' lines but it is a false call. '+hits[0].why}); }
    if(num){ const b=T0.c[num-1]; if(b===q.ref){ out.ok=true; if(!matched) out.say.push({t:'bad',s:'Coding base '+num+' is '+q.ref+' in our numbering, but no line in release '+DB.meta.release+' carries '+want+'.'}); }
      else if(!matched) out.say.push({t:'warn',s: b?'Numbering does not match. In our numbering coding base '+num+' is '+b+', not '+q.ref+'.':'Our coding sequence has only '+T0.c.length+' bases.'});
      g.tx.slice(1).forEach(t=>{ if(t.c[num-1]!==q.ref) return; let off=0,pp=null; for(const [a,b2] of t.cd){ const len=b2-a+1; if(num-1>=off&&num-1<off+len){ pp=g.st==='-'?b2-(num-1-off):a+(num-1-off); } off+=len; }
        const i0=cdsIndex(g,T0,pp); if(i0===num-1) return; const o='c.'+(i0+1)+q.ref+'>'+q.alt, h2=at([pp]).filter(r=>r.cls!==FALSE_&&r.c.split(' + ').includes(o)); h2.forEach(r=>{r.via='form '+t.n; out.found.push(r);});
        out.say.push({t:out.ok?'info':'warn',s:'In the other form of the message ('+t.n+') base '+num+' is '+q.ref+'. That is '+o+' in our numbering. '+(h2.length?'It is in '+list(h2.map(r=>r.line))+(out.ok?'. If your source used that numbering, this is the one meant.':'. This is probably what your source means.'):'No line carries it.')}); });
    } else if(!matched) out.say.push({t:'bad',s:'No line carries '+want+' in our numbering.'});
  }
  return out;
}
const list=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];

/* region */
function parseRegion(s0){
  const s=s0.replace(/\r/g,'').replace(/^\s+|\s+$/g,''); const x=dash(s);
  const m=x.match(/^(?:chr(?:omosome)?[ _]?)?([1-7][AB])\s*[: \t_]\s*([\d,]+)(?:\s*(?:-|\.\.+|\bto\b|[\t ])\s*([\d,]+))?([\t ]+\S.*)?$/i);
  if(!m) return null; const n=t=>+t.replace(/,/g,''); let a=n(m[2]), b=m[3]?n(m[3]):a; if(!a) return null;
  const table=!!m[3]&&!/:/.test(x.slice(0,8))&&!/\d\s*(-|\.\.|to)\s*\d/.test(x.replace(/\t.*$/,m=>m));
  const bed=table&&(/\t/.test(x)||!!m[4]);
  return {ch:m[1].toUpperCase(),a,b,bed,table,raw:x};
}
function region(r,conf,asBed){
  const bed=asBed===undefined?r.bed:asBed; let a=r.a,b=r.b,swap=false; if(b<a){[a,b]=[b,a];swap=true;} if(bed&&b>a) a+=1;
  const cover=GENES.filter(g=>g.ch===r.ch&&g.a<=b&&g.b>=a), rows=[];
  for(const g of cover) g.h.forEach((h,k)=>{ const v=g.v[h[1]], ps=Array.isArray(v[0])?v[0]:[v[0]]; if(ps.some(p=>p>=a&&p<=b)) rows.push(row(g,k,conf)); });
  rows.sort((x,y)=>x.pos[0]-y.pos[0]||(x.line<y.line?-1:1));
  const seen=cover.reduce((n,g)=>n+Math.min(b,g.b)-Math.max(a,g.a)+1,0);
  return {type:'region',ch:r.ch,a,b,bed,table:r.table,swap,cover,rows,seen,r};
}
/* lines */
function lineNo(t){ const m=String(t).match(/^(?:JM)?[-_ ]?0*(\d{1,5})$/i); return m?'JM'+m[1].padStart(4,'0'):null; }
function lineResult(id,conf){ const l=lineIx.get(id); if(!l) return {type:'line',id,l:null}; return {type:'line',id,l,rows:split(hitsByLine[l.i].map(([g,k])=>row(GENES[g],k,conf)))}; }
function geneResult(h,conf,only){ const grp=GRP[h.g]; return {type:'gene',grp,focus:h.c,only,copies:['A','B'].map(c=>({cp:c,g:grp[c]>=0?GENES[grp[c]]:null})).map(x=>Object.assign(x,{rows:x.g?geneRows(x.g,conf,only):[[],[],[],[],[]]}))}; }
function summaryRows(hits,conf){ const out=[]; for(const h of hits){ const r=geneResult(h,conf); for(const x of r.copies){ if(h.c&&h.c!==x.cp) continue; out.push(Object.assign({grp:r.grp},x)); } } return out; }

/* ---- what did the person type? ---- */
function ask(text,conf,opt={}){
  const raw=String(text||'').replace(/ /g,' '), t=dash(raw).trim(); if(!t) return {type:'home'};
  const rowsIn=t.split(/\n+/).map(x=>x.trim()).filter(Boolean);
  const regs=rowsIn.map(x=>parseRegion(x)); if(regs.every(Boolean)){ const rs=regs.map(r=>region(r,conf,opt.bed)); return rs.length===1?rs[0]:{type:'many',parts:rs}; }
  const whole=resolve(t);
  if(whole.exact&&rowsIn.length===1) return whole.hits.length===1?geneResult(whole.hits[0],conf):{type:'choose',text:t,hits:whole.hits,exact:true};
  /* line numbers, alone or with a gene */
  if(/^\d{1,4}$/.test(t)) return lineResult(lineNo(t),conf);
  const lm=[...t.matchAll(/\bJM[-_ ]?0*(\d{1,5})\b/gi)].map(m=>'JM'+m[1].padStart(4,'0'));
  if(lm.length){ const rest=t.replace(/\bJM[-_ ]?0*(\d{1,5})\b/gi,' ').replace(/\b(and|in|for|line|lines)\b|[,;:&+]/gi,' ').replace(/\s+/g,' ').trim(), ids=[...new Set(lm)];
    if(!rest) return ids.length===1?lineResult(ids[0],conf):{type:'many',parts:ids.map(i=>lineResult(i,conf))};
    const r=resolve(dash(t).replace(/\bJM[-_ ]?0*(\d{1,5})\b/gi,' ').replace(/\b(and|in|for|line|lines)\b/gi,' ').replace(/[,&+]/g,' ').replace(/\s+/g,' ').trim()); if(r.exact&&r.hits.length===1) return geneResult(r.hits[0],conf,new Set(ids)); }
  /* a change, with or without a gene */
  const toks=t.replace(/c\.\s+/gi,'c.').replace(/\s*>\s*/g,'>').replace(/(\d)\s+([ACGT]>[ACGT])\b/gi,'$1$2').split(/[\s,]+/).filter(Boolean);
  const ch=[],other=[]; for(const k of toks){ const isGene=resolve(k).exact, c=isGene?null:parseChange(k); (c?ch.push(c):other.push(k)); }
  if(ch.length){ const gt=other.filter(x=>!/^(and|in|or|the)$/i.test(x)).join(' ').replace(/[:;]+$/,'');
    if(gt){ const r=resolve(gt); if(r.exact&&r.hits.length===1){ const h=r.hits[0], gs=['A','B'].filter(c=>!h.c||h.c===c).map(c=>GRP[h.g][c]).filter(x=>x>=0).map(x=>GENES[x]); return {type:'change',grp:GRP[h.g],focus:h.c,parts:ch.flatMap(q=>gs.map(g=>findChange(g,q,conf))),qs:ch}; }
      if(r.hits.length) return {type:'choose',text:gt,hits:r.hits,exact:r.exact,add:ch.map(c=>c.text).join(', ')}; if(!(ch.length===1&&ch[0].bare&&ch[0].kind==='p')) return {type:'unknown',text:gt}; }
    else if(!(ch[0].kind==='c'&&ch[0].bare)){ const parts=ch.map(q=>{ const res=[]; let resid=0; for(const g of GENES){ if(!g.tx[0].p) continue; if(q.kind==='p'&&!g.tx.some(t=>t.p[q.n-1]===q.ref)) continue; resid++; const f=findChange(g,q,conf); if(f.found.length) res.push(f); } return {q,res,resid}; }); return {type:'anywhere',parts}; } }
  /* a list of genes */
  const cut=s=>s.split(/\n+|,|\t+|;(?=\s)|;$|\s+and\s+|\s*&\s*/i).map(x=>x.trim().replace(/[.;:]+$/,'')).filter(Boolean);
  let items=cut(t); if(items.length===1&&/\s/.test(t)){ const w=t.split(/\s+/); if(w.filter(x=>resolve(x).exact).length>=2||w.filter(x=>resolve(x).hits.length).length===w.length) items=w; }
  if(items.length===1&&t.includes(';')){ const w=t.split(/\s*;\s*/).filter(Boolean); if(w.length>1&&w.every(x=>resolve(x).hits.length)) items=w; }
  if(items.length>1){ const seen=new Set(), rows=[]; items.forEach(x=>{ const r=resolve(x), key=r.hits.map(h=>h.g+(h.c||'')).join(); if(key&&seen.has(key)) return; seen.add(key); rows.push({x,r}); }); return {type:'list',items:rows.map(({x,r})=>({x,r,rows:(r.exact||(r.hits.length&&r.hits.length<=4))?summaryRows(r.hits,conf):null}))}; }
  if(whole.hits.length) return {type:'choose',text:t,hits:whole.hits,exact:false};
  return {type:'unknown',text:t};
}
return {DB,L,lineIx,GRP,GENES,ask,resolve,seed,need,row,place,events,twin,rank,split,geneResult,list,parseChange,findChange,geneRows};
}
if(typeof module!=='undefined') module.exports={makeFinder,CLASS_NAME};
</script>
<script>
'use strict';
(function(){
const $=s=>document.querySelector(s), esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const F=makeFinder(JSON.parse($('#data').textContent)), M=F.DB.meta, nf=n=>n.toLocaleString('en-US');
window.FINDER=F;
const day=s=>{ const m=/^(\d{4})-(\d\d)-(\d\d)/.exec(s||''); return m?(+m[3])+' '+['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m[2]-1]+' '+m[1]:s; };
const annot=M.annotation.replace(/^.*_v/,'');
$('#rel').textContent='Mutation calls: release '+M.release+', '+day(M.callsDate)+'   |   Gene models: '+annot+' on '+M.assembly.replace('_',' ').replace(/^j/,'J')+'   |   Seed counted: '+day(M.stockDate)+'   |   '+M.nGenes+' trait-panel genes, '+nf(M.nLines)+' lines';
let conf=95, cur=null, curText='', csvRows=[], csvKind='rows', opt={}, lazy=[];
const plural=(n,a,b)=>n===1?'1 '+a:nf(n)+' '+(b||a+'s');
const link=(t,label,cls)=>'<a data-q="'+esc(t)+'"'+(cls?' class="'+cls+'"':'')+'>'+esc(label||t)+'</a>';
const badge=c=>'<span class="cp '+c+'">'+c+'</span>';
const gname=g=>g.grp.name;

/* ---------- tables ---------- */
const H={line:['Line','JMP number'],gene:['Gene','and copy, A or B'],copy:['Gene copy','A or B genome'],what:['What it does to the gene','W112* means amino acid 112, a W, became a stop'],pos:['Where','chromosome position, and place in the gene'],zyg:['Sequenced plant was','both chromosomes hit, or one'],reads:['Reads','with the change, of all reads there'],pack:['Seed packet','seeds left, seed generation, germination'],store:['Can the store release it?',M.rules.store+' seeds must stay behind'],sow:()=>['Sow',conf+'% sure of one plant with both chromosomes hit'],why:['Why it is kept apart','']}; H.sowl=H.sow;
function sowCell(r){ const p=r.plan; if(r.cls===4) return '<td class="sub">Do not use</td>'; if(p.v==='none') return '<td class="bad">No seed</td>'; if(p.n===null) return '<td class="bad">No live seed</td>';
  return '<td><span class="sow">'+p.n+'</span> seed'+(p.n===1?'':'s')+'<div class="sub">'+(r.hom?'every seed has it on both':(r.l.gen==='M3'?'1 seed in 4 has':'3 seeds in 8 have')+' it on both')+'</div></td>'; }
function tr(r,cols,all){
  const sib=F.twin(r,all), p=r.plan, l=r.l;
  const c={
   line:()=>'<td>'+link(r.line,r.line,'ln')+(sib.length?'<span class="warn">Same mutation as '+esc(F.list(sib))+' (sister plants). Counts once</span>':'')+'</td>',
   gene:()=>'<td style="white-space:nowrap">'+link(gname(r.g),gname(r.g))+' '+badge(r.g.cp)+'</td>',
   copy:()=>'<td>'+badge(r.g.cp)+'</td>',
   what:()=>'<td>'+(r.pc?'<span class="code">'+esc(r.pc)+'</span> ':'')+esc(r.what)+(r.note?'<div class="sub">'+esc(r.note)+'</div>':'')+'</td>',
   pos:()=>'<td><span style="white-space:nowrap">'+esc(r.g.ch)+': '+r.pos.map(nf).join('<br>and ')+'</span><div class="sub">'+esc(F.place(r.g,r.pos[0]))+'<br>'+esc(r.chg)+(r.c?' &nbsp;'+esc(r.c):'')+'</div></td>',
   zyg:()=>'<td>'+(r.hom?'<b>Homozygous</b><div class="sub">both chromosomes</div>':'Heterozygous<div class="sub">one chromosome</div>')+'</td>',
   reads:()=>'<td><span style="white-space:nowrap">'+r.alt+' of '+r.total+'</span>'+r.cau.map(x=>'<span class="warn">'+esc(x)+'</span>').join('')+'</td>',
   pack:()=>'<td><span style="white-space:nowrap">'+nf(l.seeds)+' seeds</span><div class="sub">'+esc(l.gen)+', '+l.germ+'% germinate'+(l.drawer?'<br>drawer '+esc(l.drawer):'')+'</div></td>',
   store:()=>'<td class="'+(p.v==='ok'?'ok':'bad')+'">'+esc(p.say)+((p.v==='short'&&r.cls!==4)?'<div class="sub">sowing all '+p.can+' gives '+(Math.round(p.got)>=conf?Math.floor(p.got):Math.round(p.got))+'%</div>':'')+(p.v==='hold'&&l.remark?'<div class="sub">'+esc(l.remark)+'</div>':'')+'</td>',
   sow:()=>sowCell(r), sowl:()=>sowCell(r).replace('</td>',r.cls!==4&&{short:1,low:1,hold:1}[p.v]?'<span class="bad" style="font-size:13.5px">'+(p.v==='hold'?'Packet is on hold':'Store can give only '+p.can)+'</span></td>':'</td>'), why:()=>'<td>'+esc(r.why)+'</td>'};
  return '<tr data-r="'+r.g.i+'.'+r.k+'">'+cols.map(x=>c[x]()).join('')+'</tr>';
}
function table(rows,cols){ return '<div class="tw"><table><thead><tr>'+cols.map(c=>{const h=typeof H[c]==='function'?H[c]():H[c]; return '<th>'+esc(h[0])+(h[1]?'<span>'+esc(h[1])+'</span>':'')+'</th>';}).join('')+'</tr></thead><tbody>'+rows.map(r=>tr(r,cols,rows)).join('')+'</tbody></table></div>'; }
const KO=['line','copy','what','pos','zyg','reads','pack','store','sow'], MB=['line','copy','what','why','pos','zyg','reads','pack','store','sow'];
const lcol=(cols,part)=>cols.filter(c=>!['line','pack','store'].includes(c)).map(c=>c==='copy'?'gene':c==='sow'?'sowl':c);
const gcol=cols=>cols.map(c=>c==='copy'?'gene':c);
function fold(title,sub,rows,cols,open){ if(!rows.length) return ''; const i=lazy.length; lazy.push(()=>table(rows,cols)); return '<details'+(open?' open':'')+' data-lazy="'+i+'"><summary>'+esc(title)+' ('+nf(rows.length)+') <small>'+esc(sub)+'</small></summary><div>'+(open?table(rows,cols):'')+'</div></details>'; }
const tools=()=>'<div class="tools"><button id="csv">Save as CSV</button><button id="copy">Copy link</button></div>';
const msg=(t,s)=>'<div class="msg '+({good:'good2',bad:'bad2',warn:'warn2'}[t]||'')+'">'+esc(s)+'</div>';

/* ---------- the drawing ---------- */
const SH={0:(x,y)=>'<circle cx="'+x+'" cy="'+y+'" r="7.5" fill="#c4161c" stroke="#fff" stroke-width="1.2"/>',1:(x,y)=>'<path d="M'+x+' '+(y-9)+'l8 9l-8 9l-8-9z" fill="#f0a020" stroke="#6b4300" stroke-width="1"/>',4:(x,y)=>'<path d="M'+(x-5)+' '+(y-5)+'l10 10M'+(x+5)+' '+(y-5)+'l-10 10" stroke="#555" stroke-width="2.4"/>'};
function draw(g,rows,scaleMax){
  const W=1290, L0=22, usable=W-2*L0, rev=g.st==='-', len=g.b-g.a+1, k=usable/scaleMax, X=p=>L0+(rev?g.b-p:p-g.a+0)*k, f1=n=>n.toFixed(1);
  const top=rows[0].concat(rows[1]), byV=new Map(); for(const r of top){ const id=r.vi; if(!byV.has(id)) byV.set(id,{r,ls:[]}); byV.get(id).ls.push(r.line); }
  const marks=[...byV.values()].map(m=>({x:X(m.r.pos[0]),r:m.r,label:m.ls[0]+(m.ls.length>1?' +'+(m.ls.length-1):''),all:m.ls})).sort((a,b)=>a.x-b.x);
  /* labels in one row, nudged sideways so none overlap; more rows only if they cannot fit */
  let nl=1; marks.forEach(m=>{m.w=m.label.length*9+8;}); const sum=marks.reduce((t,m)=>t+m.w,0); nl=Math.max(1,Math.ceil(sum/(W-2*L0)));
  for(let j=0;j<nl;j++){ const ms=marks.filter((m,i)=>i%nl===j); ms.forEach(m=>{m.lane=j; m.lx=m.x;});
    for(let it=0;it<200;it++){ let moved=false; for(let i=1;i<ms.length;i++){ const gap=(ms[i-1].w+ms[i].w)/2-(ms[i].lx-ms[i-1].lx); if(gap>.5){ ms[i-1].lx-=gap/2; ms[i].lx+=gap/2; moved=true; } } for(const m of ms){ m.lx=Math.min(Math.max(m.lx,m.w/2),W-m.w/2); } if(!moved) break; } }
  const y0=42+nl*19, base=y0+16; let s='';
  s+='<line x1="'+f1(X(rev?g.b:g.a))+'" x2="'+f1(X(rev?g.a:g.b))+'" y1="'+base+'" y2="'+base+'" stroke="#9aa5af" stroke-width="1.5" stroke-dasharray="3 4"/>';
  const tr1=(t,y,h,lab)=>{ const lo=Math.min(...t.ex.map(e=>e[0])), hi=Math.max(...t.ex.map(e=>e[1])); s+='<line x1="'+f1(X(rev?hi:lo))+'" x2="'+f1(X(rev?lo:hi))+'" y1="'+y+'" y2="'+y+'" stroke="#47525c" stroke-width="2"/>';
    const box=(a,b,hh,fill)=>{const x1=X(rev?b:a),x2=X(rev?a:b); s+='<rect x="'+f1(x1)+'" y="'+f1(y-hh/2)+'" width="'+f1(Math.max(1.5,x2-x1+k))+'" height="'+hh+'" fill="'+fill+'" stroke="#2b4a60" stroke-width=".7"/>';};
    t.ex.forEach(e=>box(e[0],e[1],h*(t.cd.length?.5:1),t.cd.length?'#cfdde7':'#cfcfcf')); t.cd.forEach(e=>box(e[0],e[1],h,'#7fa6c2'));
    if(h>15&&t.ex.length<26) t.ex.forEach((e,i)=>{ const cd=t.cd.find(c=>c[0]>=e[0]&&c[1]<=e[1])||e, x=(X(cd[0])+X(cd[1]))/2; if((cd[1]-cd[0])*k>9) s+='<text x="'+f1(x)+'" y="'+(y+4.5)+'" font-size="12.5" text-anchor="middle" fill="#10222f">'+(i+1)+'</text>'; }); };
  tr1(g.tx[0],base,26);
  for(const r of rows[3].concat(rows[2])){ const p=r.cls===2; for(const q of r.pos) s+='<line x1="'+f1(X(q))+'" x2="'+f1(X(q))+'" y1="'+(base+14)+'" y2="'+(base+(p?29:20))+'" stroke="'+(p?'#1f5fa8':'#a4adb5')+'" stroke-width="'+(p?1.6:1)+'"/>'; }
  const fk=new Map(rows[4].map(r=>[r.vi,r])); let fy=0; for(const r of fk.values()){ const x=f1(X(r.pos[0])); s+='<g class="mk" data-t="f"><title>False call seen in many lines: '+esc(r.pc||r.chg)+'. Do not use.</title>'+SH[4](+x,base+39)+'</g>'; fy=14; }
  for(const m of marks.slice().reverse()){ const y=y0-8, ty=14+(nl-1-m.lane)*19; s+='<g class="mk" data-m="'+m.r.g.i+'.'+m.r.k+'"><title>'+esc(m.all.join(', ')+': '+(m.r.pc?m.r.pc+' ':'')+m.r.what)+'</title><path d="M'+f1(m.lx)+' '+(ty+4)+'L'+f1(m.x)+' '+(y-6)+'V'+(base-13)+'" fill="none" stroke="'+(m.r.cls?'#c98a1c':'#c4161c')+'" stroke-width="1.5"/>'+SH[m.r.cls](+f1(m.x),y)+'<text x="'+f1(m.lx)+'" y="'+ty+'" font-size="14.5" font-weight="700" text-anchor="middle" fill="'+(m.r.cls?'#7a4800':'#a3161a')+'">'+esc(m.label)+'</text></g>'; }
  let y=base+36+fy; if(g.tx.length>1){ for(const t of g.tx.slice(1)){ y+=14; tr1(t,y,11); s+='<text x="'+(W-L0)+'" y="'+(y+21)+'" font-size="13" text-anchor="end" fill="#56616c">Second form of the message ('+t.n+'). It is made as well, so a knockout must hit both</text>'; y+=24; } }
  const bar=[100,200,500,1000,2000,5000].find(b=>b*k>70)||5000; s+='<path d="M'+L0+' '+(y+4)+'v7h'+f1(bar*k)+'v-7" fill="none" stroke="#333" stroke-width="1.5"/><text x="'+f1(L0+bar*k+8)+'" y="'+(y+13)+'" font-size="13" fill="#333">'+nf(bar)+' bases</text>';
  s+='<text x="'+f1(X(rev?g.b:g.a))+'" y="'+(base-8)+'" font-size="12.5" fill="#56616c">promoter side</text>';
  return '<svg viewBox="0 0 '+W+' '+(y+20)+'" width="100%" role="img" aria-label="Drawing of '+esc(g.name)+'">'+s+'</svg>';
}
const legend='<div class="legend"><span><svg width="18" height="18">'+SH[0](9,9)+'</svg>knockout you can count on</span><span><svg width="20" height="20">'+SH[1](10,10)+'</svg>might be a knockout</span><span><svg width="8" height="18"><path d="M4 2v15" stroke="#1f5fa8" stroke-width="2"/></svg>changes the protein</span><span><svg width="8" height="18"><path d="M4 6v8" stroke="#a4adb5" stroke-width="1.5"/></svg>no change to the protein</span><span><svg width="18" height="18">'+SH[4](9,9)+'</svg>false call</span><span>Wide boxes: exons that code for protein. Narrow boxes: exon ends that do not. Thin line: introns.</span></div>';

/* ---------- results ---------- */
function pickText(x){ const s=x.rows[0]; if(!s.length) return ''; const b=s[0], p=b.plan; if(p.v!=='ok') return '<div class="bad">None of them can be drawn from the store in the number needed now.</div>'; return '<div>Start with <b>'+link(b.line)+'</b>: '+(b.hom?'homozygous':'heterozygous')+', sow '+p.n+' seed'+(p.n===1?'':'s')+(b.cau.length?'. <span class="warn" style="display:inline">'+esc(b.cau[0])+'</span>':'')+'</div>'; }
function copyCard(grp,x){
  let h='<div class="card"><div class="big">'+badge(x.cp)+' ';
  if(!x.g) return h+'No '+x.cp+' copy known</div><div>'+esc(grp.comment||'None found')+'. It may be missing from the assembly, so do not take this as proof that the gene is absent.</div></div>';
  if(x.g.note) return h+'Already dead in Jacumba</div><div>'+esc(x.g.note.replace(/^./,c=>c.toUpperCase()))+'. Every line lacks this copy, so you do not need a mutation in it.</div></div>';
  const n=x.rows[0].length, ev=F.events(x.rows[0]);
  h+=(n?plural(n,'knockout line')+' you can count on':'No knockout you can count on')+'</div>';
  if(n&&ev<n) h+='<div class="warn">'+(ev===1?'These are one mutation':'These are '+ev+' separate mutations')+': some lines are sister plants.</div>';
  h+=pickText(x); const us=x.rows[0].filter(q=>q.plan.v==='ok').length; if(n&&us<n&&us) h+='<div class="mute">'+us+' of the '+n+' '+(us===1?'has':'have')+' enough seed that can be released.</div>'; if(x.rows[1].length) h+='<div class="mute">'+plural(x.rows[1].length,'more line')+' might be, shown apart below.</div>';
  return h+'<div class="sub">'+esc(x.g.id)+', chromosome '+esc(x.g.ch)+', '+nf(x.g.s)+' to '+nf(x.g.e)+'</div></div>';
}
function viewGene(r){
  const g=r.grp, live=r.copies.filter(x=>x.g&&!x.g.note), all=i=>r.copies.flatMap(x=>x.rows[i]); let h=tools();
  h+='<h2>'+esc(g.name)+(g.desc?' <small>'+esc(g.desc)+'</small>':'')+'</h2>'+(g.al.length?'<p class="mute">Also called '+esc(g.al.join(', '))+'</p>':'');
  if(r.only) h+=msg('info','Showing only '+F.list([...r.only])+'. ').replace('</div>',link(g.name,'Show every line')+'</div>');
  else h+='<div class="sum">'+r.copies.map(x=>copyCard(g,x)).join('')+'</div>';
  if(r.only){ const got=new Set([0,1,2,3,4].flatMap(all).map(x=>x.line)); [...r.only].forEach(l=>{ if(!F.lineIx.has(l)) h+=msg('bad',l+' is not a line in this population.'); else if(!got.has(l)) h+=msg('warn',l+' has no change in '+g.name+'.'); }); }
  const mx=Math.max(...r.copies.filter(x=>x.g).map(x=>x.g.b-x.g.a+1));
  h+='<div class="card">'+r.copies.filter(x=>x.g).map(x=>'<div><b>'+badge(x.cp)+' '+esc(g.name)+', '+x.cp+' copy'+(x.g.note?' (already dead)':'')+'</b></div>'+draw(x.g,x.rows,mx)).join('')+legend+'</div>';
  const K=all(0),B=all(1);
  h+='<h3 class="sure">Knockouts you can count on <small>The message is cut short early in every form of the gene, so no working protein is expected. Best first within each copy.</small></h3>'+(K.length?table(K,KO):'<div class="card">None in this release.</div>');
  if(live.length===2) h+='<div class="card">Both copies must be lost to lose the gene. Cross an A knockout with a B knockout and self an F1 plant that carries both: 1 F2 plant in 16 is homozygous for both. Genotype <b>'+F.need(1/16,conf)+' F2 plants</b> to be '+conf+'% sure of at least one.</div>';
  else if(live.length===1&&r.copies.some(x=>x.g&&x.g.note)) h+='<div class="card">The other copy is already dead, so one knockout in the '+live[0].cp+' copy is enough. Nothing to stack. In a cross with another parent, 1 F2 plant in 4 is homozygous: genotype <b>'+F.need(1/4,conf)+' F2 plants</b> to be '+conf+'% sure of at least one.</div>';
  if(B.length) h+='<h3 class="maybe">Might be knockouts, kept apart <small>Do not spend a season on these before the check named in the table.</small></h3>'+table(B,MB);
  h+=fold('Changes the protein','one amino acid swapped or similar; nobody can say from the DNA if it matters',all(2),KO,!!r.only)+fold('Protein not expected to change','silent changes, introns, and outside the gene',all(3),KO,!!r.only)+fold('False calls, do not use','reported in many unrelated lines at once',all(4),MB,!!r.only);
  csvRows=[0,1,2,3,4].flatMap(all); return h;
}
function viewLine(r,part){
  if(!r.l){ csvRows=part?csvRows:[]; return msg('bad','There is no line '+r.id+'. Lines run from '+F.L[0].id+' to '+F.L[F.L.length-1].id+'.'); }
  const l=r.l,c=r.rows,s=F.seed(l,true,conf); let h=part?'':tools(); h+='<h2>'+esc(r.id)+'</h2>';
  h+='<div class="sum"><div class="card"><div class="big">'+(c[0].length?plural(c[0].length,'gene copy','gene copies')+' knocked out or carrying a knockout':'No gene knocked out')+'</div>'+(c[0].length?c[0].map(x=>link(gname(x.g))+' '+badge(x.g.cp)+' '+esc(x.pc)+', '+(x.hom?'homozygous':'heterozygous')).join('<br>'):'<div>Nothing in the '+M.nGenes+' trait-panel genes that you can count on as a knockout.</div>')+(c[1].length?'<div class="mute">'+plural(c[1].length,'other change')+' might be a knockout, shown apart below.</div>':'')+'<div class="sub">The panel is a small part of the genome. A trait in the field can come from a gene that is not here.</div></div>';
  h+='<div class="card"><div class="big">Seed: '+nf(l.seeds)+' '+esc(l.gen)+'</div><div class="'+(l.status==='OK'&&s.can>0?'ok':'bad')+'">'+(l.status==='OK'&&s.can>0?'The store can release up to '+s.can:esc(l.status==='HOLD'?'On hold, cannot leave the store':s.say))+'</div><div>'+l.germ+'% germinate. Harvest '+esc(l.harvest)+', drawer '+esc(l.drawer)+'.'+(l.remark?' Store remark: '+esc(l.remark)+'.':'')+'</div>'+(l.sibs.length?'<div class="warn">Sister plant of '+l.sibs.map(x=>link(x)).join(', ')+' (same M1 plant '+esc(l.m1)+'). Shared mutations count once.</div>':'')+'</div></div>';
  if(c[0].length) h+='<h3 class="sure">Knockouts you can count on</h3>'+table(c[0],lcol(KO));
  if(c[1].length) h+='<h3 class="maybe">Might be knockouts, kept apart</h3>'+table(c[1],lcol(MB));
  h+=fold('Changes the protein','nobody can say from the DNA if it matters',c[2],lcol(KO),!part)+fold('Protein not expected to change','silent changes, introns, and outside the gene',c[3],lcol(KO),false)+fold('False calls, do not use','reported in many unrelated lines at once',c[4],lcol(MB),!part);
  csvRows=(part?csvRows:[]).concat(...c); return h;
}
function viewRegion(r,part){
  let h=part?'':tools(); h+='<h2>Chromosome '+esc(r.ch)+', '+nf(r.a)+' to '+nf(r.b)+' <small>'+nf(r.b-r.a+1)+' bases, both ends included</small></h2>';
  if(r.table) h+='<div class="msg warn2">'+(r.bed?'Read as a pasted BED line. BED files count the start from 0, so the first base is '+nf(r.a)+'. ':'Read as typed. If this came from a BED file, the first base should be one higher. ')+(part?'':'<a data-bed="'+(r.bed?0:1)+'">'+(r.bed?'Read it as typed instead':'Read it as a BED line instead')+'</a>')+'</div>';
  if(r.swap) h+=msg('info','Start and end were the wrong way round. Turned them.');
  if(!r.cover.length) h+=msg('bad','No trait-panel gene lies here, so this region was not looked at. That is not the same as having no mutations.');
  else{ h+='<p>In reach: '+r.cover.map(g=>link(gname(g))+' '+badge(g.cp)).join(', ')+'. '+(r.seen<r.b-r.a+1?'Only '+nf(r.seen)+' of these bases are in the trait panel; nothing is known about the rest.':'')+'</p>';
    h+='<p><b>'+plural(r.rows.length,'change')+'</b> in '+plural(new Set(r.rows.map(x=>x.line)).size,'line')+'</p>'; if(r.rows.length) h+=bigTable(r.rows,gcol(KO)); }
  csvRows=(part?csvRows:[]).concat(r.rows); return h;
}
function bigTable(rows,cols){ if(rows.length<=400) return table(rows,cols); const i=lazy.length; lazy.push(()=>table(rows,cols)); return table(rows.slice(0,400),cols)+'<p>Showing the first 400. <button data-all="'+i+'">Show all '+nf(rows.length)+'</button> The CSV has them all.</p>'; }
function viewChange(r){
  let h=tools()+'<h2>'+esc(r.grp.name)+': '+esc(r.qs.map(q=>q.text).join(', '))+'</h2><p class="mute">Numbers count from the start of the protein in the main form of the message, annotation '+esc(annot)+'. Old notebooks and papers may count from another form.</p>'; csvRows=[];
  let parts=r.parts; if(!r.focus) { const keep=r.qs.flatMap(q=>{ const ps=parts.filter(p=>p.q===q), f=ps.filter(p=>p.found.length||p.ok); return f.length?f:ps; }); parts=keep; }
  for(const p of parts){ h+='<h3>'+esc(p.q.text)+' in '+esc(gname(p.g))+' '+badge(p.g.cp)+'</h3>'+p.say.map(s=>msg(s.t,s.s)).join('');
    if(p.found.length){ h+=p.found.map(x=>x.cls===0?msg('good',x.line+': a knockout you can count on.'):x.cls===1?msg('warn',x.line+': might be a knockout, do not count on it. '+x.why):'').join('')+table(p.found,KO); csvRows.push(...p.found); }
    if(p.near.length) h+=fold('Other changes at the same spot','not what you asked for',p.near,KO,!p.found.length); }
  if(parts.length<r.parts.length) h+='<p class="mute">The other copy does not fit this numbering and is left out.</p>';
  return h;
}
function viewAnywhere(r){ csvRows=[]; let h=tools(); for(const p of r.parts){ h+='<h2>'+esc(p.q.text)+' <small>no gene named, so every panel gene was searched</small></h2>';
    const rows=p.res.flatMap(f=>f.found); if(!rows.length) h+=msg('bad','No line carries '+p.q.text+' in any panel gene.'); else { h+=msg('warn','The same name fits '+plural(new Set(rows.map(x=>x.g.i)).size,'gene copy','gene copies')+'. Add the gene in front to be sure, for example '+gname(rows[0].g)+' '+p.q.text+'.')+table(rows,gcol(KO)); if(rows.some(x=>x.via&&x.via!=='our')) h+=msg('info','Where the code in the table differs from what you typed, the match is in the numbering of the second form of the message.'); } csvRows.push(...rows);} return h; }
const copyTerm=(h)=>F.GRP[h.g].name+(h.c?'-'+h.c+'1':'');
function choices(hits,add){ return '<div class="chips">'+hits.map(h=>link(copyTerm(h)+(add?' '+add:''),F.GRP[h.g].name+(h.c?' '+h.c+' copy':'')+(F.GRP[h.g].desc?': '+F.GRP[h.g].desc:''))).join('')+'</div>'; }
function viewChoose(r){ csvRows=[]; return '<h2>'+(r.exact?'“'+esc(r.text)+'” is used for more than one gene':'No gene is called exactly “'+esc(r.text)+'”')+'</h2><p>'+(r.hits.length===1?'Did you mean this one?':'Pick the one you mean.')+'</p>'+choices(r.hits,r.add); }
const sumHead=['Gene','Copy','Knockouts you can count on','Their line numbers','Start with','Might be','Changes the protein','Other changes'];
function viewList(r){ csvRows=[]; csvKind='list'; let h=tools()+'<h2>'+plural(r.items.length,'name')+' <small>one row for each gene copy</small></h2>', body='';
  for(const it of r.items){ if(!it.rows){ h+=it.r.hits.length?'<div class="msg warn2">“'+esc(it.x)+'” could be several genes. '+choices(it.r.hits)+'</div>':msg('bad','“'+it.x+'” is not a gene in the trait panel, under any name we know.'); continue; }
    if(it.r.hits.length>1) h+=msg('warn','“'+it.x+'” could be '+F.list(it.r.hits.map(x=>F.GRP[x.g].name))+'. All are shown.');
    for(const x of it.rows){ const s=x.rows[0], b=s[0], dead=x.g&&x.g.note, n=s.length, ev=F.events(s); csvRows.push({asked:it.x,x});
      const first='<tr><td>'+link(x.grp.name,x.grp.name,'ln')+'<div class="sub">'+(F.resolve(it.x).exact&&x.grp.name.toLowerCase()!==it.x.toLowerCase()?'you typed '+esc(it.x)+'<br>':'')+esc(x.grp.desc)+'</div></td><td>'+badge(x.cp)+'</td>';
      if(!x.g) body+=first+'<td colspan="6">'+esc(x.grp.comment)+'</td></tr>'; else if(dead) body+=first+'<td class="sow">0</td><td colspan="5"><b>Already dead in Jacumba</b>, no mutation needed. '+esc(dead.replace(/^./,c=>c.toUpperCase()))+'.</td></tr>';
      else body+=first+'<td><span class="sow">'+n+'</span>'+(ev<n?'<span class="warn">'+ev+' separate mutation'+(ev===1?'':'s')+', sister plants</span>':'')+'</td><td>'+(n?s.map(q=>link(q.line)+' '+(q.hom?'':'<span class="sub">het.</span>')+(q.plan.v==='ok'?'':' <span class="bad" style="font-size:13px">'+({short:'too few seeds',low:'too few seeds',hold:'on hold',none:'no seed'}[q.plan.v])+'</span>')).join('<br>'):'none')+'</td><td>'+(n?(b.plan.v==='ok'?'<b>'+link(b.line)+'</b><div class="sub">'+esc(b.pc)+', '+(b.hom?'homozygous':'heterozygous')+'<br>sow '+b.plan.n+'</div>':'<span class="bad">no seed to draw</span>'):'')+'</td><td>'+x.rows[1].length+'</td><td>'+x.rows[2].length+'</td><td>'+x.rows[3].length+'</td></tr>'; } }
  if(body) h+='<div class="tw"><table><thead><tr>'+sumHead.map((t,i)=>'<th>'+t+'<span>'+['','A or B genome','all are premature stops','het. = one chromosome only','best seed position, '+conf+'% sure','see the gene page for why','one amino acid or similar','silent, introns, outside'][i]+'</span></th>').join('')+'</tr></thead><tbody>'+body+'</tbody></table></div><p class="mute">Splice-site changes are never in the count-on column. They are under “Might be”.</p>';
  return h; }
function viewHome(){ csvRows=[]; const ex=[['A gene, by any name','SBE2a','GPC-B1'],['One copy of a gene','NAM-A1','SBE-A2a'],['A line','JM0673'],['A region, as the browser shows it','5A:217,025,130-217,025,629'],['A change','NAM-A1 W112*','Wx-1 c.490C>T'],['Some lines in one gene','Mlo-1 JM0725 JM0519 JM0790'],['A list of genes','Psy, Wx, FT1, GPC']];
  return '<div class="card"><h2>Find mutants in the Jacumba population</h2><p>Type in the box at the top and press Enter. Tap an example to try it.</p><div class="ex">'+ex.map(e=>'<div>'+e[0]+'</div><div>'+e.slice(1).map(x=>link(x)).join(' &nbsp; ')+'</div>').join('')+'</div></div>'+words+
  '<div class="card"><b>Genes with a name</b><div class="chips">'+F.GRP.filter(g=>g.sym).map(g=>link(g.sym)).join('')+'</div><details data-x><summary>Genes without a name ('+F.GRP.filter(g=>!g.sym).length+')</summary><div class="chips">'+F.GRP.filter(g=>!g.sym).map(g=>link(g.id,g.id+': '+g.desc)).join('')+'</div></details></div>'; }
const words='<div class="card"><h3 style="margin-top:0">What the words mean</h3><div class="ex"><div><b>Knockout you can count on</b></div><div>A premature stop early enough that the cell destroys the message, in every form of the gene. Predicted from the DNA; nobody has tested the protein.</div><div><b>Might be a knockout</b></div><div>It could leave some working protein. The table says why. Splice-site changes are here.</div><div><b>A copy, B copy</b></div><div>Durum has most genes twice, once in each genome. One working copy usually covers for the other.</div><div><b>Homozygous, heterozygous</b></div><div>The change is on both chromosomes of the sequenced plant, or on one only.</div><div><b>W112*, R241K</b></div><div>The letter is the amino acid, the number its place in the protein. W112*: the W at 112 became a stop, written *. R241K: the R at 241 became a K.</div><div><b>Exon, intron</b></div><div>Exons are the parts of the gene that end up in the message. Introns are cut out. The cut points are the splice sites.</div><div><b>Reads</b></div><div>How many times the sequencer saw the change, of all the times it read that spot.</div><div><b>M3, M4</b></div><div>M3 is seed of the sequenced plant. M4 is a later bulk. From a heterozygous plant, 1 in 4 M3 seeds and 3 in 8 M4 seeds have the change on both chromosomes.</div><div><b>Sow</b></div><div>Seeds to sow to be as sure as you asked of at least one plant with the change on both chromosomes. It allows for germination. You must genotype the plants to find it.</div></div></div>';
function viewUnknown(r){ csvRows=[]; return msg('bad','Nothing found for “'+r.text+'”.')+'<p>The finder covers '+M.nGenes+' trait-panel genes only. A gene that is not here has not been looked at.</p>'+viewHome(); }

/* ---------- run, address, saving ---------- */
function render(){
  cur=F.ask(curText,conf,opt); lazy=[]; csvKind='rows'; csvRows=[];
  const v={home:viewHome,gene:()=>viewGene(cur),line:()=>viewLine(cur),region:()=>viewRegion(cur),change:()=>viewChange(cur),anywhere:()=>viewAnywhere(cur),choose:()=>viewChoose(cur),list:()=>viewList(cur),unknown:()=>viewUnknown(cur),many:()=>tools()+cur.parts.map(p=>p.type==='line'?viewLine(p,true):viewRegion(p,true)).join('<hr>')}[cur.type];
  const f='<footer>Mutation calls release '+esc(M.release)+' ('+esc(day(M.callsDate))+'), gene models '+esc(annot)+', assembly '+esc(M.assembly.replace('_',' ').replace(/^j/,'J'))+', seed count '+esc(day(M.stockDate))+'. Predicted from DNA sequence. Small insertions and deletions are not in the calls. Genotype every plant before you cross it. Withdrawals are booked by C. Marquez, 48 hours ahead.</footer>';
  $('#out').innerHTML=v()+f; document.title=(curText?curText.replace(/\s+/g,' ').slice(0,60)+' - ':'')+'JMP mutant finder'; window.LAST=cur;
}
function address(){ return curText?'#q='+encodeURIComponent(curText)+'&sure='+conf+(opt.bed!==undefined?'&bed='+(opt.bed?1:0):''):'#'; }
function go(text,keep){ if(!keep) opt={}; curText=text.trim(); $('#q').value=text; size(); const a=address(); if(location.hash!==a&&!(a==='#'&&!location.hash)){ history.pushState(null,'',a); } render(); window.scrollTo(0,0); }
function fromAddress(){ const h=location.hash.replace(/^#/,''), o={}; h.split('&').forEach(p=>{const i=p.indexOf('='); if(i>0){ try{o[p.slice(0,i)]=decodeURIComponent(p.slice(i+1));}catch(e){} }}); if(o.sure) setConf(o.sure); opt=o.bed===undefined?{}:{bed:o.bed==='1'}; curText=(o.q||'').trim(); $('#q').value=curText; size(); render(); }
function setConf(v){ v=parseFloat(v); if(!(v>=50)) v=v>0?50:95; if(v>99.9) v=99.9; conf=v; $('#conf').value=v; }
function size(){ const q=$('#q'); q.style.height='42px'; if(q.value.includes('\n')) q.style.height=Math.min(130,q.scrollHeight)+'px'; }
function toast(s){ const t=$('#toast'); t.textContent=s; t.style.display='block'; clearTimeout(toast.t); toast.t=setTimeout(()=>t.style.display='none',2600); }
function csvText(){
  const q=v=>{ v=v==null?'':String(v); return /[",\n\r]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v; }; const tail=[conf,curText.replace(/\s+/g,' '),M.release+' '+M.callsDate,M.annotation,M.stockDate], th=['how_sure_percent','search','calls_release','gene_models','seed_counted']; let head,rows;
  if(csvKind==='list'){ head=['asked_for','gene','copy','gene_id','knockouts_count','separate_mutations','knockout_lines','start_with','sow','might_be_lines','protein_changes','other_changes','remark',...th];
    rows=csvRows.map(({asked,x})=>{ const s=x.rows[0], b=s[0]&&s[0].plan.v==='ok'?s[0]:null; return [asked,x.grp.name,x.cp,x.g?x.g.id:'',s.length,F.events(s),s.map(r=>r.line).join(' '),b?b.line:'',b?b.plan.n:'',x.rows[1].map(r=>r.line).join(' '),x.rows[2].length,x.rows[3].length,x.g?(x.g.note?'Already dead in Jacumba: '+x.g.note:''):x.grp.comment,...tail]; }); }
  else { head=['group','line','gene','copy','gene_id','chromosome','position','change_forward_strand','coding_change','protein_change','what_it_does','why_kept_apart','note','zygosity_of_sequenced_plant','reads_with_change','reads_total','caution','M1_plant','sister_lines','seed_generation','seeds_on_hand','germination_percent','store_status','store_remark','seeds_the_store_can_release','chance_per_seed','seeds_to_sow',...th];
    rows=csvRows.map(r=>[CLASS_NAME[r.cls],r.line,r.g.grp.name,r.g.cp,r.g.id,r.g.ch,r.pos.join('+'),r.chg,r.c,r.pc,r.what,r.why,r.note,r.hom?'homozygous':'heterozygous',r.alt,r.total,r.cau.join('; '),r.l.m1,r.l.sibs.join(' '),r.l.gen,r.l.seeds,r.l.germ,r.l.status,r.l.remark,r.plan.can,r.cls===4?'':r.plan.p.toFixed(4),r.cls===4?'':r.plan.n,...tail]); }
  return '﻿'+[head,...rows].map(r=>r.map(q).join(',')).join('\r\n')+'\r\n';
}
window.csvText=csvText;
function save(){ const a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([csvText()],{type:'text/csv;charset=utf-8'})); a.download='JMP_'+(curText.replace(/[^A-Za-z0-9]+/g,'_').replace(/^_|_$/g,'').slice(0,40)||'search')+'_'+M.release+'.csv'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(()=>URL.revokeObjectURL(a.href),5000); toast('Saved '+a.download); }
function copyLink(){ const u=location.href, done=()=>toast('Link copied. It opens this search again.'), old=()=>{ const t=document.createElement('textarea'); t.value=u; document.body.appendChild(t); t.select(); let k=false; try{k=document.execCommand('copy');}catch(e){} t.remove(); k?done():toast('Copy the address from the top of the browser.'); }; if(navigator.clipboard&&navigator.clipboard.writeText) navigator.clipboard.writeText(u).then(done,old); else old(); }
function light(id){ document.querySelectorAll('tr.hl').forEach(x=>x.classList.remove('hl')); const t=document.querySelector('tr[data-r="'+id+'"]'); if(t){ t.classList.add('hl'); t.scrollIntoView({block:'center',behavior:'smooth'}); } }
document.addEventListener('click',e=>{ const a=e.target.closest('[data-q],[data-m],[data-bed],[data-all],#csv,#copy,#go,#home'); if(!a) return;
  if(a.id==='csv') save(); else if(a.id==='copy') copyLink(); else if(a.id==='go') go($('#q').value); else if(a.id==='home') go(''); else if(a.dataset.m) light(a.dataset.m); else if(a.dataset.bed){ opt={bed:a.dataset.bed==='1'}; go(curText,true); } else if(a.dataset.all){ const d=a.parentElement, t=d.previousElementSibling; t.outerHTML=lazy[+a.dataset.all](); d.remove(); } else go(a.dataset.q); });
document.addEventListener('toggle',e=>{ const d=e.target; if(d.dataset&&d.dataset.lazy&&d.open){ const b=d.lastElementChild; if(!b.innerHTML) b.innerHTML=lazy[+d.dataset.lazy](); } },true);
$('#q').addEventListener('keydown',e=>{ if(e.key==='Enter'&&!e.shiftKey){ e.preventDefault(); go($('#q').value); } });
$('#q').addEventListener('input',size);
$('#conf').addEventListener('change',e=>{ setConf(e.target.value); go(curText,true); });
$('#conf').addEventListener('keydown',e=>{ if(e.key==='Enter') e.target.blur(); });
window.addEventListener('popstate',fromAddress); window.addEventListener('hashchange',fromAddress);
fromAddress(); $('#q').focus();
})();
</script>
</body>
</html>
'''
# PAGE ends

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Build mutant_finder.html from the JMP data files.')
    ap.add_argument('--data', default='.', help='folder with the data files (default: this folder)')
    ap.add_argument('--out', default='mutant_finder.html', help='page to write')
    for o in ('calls', 'gff', 'fasta', 'groups', 'stock'): ap.add_argument('--'+o, help='use this file instead of looking in the folder')
    build(ap.parse_args())
