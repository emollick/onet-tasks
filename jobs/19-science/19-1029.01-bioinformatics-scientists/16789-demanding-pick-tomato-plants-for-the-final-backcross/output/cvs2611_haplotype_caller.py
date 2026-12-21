#!/usr/bin/env python3
"""
CVS-2611 haplotype caller: BC2F1 plants, CV-118 x LA0716, skim-GBS read counts.

    python cvs2611_haplotype_caller.py                      (files in ./inputs, results in ./output)
    python cvs2611_haplotype_caller.py --inputs DIR --output DIR

Needs numpy, scipy, pandas, openpyxl. No imputation package. Takes a few minutes. Same input, same output.

HOW A PLANT GETS ITS CALL
-------------------------
1. A read is a coin toss. In a CV-118/CV-118 stretch a read shows the donor base only by
   error (rate ERR). In a CV-118/donor stretch it shows the donor base with probability p,
   learned for each marker from the F1 libraries and the plants themselves (the recurrent base
   is favoured at most markers, so p is about 0.41, not 0.50). At under 2 reads a marker, one
   marker proves nothing: a heterozygote shows no donor read about half the time.
2. So neighbouring markers are read together. Every plant is a gamete of its BC1 mother. At each
   point the gamete carries one of the mother's two copies: the pure CV-118 copy, or the copy from
   the F1 (donor in places, CV-118 elsewhere). That is the hidden state. Between two markers it
   changes with the Haldane recombination fraction for the cM between them.
3. The mothers were never sequenced. Each is rebuilt from her ~30 offspring: where no offspring
   has donor reads she had none to give. (30 plants that all miss a donor copy by chance: 1 in 2^30.)
4. A change of state where the mother has donor is a BC2 crossover. A donor piece that ends
   because the mother's piece ended is a BC1 break. It is reported as "BC1 break", never
   as a crossover.
5. Forward-backward gives the probability of donor at every marker and at the three loci.
   P >= CALL is "donor", P <= 1-CALL is "CV-118", anything between is "not called".
   --explain PLANT CHROM prints the reads and the probability, marker by marker.

BEFORE CALLING
--------------
 a. Markers failing the parent and F1 controls are dropped (drop_markers).
 b. Each library is matched to the January KASP calls, and mislabelled ones are reassigned (match_samples).
 c. Marker order is tested against the plants' own inheritance. Blocks in the wrong place or
    the wrong way round are moved (repair_order).
"""
import argparse, gzip, os, sys
import numpy as np, pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.stats import beta, poisson
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# ------------------------------------------------------------------ settings
ERR = 0.003          # donor reads seen in CV-118 stretches run at 0.2%. 0.3% is used, to be safe
CALL = 0.95          # probability needed to make a call
MIN_DEPTH = 0.4      # reads per marker. The contract minimum, below which a plant is not called
MOVE_LOD = 10        # log10 likelihood gain needed before a block of markers is moved
N_SIM = 5            # simulated copies of the whole population for the accuracy test
SEED = 2611
LOCI = {             # plan rev. 4, section 2. chrom, v3 bp
    'Sol9': ('chr09', 54073540), 'Pale': ('chr09', 56796393),
    'qSol2_L': ('chr02', 47149261), 'qSol2_peak': ('chr02', 48261737), 'qSol2_R': ('chr02', 49477700)}
F2_BREAKS, F2_GAMETES = 7, 256          # plan rev. 4: Sol9 to pale shoulder
BENCH = 384

LN10 = np.log(10)
def haldane(cm): return 0.5 * (1 - np.exp(-2 * np.maximum(cm, 0.01) / 100))


# ------------------------------------------------------------------ input
def load(d):
    f = os.path.join(d, 'CVS-2611_gbs.vcf.gz')
    chrlen = {}
    with gzip.open(f, 'rt') as h:
        n = 0
        for line in h:
            if not line.startswith('##'): break
            n += 1
            if line.startswith('##contig'):
                a = line.split('ID=')[1].split(',')[0]; chrlen[a] = int(line.split('length=')[1].split('>')[0])
    v = pd.read_csv(f, sep='\t', skiprows=n)
    libs = list(v.columns[9:])
    ref = np.zeros((len(v), len(libs)), int); alt = ref.copy()
    for j, l in enumerate(libs):
        ad = v[l].str.split(':').str[1].str.split(',')
        ref[:, j] = ad.str[0].astype(int); alt[:, j] = ad.str[1].astype(int)
    gt = np.array([v[l].str.split(':').str[0].values for l in libs]).T
    m = pd.read_csv(os.path.join(d, 'CV118_v3_marker_map.csv'))
    assert (m.marker.values == v.ID.values).all(), 'map and VCF list different markers'
    m['ref'], m['alt'] = v.REF.values, v.ALT.values
    plate = pd.read_excel(os.path.join(d, 'CVS-2611_plate_layout.xlsx'), sheet_name='Library list').set_index('library_id').loc[libs]
    k = pd.read_csv(os.path.join(d, 'CVS_kasp_panel_jan2026.csv'), index_col=0)
    log = pd.read_excel(os.path.join(d, 'GH3_BC2F1_plant_log.xlsx'), header=3).set_index('plant_id')
    k = k.loc[log.index]
    refb = m.set_index('marker').ref
    kasp = pd.DataFrame({c: [np.nan if x == '?' else float(sum(b != refb[c] for b in x.split(':'))) for x in k[c]] for c in k}, index=k.index)
    return dict(m=m, ref=ref, alt=alt, gt=gt, libs=libs, plate=plate, kasp=kasp, log=log, chrlen=chrlen)


# ------------------------------------------------------------------ likelihoods and HMM
def read_lik(ref, alt, p):
    """log P(reads) if CV-118/CV-118, and if CV-118/donor."""
    return (ref * np.log(1 - ERR) + alt * np.log(ERR),
            ref * np.log(1 - p)[:, None] + alt * np.log(p)[:, None])

def forward_backward(l0, l1, rf, backward=True):
    """Two-state HMM, many plants at once. l0, l1: markers x plants log-likelihoods. Returns P(state 1), log-likelihood."""
    l = np.stack([l0, l1], -1); top = l.max(-1, keepdims=True); l = np.exp(l - top); ll = top.sum()
    n = len(l); f = np.empty_like(l); x = l[0] * 0.5
    for i in range(n):
        if i: x = (f[i-1] * (1 - rf[i-1]) + f[i-1][:, ::-1] * rf[i-1]) * l[i]
        s = x.sum(-1, keepdims=True); ll += np.log(s).sum(); f[i] = x / s
    if not backward: return None, ll
    b = np.ones_like(l)
    for i in range(n - 2, -1, -1):
        y = l[i+1] * b[i+1]; x = y * (1 - rf[i]) + y[:, ::-1] * rf[i]; b[i] = x / x.sum(-1, keepdims=True)
    g = f * b
    return (g / g.sum(-1, keepdims=True))[..., 1], ll

def viterbi(l0, l1, rf):
    """Most likely state path. l0, l1: markers x plants. Returns 0/1 path, markers x plants."""
    n, k = l0.shape; s = np.stack([l0[0], l1[0]]); back = np.zeros((n, 2, k), int); ar = np.arange(k)
    for i in range(1, n):
        st, sw = np.log(1 - rf[i-1]), np.log(rf[i-1])
        a0 = np.stack([s[0] + st, s[1] + sw]); a1 = np.stack([s[0] + sw, s[1] + st])
        back[i, 0], back[i, 1] = a0.argmax(0), a1.argmax(0)
        s = np.stack([a0.max(0) + l0[i], a1.max(0) + l1[i]])
    path = np.empty((n, k), int); path[-1] = s.argmax(0)
    for i in range(n - 1, 0, -1): path[i-1] = back[i, path[i], ar]
    return path

def mother_path(l0, l1, rf):
    """Where the BC1 mother carried donor, from all her offspring pooled: no plant has donor
    reads, against a half chance for each plant."""
    return viterbi(l0.sum(1, keepdims=True), (np.logaddexp(l0, l1) - np.log(2)).sum(1, keepdims=True), rf)[:, 0]

def call_chrom(l0, l1, cm, fam, full=False):
    """Mother-aware HMM on one chromosome. log10 likelihood, or (with full) mothers, P(gamete copy), P(donor), path."""
    rf = haldane(np.abs(np.diff(cm))); ll = 0
    M, H, V = np.zeros((len(cm), 6), int), np.zeros(l0.shape), np.zeros(l0.shape, int)
    for k, f in enumerate('ABCDEF'):
        q = np.where(fam == f)[0]
        mp = mother_path(l0[:, q], l1[:, q], rf); sw = np.abs(np.diff(mp))
        e1 = np.where(mp[:, None] == 1, l1[:, q], l0[:, q])
        h, part = forward_backward(l0[:, q], e1, rf, full)
        ll += part + (sw * np.log(rf) + (1 - sw) * np.log(1 - rf)).sum()
        if full: M[:, k], H[:, q], V[:, q] = mp, h, viterbi(l0[:, q], e1, rf)
    if not full: return ll / LN10
    mx = M[:, ['ABCDEF'.index(f) for f in fam]]
    return M, H, H * mx, V


# ------------------------------------------------------------------ step a, b: markers and samples
def drop_markers(D):
    """Marker filter. Rules need no plant calls, except the second half of rule 3."""
    ref, alt, s = D['ref'], D['alt'], D['plate']['sample'].values
    dep = ref + alt; col = lambda t: [j for j in range(len(s)) if s[j].startswith(t)]
    cv, la, f1 = col('CV-118'), col('LA0716'), col('F1')
    c_alt, c_dep = alt[:, cv].sum(1), dep[:, cv].sum(1); l_dep, l_ref = dep[:, la].sum(1), ref[:, la].sum(1)
    f_alt, f_dep = alt[:, f1].sum(1), dep[:, f1].sum(1)
    why = np.array([''] * len(ref), object)
    r1 = (c_alt >= 3) & (c_alt / np.maximum(c_dep, 1) > 0.05)
    why[r1] = [f'CV-118 control carries the donor base ({a} of {d} reads); reads from a second copy of the site, or site not fixed' for a, d in zip(c_alt[r1], c_dep[r1])]
    r2 = (why == '') & (l_ref >= 3) & (l_ref / np.maximum(l_dep, 1) > 0.15)
    why[r2] = 'LA0716 control carries the CV-118 base'
    suspect = (why == '') & (f_alt / np.maximum(f_dep, 1) < 0.15)     # settled in drop_null()
    D.update(f_alt=f_alt, f_dep=f_dep, l_dep=l_dep, c_dep=c_dep, why=why, suspect=suspect)

def drop_null(D, donor):
    """Rule 3. Donor base missing from heterozygotes: F1 libraries plus the plants that the
    markers on both sides call donor. Such a marker reads as CV-118 in every plant."""
    a = D['f_alt'] + (D['alt'][:, D['use_bc']] * donor).sum(1)
    n = D['f_dep'] + ((D['ref'] + D['alt'])[:, D['use_bc']] * donor).sum(1)
    null = D['suspect'] & (a / np.maximum(n, 1) < 0.08)
    for i in np.where(null)[0]:
        D['why'][i] = (f'donor base missing in heterozygotes: {D["f_alt"][i]} of {D["f_dep"][i]} reads in the F1, {a[i]} of {n[i]} in F1 plus '
                       f'donor-carrying plants; LA0716 depth {D["l_dep"][i]} vs CV-118 {D["c_dep"][i]}. Reads as CV-118 in every plant')

def match_samples(D):
    """Compare each library with every plant's January KASP calls (38 markers, separate leaf
    tissue, different lab). Reads within 6 good markers of each KASP site are pooled."""
    m, K = D['m'], D['kasp']; good = (D['why'] == '') & ~D['suspect']; p0 = 0.41
    n = len(D['libs']); S = np.zeros((n, len(K)))
    for c in K:
        i = int(np.where(m.marker == c)[0][0]); near = np.where(good & (m.chrom == m.chrom[i]))[0]
        near = near[np.argsort(np.abs(near - i))[:13]]
        r, a = D['ref'][near].sum(0), D['alt'][near].sum(0)
        d = (a * np.log(p0) + r * np.log(1 - p0)) - (a * np.log(ERR) + r * np.log(1 - ERR))
        d = np.clip(d, -2 * LN10, 2 * LN10); lik1 = -np.logaddexp(0, -d); lik0 = -np.logaddexp(0, d)
        g = K[c].values
        S += np.where(g == 1, lik1[:, None], np.where(g == 0, lik0[:, None], 0))
    S /= LN10
    lab = D['plate']['sample'].values; bc = np.array([j for j in range(n) if lab[j] in K.index]); dep = (D['ref'] + D['alt']).mean(0)
    strong = np.array([j for j in bc if dep[j] >= MIN_DEPTH])
    _, pick = linear_sum_assignment(-S[strong][:, [K.index.get_loc(lab[j]) for j in strong]])
    new = lab.copy(); rows = []
    for j, q in zip(strong, pick):
        own, got = lab[j], lab[strong[q]]
        so, sg = S[j, K.index.get_loc(own)], S[j, K.index.get_loc(got)]
        if got != own and sg - so > 3: new[j] = got
        rows.append((D['libs'][j], own, new[j], round(so, 1), round(sg, 1)))
    D['id_table'] = pd.DataFrame(rows, columns=['library', 'plate layout says', 'plant by KASP match', 'log10 fit, layout plant', 'log10 fit, matched plant'])
    D['plant'], D['bc'], D['depth'] = new, bc, dep


# ------------------------------------------------------------------ step c: marker order
def interval_break(D, order, cm, p):
    """For each interval, recombinants seen among plants vs expected from the map (Poisson p-value)."""
    L0, L1 = read_lik(D['ref'][np.ix_(order, D['use_bc'])], D['alt'][np.ix_(order, D['use_bc'])], p[order])
    M, H, P, V = call_chrom(L0, L1, cm, D['fam'], True); rf = haldane(np.abs(np.diff(cm)))
    seen = np.abs(np.diff(V, axis=0)).sum(1) + np.abs(np.diff(M, axis=0)).sum(1) * 2   # a mother's switch is rarer evidence
    return poisson.sf(seen - 1, rf * (V.shape[1] + 12)), seen

def chain_cm(order, cm0, v3next):
    """Temporary cM for a trial order: v3 spacing inside blocks, 0.3 cM at each join."""
    c = [cm0[order[0]]]
    for a, b in zip(order[:-1], order[1:]):
        c.append(c[-1] + (abs(cm0[b] - cm0[a]) if v3next.get(a) == b or v3next.get(b) == a else 0.3))
    return np.array(c)

def repair_order(D, p):
    """Find blocks that the plants say are elsewhere. Breakpoints are intervals with more recombinants than the
    map explains (P < 0.01, a loose screen: the likelihood decides, not the screen). Every segment between two breakpoints on a chromosome is tried
    reversed in place, and cut out and put at the best place in the genome, either way round. The change
    with the largest likelihood gain is kept if it beats MOVE_LOD, and the search repeats."""
    m = D['m']; good = D['why'] == ''; cm0 = m.cM.values; ids = m.marker.values
    order = {c: [i for i in np.where(m.chrom == c)[0] if good[i]] for c in D['chrlen']}
    nxt = {a: b for o in order.values() for a, b in zip(o[:-1], o[1:])}
    L = read_lik(D['ref'][:, D['use_bc']], D['alt'][:, D['use_bc']], p)
    fit = lambda o: call_chrom(L[0][o], L[1][o], chain_cm(o, cm0, nxt), D['fam'])
    score = {c: fit(o) for c, o in order.items()}; moves = []
    while True:
        best = (MOVE_LOD, None)
        for c, o in order.items():
            pv, seen = interval_break(D, o, chain_cm(o, cm0, nxt), p)
            br = [int(i) + 1 for i in np.where(pv < 0.01)[0]]
            for x in range(len(br)):
                for y in range(x + 1, len(br)):
                    a, b = br[x], br[y]; seg = o[a:b]; rest = o[:a] + o[b:]
                    if len(seg) < 3: continue
                    gain = fit(o[:a] + seg[::-1] + o[b:]) - score[c]
                    if gain > best[0]: best = (gain, {c: o[:a] + seg[::-1] + o[b:]}, seg, 'reversed in place', c)
                    # quick screen of every other location using the block as one super-marker
                    s0, s1 = L[0][seg].sum(0), L[1][seg].sum(0); cand = []
                    for c2, o2 in order.items():
                        t = rest if c2 == c else o2
                        _, _, P, _ = call_chrom(L[0][t], L[1][t], chain_cm(t, cm0, nxt), D['fam'], True); P = np.clip(P, .001, .999)
                        sc = np.logaddexp(np.log(P) + s1, np.log(1 - P) + s0).sum(1)
                        cand += [(sc[i], c2, i) for i in np.argsort(-sc)[:2]]
                    for _, c2, i in sorted(cand, reverse=True)[:2]:
                        t = rest if c2 == c else order[c2]
                        for at in (i, i + 1):
                            for sg, way in ((seg, 'same direction'), (seg[::-1], 'reversed')):
                                new = t[:at] + sg + t[at:]
                                g = fit(new) - score[c] if c2 == c else fit(new) + fit(rest) - score[c] - score[c2]
                                if g > best[0]:
                                    best = (g, {c: new} if c2 == c else {c: rest, c2: new}, seg, f'moved to {c2}, {way}', c)
        if best[1] is None: break
        gain, change, seg, what, c = best
        order.update(change)
        for k in change: score[k] = fit(order[k])
        tgt = [k for k in change if seg[0] in change[k]][0]; o = order[tgt]; i = min(o.index(seg[0]), o.index(seg[-1])); j = i + len(seg) - 1
        moves.append(dict(chrom=c, seg=sorted(seg), what=what, lod=gain, left=ids[o[i-1]] if i else None, right=ids[o[j+1]] if j + 1 < len(o) else None, target=tgt))
    return order, moves

def corrected_map(D, moves):
    """Corrected positions. A block's edges are taken halfway to the next good marker on v3. The cM
    rule is Cuesta Verde's own: straight line between framework markers, now in the corrected order."""
    m = D['m']; pos = m.pos_bp.values.astype(float).copy(); chrom = m.chrom.values.copy(); clen = dict(D['chrlen'])
    good = D['why'] == ''; loc = {k: [c, float(b)] for k, (c, b) in LOCI.items()}; piece = []
    for mv in moves:
        c = mv['chrom']; seg = mv['seg']; g = np.where(good & (m.chrom == c))[0]
        a, b = m.pos_bp[seg[0]], m.pos_bp[seg[-1]]
        lo = (m.pos_bp[g[g < seg[0]][-1]] + a) / 2; hi = (m.pos_bp[g[g > seg[-1]][0]] + b) / 2
        mv['edge'] = (lo, hi)
        inb = lambda ch, x: ch == c and lo < x < hi
        mark = np.where((m.chrom.values == c) & (m.pos_bp.values > lo) & (m.pos_bp.values < hi))[0]
        mv['all'] = mark
        if mv['what'] == 'reversed in place':
            pos[mark] = lo + hi - pos[mark]
            for k in loc:
                if inb(*LOCI[k]): loc[k][1] = lo + hi - loc[k][1]
            piece.append((c, lo, hi, c, lo, hi, -1))
        else:
            size = hi - lo; t = mv['target']; after = pos[m.marker.values == mv['left']][0]; before = pos[m.marker.values == mv['right']][0]
            at = (after + before) / 2                                # middle of the gap it goes into
            x = (chrom == t) & (pos > at); pos[x] += size; clen[t] += size
            rev = -1 if mv['what'].endswith('reversed') else 1
            y = (chrom == c) & (pos > hi); y[mark] = False
            pos[mark] = at + (pos[mark] - lo if rev == 1 else hi - pos[mark]); chrom[mark] = t
            pos[y] -= size; clen[c] -= size; mv['at'] = at
    cm = np.zeros(len(m)); loc_cm = {}
    fr = m.source.values == 'framework'
    for c in clen:
        f = np.where(fr & (chrom == c))[0]; f = f[np.argsort(pos[f])]
        xp, yp = pos[f], m.cM.values[f]
        line = lambda x: np.interp(x, xp, yp)
        touched = any(c in (mv['chrom'], mv['target']) for mv in moves)
        k = np.where(chrom == c)[0]; inside = (pos[k] >= xp[0]) & (pos[k] <= xp[-1])
        cm[k] = np.where(inside & touched, line(pos[k]), m.cM.values[k])      # other chromosomes and the ends: cM as supplied
        for q in loc:
            if loc[q][0] == c: loc_cm[q] = float(line(np.array([loc[q][1]]))[0])
    D.update(c_chrom=chrom, c_pos=pos, c_cm=cm, c_len=clen, loc={k: (loc[k][0], loc[k][1], loc_cm[k]) for k in loc})


# ------------------------------------------------------------------ calling
def call_all(D, p, ref=None, alt=None):
    """Final calls, corrected order. Loci go in as markers with no reads."""
    ref = D['ref'][:, D['use_bc']] if ref is None else ref; alt = D['alt'][:, D['use_bc']] if alt is None else alt
    out = {}
    for c in D['c_len']:
        i = np.where((D['c_chrom'] == c) & (D['why'] == ''))[0]; i = i[np.argsort(D['c_pos'][i])]
        loc = [k for k in D['loc'] if D['loc'][k][0] == c]
        pos = np.r_[D['c_pos'][i], [D['loc'][k][1] for k in loc]]; cm = np.r_[D['c_cm'][i], [D['loc'][k][2] for k in loc]]
        idx = np.r_[i, -1 - np.arange(len(loc))]; o = np.argsort(pos, kind='stable'); pos, cm, idx = pos[o], cm[o], idx[o].astype(int)
        z = np.zeros((len(loc), ref.shape[1]))
        l0, l1 = read_lik(ref[i], alt[i], p[i]); l0, l1 = np.vstack([l0, z])[o], np.vstack([l1, z])[o]
        M, H, P, V = call_chrom(l0, l1, cm, D['fam'], True)
        out[c] = dict(idx=idx, pos=pos, cm=cm, M=M, H=H, P=P, V=V, mk=idx >= 0, loci={k: int(np.where(idx == -1 - n)[0][0]) for n, k in enumerate(loc)})
    return out

def learn_p(D, donor):
    """Donor-read rate per marker from F1 reads plus reads of plants called donor there, shrunk to 0.4."""
    a = D['alt'][:, D['use_bc']]; n = a + D['ref'][:, D['use_bc']]
    return np.clip(((donor * a).sum(1) + D['f_alt'] + 4) / ((donor * n).sum(1) + D['f_dep'] + 10), .1, .85)

def donor_matrix(D, calls):
    """P(donor) for every marker, including dropped ones (taken from the good markers around them)."""
    G = np.zeros((len(D['m']), len(D['use_bc'])))
    for c, r in calls.items():
        k = np.where(D['c_chrom'] == c)[0]; mk = np.where(r['mk'])[0]
        j = np.clip(np.searchsorted(r['pos'][mk], D['c_pos'][k]), 0, len(mk) - 1); i = np.clip(j - 1, 0, None)
        near = np.minimum(r['P'][mk[i]], r['P'][mk[j]]); near[np.isin(k, r['idx'][mk])] = 0; G[k] = near
        G[r['idx'][mk]] = r['P'][mk]
    return G

def recurrent(D, calls):
    """Recurrent genome %: bp, heterozygous counts half, from P(donor). Interval between two markers: mean of the two."""
    het = 0
    for c, r in calls.items():
        e = np.r_[0, (r['pos'][1:] + r['pos'][:-1]) / 2, D['c_len'][c]]; het = het + np.diff(e) @ r['P']
    return 100 - 50 * het / sum(D['c_len'].values())

def edges(r, h, i, mo=None):
    """The interval a change of state between positions i and i+1 falls in: from the last marker before it to
    the first marker after it at which the state has P >= CALL. With mo (the mother's path) the walk stops
    at the first marker where the mother had no donor: the plant is certainly CV-118 from there on, so a donor piece ends there."""
    n = len(r['pos']); mk, V, H = r['mk'], r['V'][:, h], r['H'][:, h]; s = V[i]
    sure = lambda k, st: mk[k] and (H[k] if st else 1 - H[k]) >= CALL
    stop = lambda k: mo is not None and mk[k] and mo[k] == 0
    a, b = i, i + 1
    while a > 0 and V[a-1] == s and not sure(a, s) and not stop(a): a -= 1
    while b < n - 1 and V[b+1] == 1 - s and not sure(b, 1 - s) and not stop(b): b += 1
    while a > 0 and not mk[a]: a -= 1
    while b < n - 1 and not mk[b]: b += 1
    return a, b

def to_v3(D, c, x0, x1):
    """A stretch of the corrected map written as v3 coordinates. One stretch can be several pieces on v3."""
    parts = [(c, x0, x1)]
    for mv in reversed(D['moves']):
        lo, hi = mv['edge']; size = hi - lo; out = []
        for q, a, b in parts:
            if mv['what'] == 'reversed in place':
                if q != mv['chrom'] or b <= lo or a >= hi: out.append((q, a, b)); continue
                if a < lo: out.append((q, a, lo))
                u, w = max(a, lo), min(b, hi); out.append((q, lo + hi - w, lo + hi - u))
                if b > hi: out.append((q, hi, b))
            elif q == mv['target']:
                at = mv['at']
                if b <= at: out.append((q, a, b)); continue
                if a < at: out.append((q, a, at))
                u, w = max(a, at), min(b, at + size)
                if w > u: out.append((mv['chrom'], lo + u - at, lo + w - at) if mv['what'].endswith('same direction') else (mv['chrom'], hi - (w - at), hi - (u - at)))
                if b > at + size: out.append((q, max(a, at + size) - size, b - size))
            elif q == mv['chrom']:
                if b <= lo: out.append((q, a, b))
                elif a >= lo: out.append((q, a + size, b + size))
                else: out += [(q, a, lo), (q, hi, b + size)]
            else: out.append((q, a, b))
        parts = out
    parts = sorted(parts, key=lambda t: (t[0] != c, t[0], t[1])); join = []
    for q, a, b in parts:                               # stretches that touch on v3 are written as one
        if join and join[-1][0] == q and abs(a - join[-1][2]) < 2: join[-1][2] = b
        else: join.append([q, a, b])
    return '; '.join(f'{q}:{max(1, round(a)):,}-{round(b):,}' for q, a, b in join)

def tables(D, calls):
    """Donor segments and BC2 crossovers for every called plant."""
    m = D['m']; name = m.marker.values; v3 = m.pos_bp.values; seg, xo = [], []
    for c, r in calls.items():
        mk = np.where(r['mk'])[0]; n = len(r['pos']); mark = lambda k: r['idx'][k]
        for h, pl in enumerate(D['plants']):
            mo = r['M'][:, 'ABCDEF'.index(D['fam'][h])]; V = r['V'][:, h]; don = V * mo
            for i in np.where(np.diff(V) != 0)[0]:
                a, b = edges(r, h, i); note = ''
                if mo[i] == 0 or mo[i+1] == 0 or (mo[a:b+1] == 0).any():      # cannot be placed inside the stretch where the mother had no donor
                    L = [k for k in mk if k <= i and mo[k]]; R = [k for k in mk if k > i and mo[k]]
                    if mo[i] == 0 or mo[i+1] == 0: a, b = max(L, default=mk[0]), min(R, default=mk[-1])
                    note = 'Runs across a stretch where the mother had no donor, so it cannot be placed more closely'
                conf = min(max(r['H'][a, h], 1 - r['H'][a, h]), max(r['H'][b, h], 1 - r['H'][b, h])); A, B = mark(a), mark(b)
                if conf < CALL: note = (note + '. ' if note else '') + 'Weak: few reads on one side'
                xo.append([pl, 'BC1-' + D['fam'][h], c, name[A], int(v3[A]), name[B], int(v3[B]), r['cm'][a], r['cm'][b], r['cm'][b] - r['cm'][a],
                           'CV-118 to donor' if V[i+1] else 'donor to CV-118', conf, note])
            d = np.diff(np.r_[0, don, 0])
            for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0] - 1):
                k = [x for x in mk if a <= x <= b]
                if not k: continue
                def end(i, out, inn):
                    if i < 0 or i >= n - 1: return 'chromosome end', None
                    if V[i] != V[i+1] and mo[i] and mo[i+1]: e = edges(r, h, i, mo); return 'BC2 crossover', e[out]
                    return 'BC1 break', (max(x for x in mk if x <= i) if out == 0 else min(x for x in mk if x > i))
                le, lo = end(a - 1, 0, 1); re_, ro = end(b, 1, 0)
                p0 = 0.0 if lo is None else (r['pos'][a-1] + r['pos'][a]) / 2; p1 = float(D['c_len'][c]) if ro is None else (r['pos'][b] + r['pos'][b+1]) / 2
                q = float(r['P'][k, h].mean())
                seg.append([pl, 'BC1-' + D['fam'][h], c, to_v3(D, c, p0, p1), (p1 - p0) / 1e6,
                            '' if lo is None else name[mark(lo)], name[mark(k[0])], r['cm'][k[0]], le,
                            name[mark(k[-1])], '' if ro is None else name[mark(ro)], r['cm'][k[-1]], re_, len(k), q,
                            ', '.join(x for x in [t for t, u in (('Sol9', 'Sol9'), ('Pale shoulder', 'Pale'), ('qSol2 peak', 'qSol2_peak')) if u in r['loci'] and a <= r['loci'][u] <= b])])
    seg = pd.DataFrame(seg, columns=['Plant', 'BC1 mother', 'Chrom', 'Donor piece, v3 bp', 'Length Mb', 'Last CV-118 marker before', 'First donor marker', 'cM at first', 'Left end is',
                                     'Last donor marker', 'First CV-118 marker after', 'cM at last', 'Right end is', 'Markers', 'Mean P(donor)', 'Contains'])
    xo = pd.DataFrame(xo, columns=['Plant', 'BC1 mother', 'Chrom', 'Marker before', 'v3 bp before', 'Marker after', 'v3 bp after', 'cM before', 'cM after', 'Width cM', 'Change', 'P (weaker side)', 'Note'])
    return seg, xo

def word(p): return 'Donor' if p >= CALL else ('CV-118' if p <= 1 - CALL else 'not called')


# ------------------------------------------------------------------ accuracy
def accuracy(D, calls, p):
    """(1) KASP: other tissue, other lab, other chemistry. (2) simulation: plants of known make-up, same markers, same depths."""
    m, res = D['m'], []; K = D['kasp']; G = donor_matrix(D, calls)
    lab = {pl: j for pl, j in zip(D['plants'], D['use_bc'])}; rows = []
    # the GBS reads of the KASP marker itself are left out, so the call rests on the markers around it
    p2 = p.copy(); hold = np.where(m.marker.isin(K.columns))[0]
    r, a = D['ref'][:, D['use_bc']].copy(), D['alt'][:, D['use_bc']].copy(); r[hold] = 0; a[hold] = 0
    Gh = donor_matrix(D, call_all(D, p2, r, a))
    for c in K:
        i = int(np.where(m.marker == c)[0][0])
        for h, pl in enumerate(D['plants']):
            t = K.at[pl, c]
            if np.isnan(t): continue
            g = D['gt'][i, D['use_bc'][h]]
            rows.append(dict(plant=pl, marker=c, kasp=int(t), P=Gh[i, h], Pall=G[i, h], raw=-1 if g == './.' else (0 if g == '0/0' else (1 if g == '0/1' else 2)), lib=D['libs'][D['use_bc'][h]]))
    kt = pd.DataFrame(rows); kt['call'] = np.where(kt.P >= CALL, 1, np.where(kt.P <= 1 - CALL, 0, -1))
    # simulation
    rng = np.random.default_rng(SEED); dep = (D['ref'] + D['alt'])[:, D['use_bc']]; nb = dep.shape[1]; sim = []; bp = []; rgerr = []
    for rep in range(N_SIM):
        T = np.zeros((len(m), nb)); truth = {}
        for c, q in calls.items():
            rf = haldane(np.diff(q['cm'])); n = len(q['cm'])
            def gam(k, rf): return (np.cumsum(np.vstack([rng.integers(0, 2, (1, k)), rng.random((n - 1, k)) < rf[:, None]]), 0) % 2).astype(int)
            mo = gam(6, rf)
            g = gam(nb, rf)
            if 'Sol9' in q['loci']:          # everything was selected on Sol9
                s = q['loci']['Sol9']; mo[:, mo[s] == 0] ^= 1; g[:, g[s] == 0] ^= 1
            t = g * mo[:, ['ABCDEF'.index(f) for f in D['fam']]]; truth[c] = (t, g, mo)
            k = q['idx'][q['mk']]; T[k] = t[q['mk']]
        pr = np.where(T == 1, p[:, None], ERR); a = rng.binomial(dep, pr); r = dep - a
        cs = call_all(D, p, r, a)
        tr = {c: dict(calls[c], P=truth[c][0].astype(float)) for c in calls}
        rgerr += list(recurrent(D, cs) - recurrent(D, tr))
        for c, q in cs.items():
            for nm, k in q['loci'].items(): sim += [(nm, int(truth[c][0][k, h]), q['P'][k, h]) for h in range(nb)]
            k = q['mk']; sim += [('all markers', x, y) for x, y in zip(truth[c][0][k].ravel(), q['P'][k].ravel())]
            t, g, mo = truth[c]
            for h in range(nb):
                f = 'ABCDEF'.index(D['fam'][h]); inf = (mo[:, f] == 1); inf2 = inf[:-1] & inf[1:]
                cand = [edges(q, h, i) for i in np.where((np.diff(q['V'][:, h]) != 0) & (q['M'][1:, f] * q['M'][:-1, f] == 1))[0]]; tx = np.where((np.diff(g[:, h]) != 0) & inf2)[0]
                bp.append((len(tx), sum(any(x <= i < y for x, y in cand) for i in tx), len(cand), sum(any(x <= i < y for i in tx) for x, y in cand)))
    sim = pd.DataFrame(sim, columns=['what', 'truth', 'P'])
    return kt, sim, np.array(bp).sum(0), np.array(rgerr)



# ------------------------------------------------------------------ plants, picks, BC3
def plant_table(D, calls, seg, xo):
    log, K = D['log'], D['kasp']; rg = dict(zip(D['plants'], recurrent(D, calls))); lib = {D['plant'][j]: j for j in D['bc']}
    h = {q: n for n, q in enumerate(D['plants'])}; w9, w2 = calls['chr09'], calls['chr02']; rows = []
    base = lambda x: {0: 'CV-118', 1: 'Donor', 2: 'Donor, both copies'}.get(x, 'no call')
    ns, nx = seg.Plant.value_counts(), xo.Plant.value_counts()
    for q in log.index:
        j = lib[q]; l = log.loc[q]; tp, fs = l.test_pollinations, l.fruit_set
        note = '' if pd.isna(l.notes) else str(l.notes)
        if 'dead' in note: cross = 'No: ' + note
        elif tp == 0: cross = 'No: no fruit yet, no pollinations (' + note + ')'
        elif fs / tp < 0.3: cross = f'No: {fs} fruit from {tp} pollinations ({note})'
        else: cross = 'Yes'
        r = {'Plant': q, 'BC1 mother': 'BC1-' + q[3], 'Bench': l.bench, 'Library': D['libs'][j], 'Reads per marker': round(D['depth'][j], 2)}
        if q in h:
            i = h[q]; P9 = lambda k: w9['P'][w9['loci'][k], i]; P2 = lambda k: w2['P'][w2['loci'][k], i]
            x, y = w2['loci']['qSol2_L'], w2['loci']['qSol2_R']; don = (w2['V'][x:y+1, i] * w2['M'][x:y+1, 'ABCDEF'.index(q[3])])
            c = [word(P2(k)) for k in ('qSol2_L', 'qSol2_peak', 'qSol2_R')]
            if c == ['Donor'] * 3 and don.all(): qs = 'Donor, whole interval'
            elif c == ['CV-118'] * 3 and not don.any(): qs = 'CV-118'
            elif c[1] == 'Donor': qs = 'Donor, part: peak in'
            elif c[1] == 'CV-118' and 'Donor' in c: qs = 'Donor, part: peak out'
            elif c[1] == 'CV-118' and don.any() == False: qs = 'CV-118'
            else: qs = 'not called'
            s9 = seg[(seg.Plant == q) & seg.Contains.str.contains('Sol9')]
            r.update({'Sol9': word(P9('Sol9')), 'Pale shoulder': word(P9('Pale')), 'qSol2': qs, 'Recurrent genome %': round(rg[q], 1), '88% or better': 'Yes' if rg[q] >= 88 else 'No',
                      'Can be crossed (plant log)': cross, 'Donor pieces': int(ns.get(q, 0)), 'BC2 crossovers': int(nx.get(q, 0)),
                      'Donor piece around Sol9, v3 bp': s9.iloc[0, 3] if len(s9) else '', 'Length of that piece, Mb': round(s9.iloc[0, 4], 2) if len(s9) else None,
                      'P(donor) Sol9': P9('Sol9'), 'P(donor) pale shoulder': P9('Pale'), 'P(donor) qSol2 left end': P2('qSol2_L'), 'P(donor) qSol2 peak': P2('qSol2_peak'), 'P(donor) qSol2 right end': P2('qSol2_R')})
        else:
            r.update({k: 'NOT CALLED' for k in ('Sol9', 'Pale shoulder', 'qSol2')}); r.update({'88% or better': '', 'Can be crossed (plant log)': cross})
        r.update({'KASP Jan: Sol9 (TM09_54066326)': base(K.at[q, 'TM09_54066326']), 'KASP Jan: TM02_48349424': base(K.at[q, 'TM02_48349424']), 'KASP Jan: TM02_48689673': base(K.at[q, 'TM02_48689673']), 'Plant log note': note})
        rows.append(r)
    return pd.DataFrame(rows)

def choose(T, n=6, per_mother=2, need_q=3):
    """Edward's rules in his order. Sol9 donor, pale shoulder gone, can be crossed: no exceptions. Then as many
    plants as allowed, at least three with the whole qSol2 interval, no more than two per mother. Among the sets that
    satisfy all that, the one with the highest mean recurrent genome. Rule 5 (88%) is last, so it is the one that gives."""
    from itertools import combinations
    ok = T[(T['Sol9'] == 'Donor') & (T['Pale shoulder'] == 'CV-118') & (T['Can be crossed (plant log)'] == 'Yes')]
    v = [(q, m, w == 'Donor, whole interval', g) for q, m, w, g in zip(ok.Plant, ok['BC1 mother'], ok.qSol2, ok['Recurrent genome %'])]
    for size in range(n, 0, -1):
        # within a mother only the best few of each qSol2 class can ever be in the best set
        keep = [x for x in v if sum(1 for y in v if y[1] == x[1] and y[2] == x[2] and y[3] > x[3]) < per_mother]
        good = [c for c in combinations(keep, size) if all(sum(y[1] == x[1] for y in c) <= per_mother for x in c) and sum(x[2] for x in c) >= min(need_q, size)]
        if good: return [x[0] for x in sorted(max(good, key=lambda c: sum(x[3] for x in c)), key=lambda x: (-x[2], -x[3]))]
    return []

def decisions(T, picks):
    out = []; full = {m: sum(T.loc[T.Plant.isin(picks), 'BC1 mother'] == m) for m in T['BC1 mother'].unique()}
    for _, r in T.iterrows():
        if r.Plant in picks: out.append(f'PICK {picks.index(r.Plant) + 1}'); continue
        w = []
        if r.Sol9 == 'NOT CALLED': w.append('too few reads to call')
        if r['Pale shoulder'] == 'Donor': w.append('carries pale shoulder')
        if r['Pale shoulder'] == 'not called': w.append('pale shoulder not called')
        if r['Can be crossed (plant log)'] != 'Yes': w.append('cannot be crossed')
        if r['Pale shoulder'] == 'CV-118' and full[r['BC1 mother']] >= 2: w.append(f'two plants already picked from {r["BC1 mother"]}')
        if r['88% or better'] == 'No': w.append('below 88%')
        out.append('No: ' + '; '.join(w))
    return out

def seedlings(q, conf=.95): return int(np.ceil(np.log(1 - conf) / np.log(1 - q)))

def bc3(D, T, calls, rows):
    """Seedlings needed for a 95% chance of at least one that keeps Sol9, keeps qSol2 if the mother has it, and is clear of pale shoulder."""
    r = calls['chr09']; a, b = r['loci']['Sol9'], r['loci']['Pale']; inf = r['M'][a] * r['M'][b]
    sel = np.array([inf['ABCDEF'.index(f)] == 1 for f in D['fam']]); k, n = int((r['V'][a] != r['V'][b])[sel].sum()), int(sel.sum())
    rf = (F2_BREAKS + k) / (F2_GAMETES + n); ci = beta.ppf([.025, .975], [F2_BREAKS + k, F2_BREAKS + k + 1], [F2_GAMETES + n - F2_BREAKS - k + 1, F2_GAMETES + n - F2_BREAKS - k])
    v3 = float(haldane(abs(np.subtract(*[np.interp(LOCI[q][1], D['m'].pos_bp[D['m'].chrom == 'chr09'], D['m'].cM[D['m'].chrom == 'chr09']) for q in ('Sol9', 'Pale')]))))
    out = []
    for q, role in rows:
        t = T.set_index('Plant').loc[q]; s = 0.5 if t.qSol2.startswith('Donor') else 1.0; ps = t['Pale shoulder'] == 'Donor'
        f = lambda x: 0.5 * s * (x if ps else 1)
        out.append({'Plant': q, 'Role': role, 'Recurrent genome %': t['Recurrent genome %'], 'qSol2': t.qSol2, 'Pale shoulder': t['Pale shoulder'], 'Keeps Sol9': .5, 'Keeps qSol2': s if s < 1 else 'not carried',
                    'Loses pale shoulder': round(rf, 4) if ps else 'already gone', 'Chance per seedling': f(rf), 'Seedlings for 95%': seedlings(f(rf)),
                    'Range from the uncertainty in the break rate': f'{seedlings(f(ci[1]))} to {seedlings(f(ci[0]))}' if ps else '',
                    'What the v3 map distance would have said': seedlings(f(v3)) if ps else ''})
    return pd.DataFrame(out), dict(k=k, n=n, rf=rf, ci=ci, v3=v3)


# ------------------------------------------------------------------ workbook
def write_book(path, sheets):
    wb = Workbook(); wb.remove(wb.active); H, B = PatternFill('solid', fgColor='1F3864'), Font(name='Calibri', size=11)
    fill = {'PICK': 'C6E0B4', 'NOT CALLED': 'D9D9D9', 'not called': 'D9D9D9'}
    for name, intro, df, opt in sheets:
        ws = wb.create_sheet(name); r = 1
        for k, t in enumerate(intro):
            c = ws.cell(r, 1, t); c.font = Font(name='Calibri', size=14 if k == 0 else 11, bold=k == 0); r += 1
        if df is None: ws.column_dimensions['A'].width = 130; [setattr(ws.cell(i, 1), 'alignment', Alignment(wrap_text=True, vertical='top')) for i in range(1, r)]; continue
        for k, (title, d) in enumerate(df if isinstance(df, list) else [(None, df)]):
            r += 1 if r > 1 else 0
            if title: ws.cell(r, 1, title).font = Font(name='Calibri', size=11, bold=True); r += 1
            top = r
            for j, c in enumerate(d.columns, 1):
                x = ws.cell(r, j, c); x.fill = H; x.font = Font(name='Calibri', size=11, bold=True, color='FFFFFF'); x.alignment = Alignment(wrap_text=True, vertical='top', horizontal='left', indent=1)
            for row in d.itertuples(index=False):
                r += 1
                for j, v in enumerate(row, 1):
                    if isinstance(v, (float, np.floating)): v = None if np.isnan(v) else (int(v) if d.columns[j-1] in ('Donor pieces', 'BC2 crossovers', 'Seedlings for 95%') else float(v))
                    elif isinstance(v, np.integer): v = int(v)
                    c = ws.cell(r, j, v); col = d.columns[j-1]; c.alignment = Alignment(vertical='top', wrap_text=col in opt.get('wrap', []), horizontal='left', indent=1) if isinstance(v, str) else Alignment(vertical='top')
                    if isinstance(v, float): c.number_format = '0.000' if col.startswith('P (') or 'P(donor)' in col else ('0.0000' if 'Chance' in col or 'Loses' in col else ('0.0' if '%' in col or ('cM' in col and 'side' in col) else '0.00'))
                    elif isinstance(v, int) and 'bp' in col: c.number_format = '#,##0'
                    if isinstance(v, str):
                        for key, hexa in fill.items():
                            if v.startswith(key): c.fill = PatternFill('solid', fgColor=hexa)
            if k == 0 and not isinstance(df, list): ws.freeze_panes = ws.cell(top + 1, opt.get('freeze', 2)); ws.auto_filter.ref = f'A{top}:{get_column_letter(len(d.columns))}{r}'
            for j, c in enumerate(d.columns, 1):
                w = opt.get('width', {}).get(c) or min(44, max([len(str(c)) * .62 + 2, 9] + [len(str(x)) + 2 for x in d.iloc[:400, j-1]])); L = get_column_letter(j)
                ws.column_dimensions[L].width = max(ws.column_dimensions[L].width if ws.column_dimensions[L].customWidth else 0, w)
            r += 1
        ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)

def marker_table(D):
    """Every marker dropped or moved, with the reason."""
    m = D['m']; rows = []
    for i in range(len(m)):
        mv = next((x for x in D['moves'] if i in set(x['all'])), None); why = D['why'][i]
        if not why and mv is None: continue
        act = ' and '.join(x for x in ('dropped' if why else '', ('turned round' if mv['what'].startswith('rev') else 'moved') if mv else '') if x)
        rea = [why] if why else []
        if mv: rea.append(f"block {m.marker[mv['seg'][0]]} to {m.marker[mv['seg'][-1]]} {mv['what']}, now between {mv['left']} and {mv['right']}: the plants' inheritance fits 10^{mv['lod']:.0f} times better")
        rows.append([m.marker[i], act, m.chrom[i], int(m.pos_bp[i]), m.cM[i], D['c_chrom'][i], int(round(D['c_pos'][i])), D['c_cm'][i], m.source[i], '; '.join(rea)])
    return pd.DataFrame(rows, columns=['Marker', 'Action', 'v3 chrom', 'v3 bp', 'Supplied cM', 'Chrom used', 'Corrected bp', 'cM used', 'Map source', 'Reason'])

def mother_table(D, calls):
    rows = []; nm = D['m'].marker.values
    for k, f in enumerate('ABCDEF'):
        for c, r in calls.items():
            mo = r['M'][:, k]; mk = np.where(r['mk'])[0]; d = np.diff(np.r_[0, mo, 0])
            for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0] - 1):
                i = [x for x in mk if a <= x <= b]; p0 = 0 if a == 0 else (r['pos'][a-1] + r['pos'][a]) / 2; p1 = D['c_len'][c] if b == len(mo) - 1 else (r['pos'][b] + r['pos'][b+1]) / 2
                rows.append(['BC1-' + f, c, to_v3(D, c, p0, p1), (p1 - p0) / 1e6, nm[r['idx'][i[0]]], nm[r['idx'][i[-1]]], r['cm'][i[0]], r['cm'][i[-1]], len(i)])
    return pd.DataFrame(rows, columns=['BC1 mother', 'Chrom', 'Donor piece, v3 bp', 'Length Mb', 'First donor marker', 'Last donor marker', 'cM at first', 'cM at last', 'Markers'])

def accuracy_tables(D, kt, sim, bp, rg):
    rows = []; pct = lambda a, b: f'{100 * a / b:.1f}%' if b else ''
    ok = kt[kt.call >= 0]; bad = ok[ok.call != ok.kasp]; h = ok[ok.kasp == 1]; z = ok[ok.kasp == 0]; raw = kt[kt.raw >= 0]
    rows += [['January KASP', 'All comparisons made', len(ok), len(bad), pct(len(ok) - len(bad), len(ok)) + ' agree'],
             ['January KASP', 'KASP says donor', len(h), int((h.call != 1).sum()), pct((h.call == 1).sum(), len(h)) + ' agree'],
             ['January KASP', 'KASP says CV-118', len(z), int((z.call != 0).sum()), pct((z.call == 0).sum(), len(z)) + ' agree'],
             ['January KASP', 'Left uncalled (P between 0.05 and 0.95)', len(kt), len(kt) - len(ok), pct(len(kt) - len(ok), len(kt)) + ' not called']]
    for c, t in (('TM09_54066326', 'at Sol9'), ('TM02_48349424', 'inside qSol2'), ('TM02_48689673', 'inside qSol2')):
        q = ok[ok.marker == c]; rows.append(['January KASP', f'{c}, {t}', len(q), int((q.call != q.kasp).sum()), pct((q.call == q.kasp).sum(), len(q)) + ' agree'])
    rows.append(['January KASP', 'For comparison: the VCF GT column, one marker at a time', len(raw), int((raw.raw != raw.kasp).sum()), pct((raw.raw == raw.kasp).sum(), len(raw)) + ' agree'])
    rh = raw[raw.kasp == 1]; rows.append(['January KASP', 'For comparison: GT column where KASP says donor', len(rh), int((rh.raw != 1).sum()), pct((rh.raw == 0).sum(), len(rh)) + ' of donor plants read as CV-118'])
    names = {'Sol9': 'Sol9', 'Pale': 'Pale shoulder', 'qSol2_L': 'qSol2, left end', 'qSol2_peak': 'qSol2, peak', 'qSol2_R': 'qSol2, right end', 'all markers': 'Every marker'}
    for w, t in names.items():
        g = sim[sim.what == w]; c = np.where(g.P >= CALL, 1, np.where(g.P <= 1 - CALL, 0, -1)); k = c >= 0; e = int((c[k] != g.truth.values[k]).sum())
        rows.append(['Simulated plants', t, int(k.sum()), e, f'{100 * e / k.sum():.2f}% wrong, {100 * (~k).mean():.1f}% not called'])
    rows += [['Simulated plants', 'BC2 crossovers that happened and could be seen', int(bp[0]), int(bp[0] - bp[1]), pct(bp[1], bp[0]) + ' found, inside the reported interval'],
             ['Simulated plants', 'BC2 crossovers reported', int(bp[2]), int(bp[2] - bp[3]), pct(bp[3], bp[2]) + ' hold a true crossover'],
             ['Simulated plants', 'Recurrent genome %, points from the truth', len(rg), '', f'95% of plants within {np.quantile(np.abs(rg), .95):.1f}, worst {np.abs(rg).max():.1f}']]
    A = pd.DataFrame(rows, columns=['Measured against', 'What', 'Checked', 'Wrong', 'Result'])
    w = {0: 'CV-118', 1: 'Donor', 2: 'Donor, both copies'}
    B = pd.DataFrame(dict(Plant=bad.plant, Marker=bad.marker, KASP=bad.kasp.map(w), Sequence=bad.call.map(w), P=bad.P)).rename(columns={'P': 'P(donor)'})
    return A, B


# ------------------------------------------------------------------ pipeline
def run(d):
    D = load(d); print('read', len(D['m']), 'markers,', len(D['libs']), 'libraries')
    drop_markers(D); match_samples(D)
    D['use_bc'] = np.array([j for j in D['bc'] if D['depth'][j] >= MIN_DEPTH])
    D['plants'] = [D['plant'][j] for j in D['use_bc']]; D['fam'] = np.array([x[3] for x in D['plants']])
    moved = D['id_table'][D['id_table'].iloc[:, 1] != D['id_table'].iloc[:, 2]]
    print(len(moved), 'libraries reassigned by KASP:', ', '.join(moved.library))
    D['why'][D['suspect']] = 'pending'
    raw = D['m']; D.update(c_chrom=raw.chrom.values.copy(), c_pos=raw.pos_bp.values.astype(float), c_cm=raw.cM.values, c_len=dict(D['chrlen']),
                           loc={k: (c, b, float(np.interp(b, raw.pos_bp[raw.chrom == c], raw.cM[raw.chrom == c]))) for k, (c, b) in LOCI.items()})
    p = np.clip((D['f_alt'] + 4) / (D['f_dep'] + 10), .1, .85)
    for _ in range(2): G = donor_matrix(D, call_all(D, p)); p = learn_p(D, G)
    D['why'][D['why'] == 'pending'] = ''; drop_null(D, G > .99)
    print((D['why'] != '').sum(), 'markers dropped')
    order, moves = repair_order(D, p)
    for mv in moves: print(f"moved: {raw.marker[mv['seg'][0]]} to {raw.marker[mv['seg'][-1]]} {mv['what']} between {mv['left']} and {mv['right']}, LOD {mv['lod']:.1f}")
    corrected_map(D, moves)
    for _ in range(3): C = call_all(D, p); p = learn_p(D, donor_matrix(D, C))
    C = call_all(D, p); D['moves'] = moves; D['p'] = p
    return D, C, p


def report(D, C, p, out):
    seg, xo = tables(D, C); T = plant_table(D, C, seg, xo); picks = choose(T); T['Decision'] = decisions(T, picks)
    lead = ['Plant', 'Decision']; T = T[lead + [c for c in T.columns if c not in lead]]; t = T.set_index('Plant')
    kt, sim, bp, rg = accuracy(D, C, p); A, dis = accuracy_tables(D, kt, sim, bp, rg)
    # best plants turned down: (a) highest recurrent genome with whole qSol2 but pale shoulder; (b) highest with pale shoulder and no qSol2; (c) best one left out only by the two-per-mother rule
    live = T[~T.Plant.isin(picks) & (T['Can be crossed (plant log)'] == 'Yes')].sort_values('Recurrent genome %', ascending=False)
    a = live[(live['Pale shoulder'] == 'Donor') & (live.qSol2 == 'Donor, whole interval')].Plant.iloc[0]; b = live[(live['Pale shoulder'] == 'Donor') & (live.qSol2 == 'CV-118')].Plant.iloc[0]; c = live[live['Pale shoulder'] == 'CV-118'].Plant.iloc[0]
    N, st = bc3(D, T, C, [(q, f'Pick {i + 1}') for i, q in enumerate(picks)] + [(a, 'Turned down: best on rules 1, 3 and 5, carries pale shoulder'), (b, 'Turned down: best without qSol2, carries pale shoulder'), (c, 'Turned down: third plant from its mother')])
    cut = []                                             # what the spare places could buy: a shorter donor piece on the proximal side of Sol9
    for q in picks:
        x = seg[(seg.Plant == q) & seg.Contains.str.contains('Sol9')].iloc[0]; span = D['loc']['Sol9'][2] - x['cM at first']; qs = t.qSol2[q].startswith('Donor')
        near = float(np.interp(D['loc']['Sol9'][2] - 10, D['c_cm'][D['c_chrom'] == 'chr09'][np.argsort(D['c_pos'][D['c_chrom'] == 'chr09'])], np.sort(D['c_pos'][D['c_chrom'] == 'chr09'])))
        ch = 0.5 * (0.5 if qs else 1) * float(haldane(10.0))
        cut.append([q, round(span, 1), 'already within 10 cM' if span < 10 else 'longer than 10 cM', None if span < 10 else ch, None if span < 10 else seedlings(ch), round((D['loc']['Sol9'][1] - near) / 1e6, 1)])
    cut = pd.DataFrame(cut, columns=['Plant', 'Donor below Sol9 now, cM', 'State', 'Chance per seedling', 'Seedlings for 95%', '10 cM below Sol9 is, Mb'])
    total = int(N[N.Role.str.startswith('Pick')]['Seedlings for 95%'].sum())
    rows = []
    for q in picks + [a, b, c]:
        s = seg[(seg.Plant == q) & seg.Contains.str.contains('Sol9')].iloc[0]; m = D['m'].set_index('marker'); P = D['m'].marker.values; cp = dict(zip(P, D['c_pos'])); s0 = D['loc']['Sol9'][1]
        bpv = lambda x: None if x == '' else int(m.pos_bp[x])
        away = lambda x: 'chromosome end' if x == '' else round(abs(cp[x] - s0) / 1e6, 2)
        rows.append([q, t.Decision[q], t.Bench[q], t['BC1 mother'][q], t['Recurrent genome %'][q], t.qSol2[q], t['Pale shoulder'][q], s['Donor piece, v3 bp'], round(s['Length Mb'], 1),
                     bpv(s['Last CV-118 marker before']), bpv(s['First donor marker']), away(s['First donor marker']), away(s['Last CV-118 marker before']), round(s['cM at first'], 1), s['Left end is'],
                     bpv(s['Last donor marker']), bpv(s['First CV-118 marker after']), away(s['Last donor marker']), away(s['First CV-118 marker after']), round(s['cM at last'], 1), s['Right end is']])
    pk = pd.DataFrame(rows, columns=['Plant', 'Decision', 'Bench', 'BC1 mother', 'Recurrent genome %', 'qSol2', 'Pale shoulder', 'Donor piece around Sol9, v3 bp', 'Length Mb', 'Proximal side: last CV-118 marker, v3 bp', 'Proximal side: first donor marker, v3 bp',
                                    'Proximal side: donor runs at least, Mb from Sol9', 'Proximal side: at most, Mb', 'Proximal side: cM of first donor marker', 'Proximal side end is', 'Pale shoulder side: last donor marker, v3 bp', 'Pale shoulder side: first CV-118 marker, v3 bp', 'Pale shoulder side: donor runs at least, Mb from Sol9', 'Pale shoulder side: at most, Mb', 'Pale shoulder side: cM of last donor marker', 'Pale shoulder side end is'])
    # libraries
    lay = D['plate']['sample']; agree = lambda j, q: (lambda g: f"{int((g.call == g.k).sum())} of {len(g)}")(kt[(kt.lib == D['libs'][j]) & (kt.call >= 0)].assign(k=lambda g: [D['kasp'].at[q, x] for x in g.marker]).dropna(subset=['k']))
    L = pd.DataFrame([[D['libs'][j], lay.iloc[j], D['plant'][j], 'CHANGED' if lay.iloc[j] != D['plant'][j] else ('not called' if j not in set(D['use_bc']) else ''), round(D['depth'][j], 2),
                       agree(j, lay.iloc[j]) if j in set(D['use_bc']) else '', agree(j, D['plant'][j]) if j in set(D['use_bc']) else ''] for j in D['bc']],
                     columns=['Library', 'Plant on the plate layout', 'Plant used', 'Change', 'Reads per marker', 'KASP agreement, layout plant', 'KASP agreement, plant used'])
    M = marker_table(D); nd = int((D['why'] != '').sum()); nm = len(M) - nd
    l1, l2 = D['loc']['Sol9'], D['loc']['Pale']
    readme = ['CVS-2611 BC2F1 calls: what is in this workbook', 'Written by cvs2611_haplotype_caller.py from the files as supplied. Every number can be traced to a read count with --explain.',
              '', 'Picks: the six plants, where their donor piece ends each side of Sol9, and the best plants turned down.', 'BC3 seedlings: how many seedlings each needs, and the sum behind it.',
              'Plants: all 184, with status at Sol9, pale shoulder and qSol2, recurrent genome %, and why each was or was not picked.', 'Donor segments: every donor piece in every called plant.',
              'Crossovers: those from the BC2 meiosis only, each with its interval. A donor end inherited from the BC1 mother is not a BC2 crossover and is not listed here; it shows as "BC1 break" in Donor segments.',
              'Markers dropped or moved: with the reason for each.', 'Libraries: which plant each library belongs to. 16 differ from the plate layout.', 'Accuracy: agreement with the January KASP, every disagreement, and a test on simulated plants.', 'BC1 mothers: what each discarded mother carried, rebuilt from her offspring.',
              '', 'Conventions', 'Status: Donor means one donor copy (CV-118/LA0716). A BC2F1 plant cannot have two. CV-118 means none.', f'A call needs P of {CALL} or more. Anything between {1 - CALL:.2f} and {CALL} is "not called". Plants under {MIN_DEPTH} reads per marker are not called at all: ' + ', '.join(T[T.Sol9 == 'NOT CALLED'].Plant) + '.',
              'Recurrent genome %: by bp, heterozygous counts half. Between two markers of different state the change is put halfway.', 'bp are CV118 v3. Where v3 has a block in the wrong place, one donor piece is written as two or three v3 stretches joined by ";".',
              'cM are the supplied map, with the same straight-line rule between the same framework markers, re-run after the order was corrected.', 'Markers dropped still exist in the VCF. They are ignored, not read as CV-118.',
              '', 'Corrections made to the data']
    for mv in D['moves']:
        x = mv['seg']; nme = D['m'].marker; readme.append(f"v3 {mv['chrom']}:{round(mv['edge'][0]):,}-{round(mv['edge'][1]):,} ({len(x)} markers, {nme[x[0]]} to {nme[x[-1]]}) {mv['what']}, between {mv['left']} and {mv['right']}. Likelihood gain 10^{mv['lod']:.0f}. Block edges are halfway between markers; the true edges are not known more closely.")
    readme += [f"Sol9 to pale shoulder is therefore {abs(l2[1] - l1[1]) / 1e6:.2f} Mb and {abs(l2[2] - l1[2]):.1f} cM, not {abs(LOCI['Pale'][1] - LOCI['Sol9'][1]) / 1e6:.2f} Mb and 7.5 cM.",
               'Plate P2 columns 4 and 5 are exchanged, row for row. Their plants were reassigned from the KASP match (Libraries sheet).',
               f'{nd} of {len(D["m"])} markers dropped. Eight of them are next to each other at chr09:53,036,696-53,800,652, just below Sol9, where they would have shown a false CV-118 gap in every plant. Donor ends inside that stretch cannot be placed more closely.']
    wrap = ['Reason', 'Note', 'Role', 'Plant log note', 'Can be crossed (plant log)', 'Donor piece, v3 bp', 'Donor piece around Sol9, v3 bp', 'Decision']
    write_book(os.path.join(out, 'CVS-2611_BC2F1_calls.xlsx'), [
        ('Read me', readme, None, {}),
        ('Picks', ['The six picks, and the best plants turned down', 'Plants with the whole qSol2 interval first, then by recurrent genome. Sol9 is at 62.0 cM and pale shoulder at 64.5 cM. Mb from Sol9 use the corrected order, in which the block beyond Sol9 is turned round. The v3 bp are as printed in the v3 assembly, so on the pale shoulder side they run backwards.'], pk, dict(wrap=wrap, width={'Decision': 30, 'Donor piece around Sol9, v3 bp': 34})),
        ('BC3 seedlings', ['Seedlings needed for a 95% chance of at least one good one', f'The six picks need {total} of the {BENCH} places. Formula: n = ln(0.05) / ln(1 - chance per seedling), rounded up.',
                           f"Break rate between Sol9 and pale shoulder: {100 * st['rf']:.1f}% per gamete (95% range {100 * st['ci'][0]:.1f} to {100 * st['ci'][1]:.1f}%). From {F2_BREAKS} breaks in {F2_GAMETES} gametes in the 2023 F2 plus {st['k']} in the {st['n']} plants here whose BC1 mother had both. The v3 map distance would give {100 * st['v3']:.1f}%.",
                           'Keeping qSol2 is counted at the peak, as 1 in 2. For the whole 9 cM interval with no crossover inside it, a pick needs 12 seedlings instead of 11.'], [('Keeps Sol9, keeps qSol2 where carried, clear of pale shoulder', N), ('Optional use of the spare places: the same, and the donor piece cut to within 10 cM on the proximal side of Sol9', cut)], dict(wrap=wrap, width={'Role': 40})),
        ('Plants', ['All 184 plants'], T, dict(wrap=wrap, freeze=3, width={'Decision': 36, 'Can be crossed (plant log)': 34, 'Donor piece around Sol9, v3 bp': 34, 'Plant log note': 32})),
        ('Donor segments', [f'Donor pieces: {len(seg)} in {len(D["plants"])} plants'], seg, dict(wrap=wrap, width={'Donor piece, v3 bp': 34})),
        ('Crossovers', [f'BC2 crossovers: {len(xo)} in {xo.Plant.nunique()} plants', 'A crossover can be seen only where the BC1 mother carried donor DNA. cM are on the corrected order.'], xo, dict(wrap=wrap, width={'Note': 50})),
        ('Markers dropped or moved', [f'{nd} markers dropped, {nm} kept but moved or turned round'], M, dict(wrap=wrap, width={'Reason': 100})),
        ('Libraries', ['Which plant each library belongs to', 'KASP agreement counts called markers out of the 38 on the panel.'], L, {}),
        ('Accuracy', ['How accurate the calls are', f'KASP: January leaf punch, Cuesta Verde lab, different chemistry. The reads at the KASP marker itself were left out, so each call had to come from its neighbours. Simulation: {N_SIM} copies of this population made up with known answers, same markers and same depths, with marker order taken as right.'],
         [('Summary', A), (f'Every disagreement with KASP ({len(dis)})', dis)], dict(width={'What': 52, 'Result': 44})),
        ('BC1 mothers', ['Donor pieces the six BC1 mothers carried', 'The mothers were thrown out unsequenced. These are rebuilt from their offspring.'], mother_table(D, C), dict(wrap=wrap, width={'Donor piece, v3 bp': 40}))])
    return dict(T=T, seg=seg, xo=xo, picks=picks, pk=pk, bc3=N, st=st, A=A, dis=dis, total=total, L=L, M=M, kt=kt, cut=cut)

def explain(D, C, p, plant, chrom):
    r = C[chrom]; h = D['plants'].index(plant); j = D['use_bc'][h]; m = D['m']; f = 'ABCDEF'.index(D['fam'][h])
    print(f'{plant}, {chrom}. ref/alt = reads with the CV-118 / donor base. mother = did BC1-{D["fam"][h]} have donor here'); print(f'{"marker":<16}{"v3 bp":>18}{"cM":>8}{"ref":>5}{"alt":>5}{"mother":>8}{"P(donor)":>10}')
    for k, i in enumerate(r['idx']):
        if i < 0: print(f'--- {[a for a, b in r["loci"].items() if b == k][0]:<39}{"":>13}{r["P"][k, h]:>10.3f}')
        else: print(f'{m.marker[i]:<16}{m.chrom[i] + ":" + format(m.pos_bp[i], ","):>18}{r["cm"][k]:>8.2f}{D["ref"][i, j]:>5}{D["alt"][i, j]:>5}{"yes" if r["M"][k, f] else "no":>8}{r["P"][k, h]:>10.3f}')

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); near = [x for x in ('inputs', os.path.join(here, 'inputs'), os.path.join(here, '..', 'inputs'), '.') if os.path.exists(os.path.join(x, 'CVS-2611_gbs.vcf.gz'))]
    a = argparse.ArgumentParser(description='CVS-2611 haplotype caller'); a.add_argument('--inputs', default=near[0] if near else 'inputs'); a.add_argument('--output', default='output'); a.add_argument('--explain', nargs=2, metavar=('PLANT', 'CHROM'))
    a = a.parse_args(); D, C, p = run(a.inputs)
    if a.explain: explain(D, C, p, *a.explain); sys.exit()
    os.makedirs(a.output, exist_ok=True); R = report(D, C, p, a.output)
    print('picks:', ', '.join(R['picks'])); print('wrote', os.path.join(a.output, 'CVS-2611_BC2F1_calls.xlsx'))
