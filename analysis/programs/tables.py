"""The tables of the paper, each made once and written twice: LaTeX for the PDF, Markdown for the editable version.
A table is a Table(label, title, columns, rows, note). Cells are Markdown (with citations such as @patwardhan2025gdpval); a row that is a plain string is a heading across the table."""
import csv, html, json, pathlib, random, re, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOW = not (p := ROOT / 'draft/numbers.json').exists() or json.loads(p.read_text()).get('show_place', True)      # False hides what the judges answered to the question how many of 100 professionals would hand in something better (since 2026-12-13, plan/additions.md). The answers stay in the results, and the verdicts of the tests that the plan had built on them are in Appendix C (E:place)


def model_names(name=''):
    """The one switch for the model's name. Without a name the paper says "a new Claude model" where it is first mentioned and "the new Claude model" afterwards."""
    return dict(model=name, model_a=name, Model=name, model_h=name) if name else dict(model='the new Claude model', model_a='a new Claude model', Model='The new Claude model', model_h='New Claude model')


def icc(q):
    """the intraclass correlation of pairs (one-way): how far two gradings of the same piece agree"""
    m = [(a + b) / 2 for a, b in q]; n = len(q); b = 2 * sum((x - sum(m) / n) ** 2 for x in m) / (n - 1); w = sum((a - b_) ** 2 / 2 for a, b_ in q) / n; return (b - w) / (b + w)


def later_tests(r):
    """the expectations of 2026-12-12 about the later demanding assignments, jobs and the new grades (nexttests.py and pairs.py): {name: did it hold}. The tests of the plan's own predictions (A) are counted apart"""
    H = {k.split()[0]: bool(v) for k, v in r.T['next']['held'].items() if k[0] in 'BCD'}; P = r.T.get('pairs', {}).get('new')
    if P: H |= dict(E1=P['rho']['ci'][0] > .3, E2=P['mistakes']['clean']['task_minus_job']['ci'][0] > 0, E3=P['mistakes']['given']['ci'][0] > 0)
    if not SHOW: H.pop('B5', None); H['D3d'] = r.T['next']['D']['stands']['jagged']['logn']['ci'][1] < .25      # B5 is about the place among 100 professionals, and so is one half of D3d
    return H


LATER_FAILED = json.loads(p.read_text()) if (p := pathlib.Path(__file__).resolve().parent.parent / 'draft/later_failed.json').exists() else {}      # what the text says about an expectation that fails, written before any of them was tested
FACTORY_FAILED = json.loads(p.read_text()) if (p := pathlib.Path(__file__).resolve().parent.parent / 'draft/factory_failed.json').exists() else {}      # the same for the ten things that we expected of the run through the reviewers
FACTORY_RULES = {'1e': ('1 gain, everyday', 'holds'), '1d': ('1 gain, demanding', 'holds'), '2': ('2 kinds, everyday', 'holds'), '3e': ('3 harder, everyday', 'holds'), '3d': ('3 harder, demanding', 'holds'), '4a': ('4 longer, everyday', 'holds'), '4b': ('4 longer, everyday', 'power_stays'), '5': ('5 danger', 'holds'), '6e': ('6 sound, everyday', 'holds'), '6d': ('6 sound, demanding', 'holds'), '7': ('7 people', 'holds'), '8a': ('8 blind', 'holds'), '8b': ('8 blind', 'reviewers_see_more'), '9': ('9 needed', 'holds'), '10': ('10 second round', 'holds')}


def spearman(a, b):
    rk = lambda v: [sum(y < x for y in v) + (sum(y == x for y in v) + 1) / 2 for x in v]; a, b = rk(a), rk(b); m, n = sum(a) / len(a), sum(b) / len(b); return sum((x - m) * (y - n) for x, y in zip(a, b)) / (sum((x - m) ** 2 for x in a) * sum((y - n) ** 2 for y in b)) ** .5


def factory_held(q):
    """all assignments through the reviewers (factory.py): how many of the tests of 2026-12-12 held, what the text says about the others, and the few verdicts that decide between two sentences. better: in every kind of work more pieces need nothing and fewer mistakes are left. place: the kinds keep their order (rank correlation of .8 or more at both levels). peaks, valleys, alike: the reviewers help most where the AI was best, where it was worst, or neither (alike_hard: neither in demanding work, for which nothing had been expected). harder: what is left in demanding work is found less often by both inspectors. sound: good work is not spoiled. shifted: the graders have changed in between"""
    t, L, K = q['tests'], q['level'], [x['kind'] for x in q['cuts'].values()]; w = {k: bool(v) for k, (n, h) in FACTORY_RULES.items() if (v := t.get(n, {}).get(h)) is not None}; no = [k for k, v in w.items() if not v]; r, r2, h = t.get('2 kinds, everyday', {}).get('ratio', {}).get('ci'), t.get('2 kinds, demanding', {}).get('ratio', {}).get('ci'), t.get('3 harder, demanding', {}).get('diff', {}).get('ci'); g = [w[k] for k in ('6e', '6d') if k in w]
    o = dict(ready=len(L) == 2, tested=len(w), held=sum(w.values()), failed=no, what=' '.join(FACTORY_FAILED.get(k, '') for k in no), gain=all(x['diff']['free']['ci'][0] > 0 for x in L.values()), shifted=any(x.get('changed') for x in (q.get('control') or {}).values()), better=all(x['R']['free']['est'] > x['O']['free']['est'] and x['R']['matter']['est'] < x['O']['matter']['est'] for k in K for x in k.values()), place=all(spearman(*([x[v]['matter']['est'] for x in k.values()] for v in 'OR')) >= .8 for k in K if len(k) > 2))
    return o | dict(not_harder=bool(h) and h[1] >= 0) | (dict(peaks=r[1] < 1, valleys=r[0] > 1, alike=r[0] <= 1 <= r[1]) if r else {}) | (dict(alike_hard=r2[0] <= 1 <= r2[1]) if r2 else {}) | (dict(harder=h[1] < 0) if h else {}) | (dict(sound=all(g)) if g else {})


def regraded_flags(q):
    """the same work graded twice with the AI's message (regraded.py): which of the sentences that were fixed on 2026-12-13 at 08:00, before any of these grades existed, is the true one at each level"""
    n, l, m = (q.get(k, {}) for k in ('new', 'less', 'drift')); o = {}
    for k in ('everyday', 'hard'):
        has = n.get(k, {}).get('n', 0) >= 100; less, d = bool(l.get(k, {}).get('holds')), m.get(k, {}); moved = bool(d.get('moved')); o |= {k: has, f'{k}_less': has and less, f'{k}_same': has and not less, f'{k}_still': has and not moved, f'{k}_more': has and moved and d['est'] > 0, f'{k}_fewer': has and moved and d['est'] < 0}
    return q | dict(say=o)
def rounds_flags(q):
    """the experiment with ten rounds (rounds.py): the verdicts that choose between texts which were written on 2026-12-12, before any new round had been graded. ready: both levels are there, with 20 pieces or more"""
    W = ('on', 'turns', 'flat', 'unclear'); no = dict.fromkeys(W, False); K = ('everyday', 'demanding')
    if not all(q.get(k, {}).get('pieces', 0) >= 20 and 'main' in q[k] for k in K): return dict(ready=False, followed=False, checked=False, votes_in=False, no_better=False, mixed=False, held={}, **{k: dict(no, churns=False, no_better=False, settled=False) for k in K})
    q = q | {k: q[k] | dict(churns=bool(q[k]['flat'] and q[k].get('hist', {}).get('graders', {}).get('even') and q[k]['by'][str(q['rounds'])]['asks']['est'] >= .5), no_better=bool(q[k]['flat'] and q[k]['free']['ci'][0] <= 0)) for k in K}      # no_better: flat, and the share that needs no human effort has not gone up either. mixed: at one of the levels that share has gone up or down where the mistakes have not (its interval leaves out zero). churns: no better, although the reviewers still ask for changes in most pieces, and each round brings about as many mistakes as it puts right
    for k in K: q[k]['settled'] = q[k]['no_better'] or q[k]['on'] or q[k]['turns']
    return q | dict(ready=True, no_better=all(q[k]['no_better'] for k in K), mixed=any((not q[k]['on'] and q[k]['free']['ci'][0] > 0) or (not q[k]['turns'] and q[k]['free']['ci'][1] < 0) for k in K), followed=all('hist' in q[k] for k in K), checked=all('right' in q[k] for k in K), searched=all({'first', 'new'} <= set(q[k].get('missed', {})) for k in K))


class Results:
    """results.json (A), results2.json (B) and anything else in the results folder (C: coded.json, O: outside.json, D: outside2.json, M: outside3.json, S: side.json, I: inspectors.json, W: whole.json, X: more.json, J: onejob.json, L: ledger.json, H: horizon.json, F: fromscratch.json, V: split.json, E: alltasks.json, K: cutoff.json, Z: again.json, G: same18.json, P: apart.json, N: neutral.json, Q: bias.json, U: note.json, Y: samelength.json, T: versions.json as T:all, versions_new.json as T:new, nexttests.json as T:next, pairs.json as T:pairs and plantmsg.json as T:planted; with the stricter count of 2026-12-12 in them T:next_rule and T:pairs_rule)
    d.A, d.B and so on: the same files about the demanding assignments (levels.py, folder demanding/). said.A and so on: the same files with "no human effort needed" counted by the judges' word alone (said.py, folder said/). old.A and so on: those of the version delivered on 2026-12-11, for tests that were made once (its folder is named in the file OLD)"""
    def __init__(s, R):
        s.R = R; rd = lambda n: json.loads((R / n).read_text()) if R and (R / n).exists() else {}
        s.A, s.B, s.C, s.O, s.D, s.M, s.S, s.I, s.W, s.X, s.J, s.L, s.H, s.F, s.V, s.E, s.K, s.Z, s.G, s.P, s.N, s.Q, s.U, s.Y = (rd(n + '.json') for n in ('results', 'results2', 'coded', 'outside', 'outside2', 'outside3', 'side', 'inspectors', 'whole', 'more', 'onejob', 'ledger', 'horizon', 'fromscratch', 'split', 'alltasks', 'cutoff', 'again', 'same18', 'apart', 'neutral', 'bias', 'note', 'samelength'))
        s.fix, s.danger, s.where, s.twice, s.ndem, s.mid, s.repair, s.folder, s.sorting, s.known, s.suspects, s.words, s.mide, s.nmsg, s.over, s.remains, s.rdan, s.fac, s.lost = rd('fix.json'), rd('danger.json'), rd('danger_where.json'), rd('danger_twice.json'), rd('neutral_demanding.json'), rd('middle.json'), rd('repair.json'), rd('folder.json'), rd('sorting.json'), rd('known.json'), rd('suspects.json'), rd('words.json'), rd('middle_everyday.json'), rd('neutral_message.json'), rd('overlap.json'), rd('remains.json'), rd('repair_danger.json'), rd('factory.json'), rd('lost.json')      # (middle_everyday and neutral_message only if the outside judges were asked about everyday work again, with the AI's message) the minutes it takes to put right what our judges had let pass (fixes.py), the mistakes that could hurt somebody (danger.py table), where the right answer was to be found (danger_where.py), how many of them one grading misses (danger_twice.py), what judges from other companies and a neutral one say about demanding work (middle.py, neutral.py --level demanding), whether the AI can put its mistakes right (repair.py), what it takes to get the folder ready (folder.py), and whether our sorting of the tasks agrees with what workers say about computers (sorting.py); known.json: whether the model has met GDPval's requests before (known.py); overlap.json: how often both inspectors find the same mistake, by version of the work (overlap.py); remains.json: which kinds of mistakes each way of revising gets rid of (remains.py); repair_danger.json: mistakes that could hurt somebody, before and after the reviews (factory_danger.py --rehearse); factory.json: all assignments through the reviewers (factory.py); lost.json: messages to the client that our own program lost (lost.py)
        s.inst, s.expo, s.regr, s.drift = rd('instead.json'), rd('exposed.json'), regraded_flags(rd('regraded.json')), rd('drift.json')      # the checks of the graders with mistakes in place of the question that is left out, exposure with two classes as one, the same work graded twice with the AI's message, and whether our graders moved while the run went on
        s.low, s.typ, s.evi, s.shown, s.srch, s.refix, s.npair = (rd(n + '.json') for n in ('lower', 'typical', 'evidence', 'show', 'search', 'refix', 'neutral_pairs'))      # what was added after the comments of 2026-12-13: the neutral judge's answer carried over to all everyday assignments and who makes mistakes in what (lower.py), whether the assignments are like real work (typical.py), what shows that a mistake is one (evidence.py), whether it can be shown word for word (show.py), the safety search through complete pieces (search.py), what it takes to put right everything on the neutral list (refix.py), and the neutral judge on both sides of GDPval's pairs (neutral_pairs.py)
        if s.srch.get('gdpval'): s.srch['gdpval']['searched'] = s.srch['gdpval']['professionals']['searched'] + s.srch['gdpval']['ai']['searched']
        if s.typ.get('requests'): q = s.typ['requests']; q['requests']['ours'] = q['requests']['everyday'] + q['requests']['demanding']; one = q['gap']['none']['one at a time']; q['gap']['others'] = len(one) - 3; q['gap']['rest'] = max(v for k, v in one.items() if k not in ('questions', 'alike', 'files')); [v['usual'].update(over=v['usual']['bigger'] + v['usual']['much bigger']) for v in q['answers'].values()]; s.typ['settings']['lowest'] = min(v['p'] for l in ('everyday', 'demanding') for v in s.typ['settings'][l].values()); s.typ['whole'] = dict(occasions=s.typ['lines']['computer share']['occasions']['computer'] * s.typ['lines']['results']['everyday']['counted']['occasions']['none']['est'], time=s.typ['time']['computer share']['time']['computer'] * s.typ['time']['counted']['everyday']['time']['none']['est'])      # the requests of ours that were described, the features held constant beside the three that the text names and the most that one of those explains, the answers that say bigger than usual, the lowest of the ten p-values, and the part of all occasions and of all working time that is computer work which passes
        if s.npair.get('n'): s.npair['n']['ended'] = s.npair['n']['requests'] < s.npair['n']['asked']
        if s.npair.get('lists'): s.npair['longer_by'] = {k: v['neutral']['per_piece']['est'] - v['ours']['per_piece']['est'] for k, v in s.npair['lists'].items()}
        for v in s.refix.values():      # the same with a review of every piece that takes as long, next to the work, as GDPval's did
            for w in ('all', 'rule'):
                for k in ('neutral', 'ours'): x = v[w][k]['saved']; v[w][k]['saved_review'] = dict(est=x['est'] - 109 / 404, ci=[y - 109 / 404 for y in x['ci']])
        s.facm, s.fate, s.facx, s.facb, s.facd, s.fack, s.facl = (rd(n + '.json') for n in ('factory_match', 'factory_fate', 'factory_more', 'factory_blind', 'factory_danger', 'factory_kept', 'factory_look'))      # the mistakes that nobody listed, before and after the reviewers: from the overlap of the two inspectors (factory_match.py) and group by group (factory_fate.py), with the extra looks at the same run (factory_more.py) and its dangerous mistakes (factory_danger.py)
        if all(k in s.facb for k in ('everyday', 'demanding')): s.facb['both'] = dict(only_R=sum(s.facb[k]['words']['only_R'] for k in ('everyday', 'demanding')))      # the messages that speak of some version only after the reviews, at both levels
        for lv in {*s.facm, *s.fate}:
            for q in (s.facm, s.fate):
                if 'last' in q.get(lv, {}): q[lv]['use'] = q[lv].get('every') or q[lv]['last']      # all pieces that were matched, where that is complete, and otherwise those that were drawn first
            if 'use' not in s.fate.get(lv, {}) or 'use' not in s.facm.get(lv, {}): continue
            for c in ('all', 'matter'): m = s.fate[lv]['use'][c]; b = m['before']['est'] / 100; m['of100'] = {k: m[v]['est'] / b for k, v in dict(gone='gone_total', kept='kept_total', new='new_total', same='same_total', left='after', known_first='on_first', known_last='on_last').items()}; m['of100']['stay'] = m['of100']['kept'] + m['of100']['same']
            w = [s.facm[lv]['use']['matter']['R-O']['gone_total']['est'], s.fate[lv]['use']['matter']['fall']['est'], *(s.fate[lv]['followed'][k]['fall']['est'] for k in ('graders', 'both') if 'followed' in s.fate[lv])]; s.fate[lv]['ways'] = dict(low=min(w), high=max(w), n=len(w))
        s.fac['held'] = factory_held(s.fac) if s.fac.get('tests') else dict(ready=False, not_harder=False)
        if w := [v['followed'] for v in s.fate.values() if 'followed' in v]: n = sum(x['agree']['reports'] for x in w); s.fate['both'] = dict(followed=dict(pieces=sum(x['pieces'] for x in w), reports=n, same=sum(x['agree']['same'] * x['agree']['reports'] for x in w) / n))
        g = s.facm.get('demanding', {}).get('lot', {}).get('matter', {}).get('R-F1', {}).get('gone_total', {}).get('ci'); s.fac['held'] |= dict(second_fewer=bool(g and g[0] > 0), smaller=all('ways' in s.fate.get(k, {}) and s.fate[k]['ways']['high'] < s.fac['level'][k]['gone']['est'] for k in s.fac.get('level', {})))      # does the second round leave fewer mistakes that matter if those are added that both inspectors must have missed? (rule of 2026-12-14, 09:51 UTC)
        s.ten = rounds_flags(rd('rounds.json')); s.fac['held'] |= dict(after_repair=s.fac['held']['ready'] and not s.ten['ready'], after_rounds=s.fac['held']['ready'] and s.ten['ready'])      # ten rounds of review on 25 pieces of each kind (rounds.py), and behind which paragraph the pointer to the run over all assignments stands
        w = {k: v for k, v in s.danger.get('groups', {}).items() if k in ('everyday', 'demanding')}
        if w and (n := sum(v['mistakes']['dangerous'] for v in w.values())):      # both kinds of our own assignments together, and the chance that somebody sees no dangerous mistake in so many pieces on which somebody's safety hangs
            s.danger['both'] = dict(n=n, pieces=sum(v['share']['k'] for v in w.values()), all=sum(v['pieces'] for v in w.values()), slips=sum(v['mistakes']['slips'] for v in w.values()), by_word=sum(v['passed']['by_word'] for v in w.values()), by_rule=sum(v['passed']['by_rule'] for v in w.values()), **{c: {x: sum(v[c].get(x, 0) for v in w.values()) / n for x in sorted({y for v in w.values() for y in v[c]})} for c in ('worst', 'odds', 'noticed', 'who', 'danger', 'kind')}, count={c: {x: sum(v[c].get(x, 0) for v in w.values()) for x in sorted({y for v in w.values() for y in v[c]})} for c in ('worst', 'odds', 'noticed', 'who', 'danger', 'kind')})
            s.danger['both']['read'] = {x: sum(v.get('read', {}).get(x, 0) for v in w.values()) for x in ('both', 'one', 'both_dangerous', 'one_dangerous', 'both_watch')}      # what the two readers had said from the checker's words alone
            s.danger['one_in'] = {k: 1 / v['share']['est'] for k, v in w.items() if v['share']['est']}      # one piece in so many
            s.danger['health'] = {k: dict(of_all=v['fam']['29']['n'] / v['pieces'], of_dangerous=v['fam']['29']['k'] / v['share']['k'], rate=v['fam']['29']['k'] / v['fam']['29']['n'], k=v['fam']['29']['k']) for k, v in w.items() if v.get('fam', {}).get('29') and v['share']['k']}      # healthcare practitioners: their part of all pieces and of those with a dangerous mistake
            s.danger['none_in'] = {k: {str(m): (1 - v['share_if_hangs']['est']) ** m for m in (5, 10, 20, 30, 50, 100)} for k, v in w.items() if v.get('share_if_hangs')}
        a, j = s.E.get('level_alike') or s.E.get('level', {}), s.J.get('level', {}); s.E['moved'] = {k: v['theirs'] for k, v in s.E.get('level', {}).items() if 'theirs' in v}; s.E['use'] = {k: v['theirs'] for k, v in a.items() if 'theirs' in v} or {k: v['set'] for k, v in j.items() if 'set' in v}; s.E['ours'] = {k: v['ours'] for k, v in (a or j).items() if 'ours' in v}      # the level if the outside judges are right, and ours from single judgments: for the tasks that they judged, or for all of them once the run is finished. Both without the AI's message, which they never saw. moved: theirs if it had come down by as many points as ours did with the message
        ll = s.E.get('level_list') if s.U.get('with_message', {}).get('everyday', 0) >= .9 and s.N.get('rule_message') else None; s.E['one_footing'] = bool(ll); s.E['now'] = {k: v['theirs'] for k, v in ll.items() if 'theirs' in v} if ll else s.E['use']; s.E['now_ours'] = {k: v['ours'] for k, v in ll.items() if 'ours' in v} if ll else s.E['ours']      # the same two once our graders have had the AI's message everywhere: the outside judges' answers held against the list that our checker made with it (alltasks.py, level_list)
        s.E['again'], s.E['strict'] = bool(ll and s.mide.get('all')), bool(ll and s.nmsg.get('rule'))      # were the outside judges, and the neutral one, asked again with the message at hand? Then their own answers count and not our reckoning
        if s.E['again']: a_ = dict(nothing=s.mide['all'], **s.mide['all'].get('more', {})); s.E['now'], s.E['now_ours'] = ({k: v[w] for k, v in a_.items()} for w in ('theirs', 'ours'))
        if 'used' in s.A.get('run', {}): s.A['run']['without'] = s.A['run']['tasks'] - s.A['run']['used']      # everyday tasks without a result
        t = s.F.get('three')
        if t: b = t['by']; t['total'] = sum(t['found_by'].values()); t['ours'] = sum(v for k, v in b.items() if 'O' in k); t['added'] = (t['total'] - t['ours']) / t['ours']      # what the two outside searches of everyday work add to the mistakes that our own list has
        if R and (R / 'pieces.csv').exists():
            u = {}; [(u.setdefault(x['layer'] if x['layer'] != 'gdpval' else x['variant'], [0., 0.]), u[x['layer'] if x['layer'] != 'gdpval' else x['variant']].__setitem__(0, u[x['layer'] if x['layer'] != 'gdpval' else x['variant']][0] + float(x['reports'])), u[x['layer'] if x['layer'] != 'gdpval' else x['variant']].__setitem__(1, u[x['layer'] if x['layer'] != 'gdpval' else x['variant']][1] + float(x['upheld']))) for x in csv.DictReader(open(R / 'pieces.csv')) if x['grading'] == '1' and x['reports'] and (x['layer'] == 'gdpval' or x['variant'] == 'careful')]
            s.E['upheld'] = {k: v[1] / v[0] for k, v in u.items() if v[0]}      # the share of our inspectors' reports that our checker let stand
        if R and (R / 'pieces.csv').exists() and (R / 'times.csv').exists():      # work in which the checker confirmed a mistake that matters and to which, by the judges' middle answer, nothing is left to do: the share of all the pieces, and of those with such a mistake
            key = lambda x: (x['id'], x['layer'], x['variant'], x['grading']); z = {key(x): x['none'] == '1' for x in csv.DictReader(open(R / 'times.csv'))}; u = {}
            for x in csv.DictReader(open(R / 'pieces.csv')):
                if x['grading'] == '1' and key(x) in z and (x['layer'] == 'gdpval' or x['variant'] == 'careful'): u.setdefault(x['layer'] if x['layer'] != 'gdpval' else x['variant'], []).append((float(x['n_matter']) > 0, z[key(x)]))
            s.B['passed'] = {k: dict(all=sum(a and b for a, b in v) / len(v), of_flawed=sum(a and b for a, b in v) / max(sum(a for a, _ in v), 1), neither=sum(not a and not b for a, b in v) / len(v), n=len(v), k=sum(a and b for a, b in v), said=sum(b for _, b in v), other=sum(not a and not b for a, b in v) / max(sum(a or not b for a, b in v), 1)) for k, v in u.items()}      # k: how many that is, said: how many our judges let pass, other: of the pieces that need effort by the rule, the share without a mistake that matters
        lo, hi = (s.nmsg['rule'] if s.E['strict'] else s.N['rule_message'] if ll else s.N.get('rule', {})).get('neutral'), s.B.get('time', {}).get('everyday') or {}
        if lo and 'said' in hi: s.E['range'] = dict(low=lo['est'], low_ci=lo['ci'], high=hi['none'], high_ci=hi['none_ci'], middle=s.E['now'].get('nothing', {}).get('est')) | ({k: s.low['everyday']['carried'][v] for k, v in (('low', 'est'), ('low_ci', 'ci'))} if s.low.get('everyday') else {})      # how much everyday work needs no human effort, across graders: with the neutral judge's list of mistakes, with the answers of other companies' judges, and with our own graders
        lo, hi = s.ndem.get('rule', {}).get('neutral'), s.B.get('time', {}).get('hard') or {}
        if lo and 'said' in hi: s.E['range_hard'] = dict(low=lo['est'], low_ci=lo['ci'], high=hi['none'], high_ci=hi['none_ci'], middle=s.mid.get('all', {}).get('theirs', {}).get('est'))      # the same for demanding work, where everybody had the AI's message
        s.T = {k: v for k, v in (('all', rd('versions.json')), ('new', rd('versions_new.json')), ('next', rd('nexttests.json')), ('pairs', rd('pairs.json')), ('next_rule', rd('nexttests_rule.json')), ('pairs_rule', rd('pairs_rule.json')), ('planted', rd('plantmsg.json'))) if v}      # the everyday and the demanding version of the same task: all of them, and those that the data of 20:21 did not have
        s.d = Results(R / 'demanding') if R and (R / 'demanding/results.json').exists() else None; s.said = Results(R / 'said') if R and (R / 'said/results2.json').exists() else None; s.old = Results(pathlib.Path((R / 'OLD').read_text().strip())) if R and (R / 'OLD').exists() else None
        if 'next' in s.T:
            w = later_tests(s); s.E['later'] = dict(tested=len(w), held=sum(w.values()), failed=(no := [k for k, v in w.items() if not v]), what=' '.join(LATER_FAILED.get(k, '') for k in no), plan_held=sum(bool(v['held']) for v in s.T['next']['A']['standing' if SHOW else 'time'].values()), plan_tested=len(s.T['next']['A']['standing' if SHOW else 'time']), plan_strict=sum(bool(v['held']) for v in (s.T.get('next_rule') or s.T['next'])['A']['time'].values()), place_held=sum(bool(v['held']) for v in s.T['next']['A']['standing'].values()), place_tested=len(s.T['next']['A']['standing']), b5=bool(next(v for k, v in s.T['next']['held'].items() if k.startswith('B5'))), d3d_place=bool(s.T['next']['D']['stands']['jagged']['standing']['ci'][1] < .25)); s.E['later']['plan_moved'] = s.E['later']['plan_strict'] != s.E['later']['plan_held']; s.E['later']['place_more'] = ('neither did', 'one did and one did not', 'both did')[s.E['later']['b5'] + s.E['later']['d3d_place']]
        for v in (v for k, v in s.T.items() if k in ('all', 'new')): v['lead'] = {w: dict(est=-x['est'], ci=[-x['ci'][1], -x['ci'][0]]) for w, x in v['write_calc']['none'].items()}      # how much more often calculations need nothing more than documents of the same size and preparation
        w = [(t[1], t[2]) for t in s.X.get('twice', {}).get('pairs', [])]
        if len(w) > 3: s.X['twice']['without_one'] = icc([t for t in w if t != max(w, key=sum)])      # the two places among 100 professionals when a file is graded twice, without the poorest piece
        parts = {}
        for m, k in dict(time='S', nothing='none', mistakes='logn', better='standing').items():      # job, task inside the job, luck of one assignment and one attempt, grading: the first and the last from all tasks (alltasks.py), the split of what lies inside jobs from the repeats (split.py)
            e, v = s.E.get('split', {}).get(m), s.V.get('split', {}).get(k)
            if e and v: job = e['family'] + e['occupation']; task = min(max(v['statement']['est'] - job, 0), e['task']); parts[m] = dict(job=job, task=task, luck=e['task'] - task, noise=e['noise'], times=task / job, luck_inside=1 - task / e['task'], statement=v['statement']['est'], ci=v['statement']['ci'])
        if parts: s.V['parts'] = parts
        if s.old and s.B.get('families_of_tests') and s.A.get('predictions'): w = [f"prediction {n} would {'' if h_ else 'not '}hold{' for time saved' if f == 'time' else ''}" for f, n, h_ in turned(s) if f in ('plan', 'time') and (SHOW or f == 'time' or n in '29')]; s.E['turned'] = dict(n=len(w), text=' and '.join([', '.join(w[:-1]), w[-1]] if len(w) > 1 else w)); w = [f"{n} would {'' if h_ else 'not '}hold" for f, n, h_ in turned(s) if f == 'plan' and n not in '29']; s.E['turned_place'] = dict(n=len(w), text=' and '.join([', '.join(w[:-1]), w[-1]] if len(w) > 1 else w))      # verdicts of 11 December that the grades in use now would change
        if s.A.get('difficulty_all'):      # does the AI hold its place among 100 professionals when the work gets demanding? The same words for every outcome were written on 2026-12-12, before the later assignments were finished
            e, (lo, hi) = s.A['difficulty_all']['est'], s.A['difficulty_all']['ci']; iv = f'{minus(format(lo, ".1f"))} to {minus(format(hi, ".1f"))}'; slips = hi < 0 and lo <= -1
            s.E['rank'] = dict(slips=slips, says='slips in rank' if slips else 'hardly slips in rank' if hi < 0 else 'does not slip in rank', note=f'The difference is small, but its interval, {iv}, leaves out zero.' if lo > 0 or (hi < 0 and not slips) else f'It loses {-e:.1f} places, {-hi:.1f} to {-lo:.1f}.' if slips else f'The interval of the difference, {iv}, contains zero.')
        h = s.T.get('next', {}).get('C', {}).get('2', {})
        if 'different_tasks' in h: r = h['n_matter']['rho']; s.E['half'] = dict(if_job=r / (2 - r), less=bool(h['different_tasks']['n_matter']['rho'] < r / (2 - r)))      # averages over half as many tasks: what would be left of the correlation between the two versions if all of it belonged to the job (Spearman and Brown; with ranks it comes out within .01 in a simulation)
        P = {'plan': [v for v in s.A.get('predictions', {}).values() if 'p' in v], **{f: list(v.values()) for f, v in s.B.get('families_of_tests', {}).items()}}; q = {k[0]: v for k, v in s.A.get('predictions', {}).items() if 'p' in v}; P |= dict(mistakes=[v for k, v in q.items() if k in '29'], place=[v for k, v in q.items() if k not in '29']); s.E['held'] = {f: dict(yes=sum(bool(x['held']) for x in v), tested=len(v), wrong=sum(not x['direction_as_predicted'] for x in v)) for f, v in P.items()}      # of the plan's nine tests two are about mistakes that matter and seven about what the judges of the place among 100 professionals said

    def get(s, path):
        w = re.match(r'(d|old|said)\.', path)
        if w:
            x = getattr(s, w.group(1)) or (s if w.group(1) in ('old', 'said') else None)      # without the file OLD this is the delivered version itself, and without the folder said/ the count is still the first one
            if x is None: raise KeyError(path)
            return x.get(path[w.end():])
        src, p = path.split(':', 1); x = getattr(s, src)
        for k in p.split('/'):
            if isinstance(x, list): x = x[int(k)]
            else:
                if k not in x: raise KeyError(path)
                x = x[k]
        return x


def minus(t):
    """a true minus sign, and none in front of a number that rounds to zero"""
    return re.sub(r'^([+-])(0(?:\.0+)?)$', r'\2', t).replace('-', '\u2212')
FORMAT = dict(text=lambda x: x, r5=lambda x: f'{5 * round(20 * x):.0f}%', thousands=lambda x: f'{round(x, -3):,.0f}', pct=lambda x: minus(f'{100 * x:.0f}') + '%', cpct=lambda x: f'{100 * (1 - x):.0f}%', pct1=lambda x: f'{100 * x:.1f}%', pts=lambda x: minus(f'{100 * x:.0f}'), pts1=lambda x: minus(f'{100 * x:.1f}'), n=lambda x: f'{x:,.0f}', f0=lambda x: minus(f'{x:.0f}'), f1=lambda x: minus(f'{x:.1f}'), f2=lambda x: minus(f'{x:.2f}'), f3=lambda x: minus(f'{x:.3f}'), abs0=lambda x: f'{abs(x):.0f}', abs1=lambda x: f'{abs(x):.1f}', abs2=lambda x: f'{abs(x):.2f}', apts=lambda x: f'{abs(100 * x):.0f}', inv=lambda x: f'{100 * (1 - x):.0f}%', inv1=lambda x: f'{100 * (1 - x):.1f}%', hrs=lambda x: f'{x:.1f}'.removesuffix('.0'), mins=lambda x: f'{60 * x:.0f}', neg2=lambda x: minus(f'{-x:.2f}'), neg1=lambda x: minus(f'{-x:.1f}'), negf2=lambda c: minus(f'{-c[1]:.2f}') + ' to ' + minus(f'{-c[0]:.2f}'), cipct=lambda c: minus(f'{100 * c[0]:.0f}') + '% to ' + minus(f'{100 * c[1]:.0f}') + '%', cipct1=lambda c: minus(f'{100 * c[0]:.1f}') + '% to ' + minus(f'{100 * c[1]:.1f}') + '%', cipts=lambda c: minus(f'{100 * c[0]:.0f}') + ' to ' + minus(f'{100 * c[1]:.0f}'), ciapts=lambda c: f'{min(abs(100 * c[0]), abs(100 * c[1])):.0f} to {max(abs(100 * c[0]), abs(100 * c[1])):.0f}', cif0=lambda c: minus(f'{c[0]:.0f}') + ' to ' + minus(f'{c[1]:.0f}'), cif1=lambda c: minus(f'{c[0]:.1f}') + ' to ' + minus(f'{c[1]:.1f}'), cif2=lambda c: minus(f'{c[0]:.2f}') + ' to ' + minus(f'{c[1]:.2f}'), p=lambda p: 'p < 0.001' if p < .001 else f'p = {p:.3f}' if p < .1 else f'p = {p:.2f}', word=lambda x: ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'][int(x)] if x <= 10 else f'{x:,.0f}')
FORMAT['rword'] = lambda x: FORMAT['word'](round(x))      # a ratio in words, rounded
FORMAT['apts1'] = lambda x: f'{abs(100 * x):.1f}'      # points without their sign, with one decimal
FORMAT['cipts1'] = lambda x: f'{minus(format(100 * x[0], ".1f"))} to {minus(format(100 * x[1], ".1f"))}'      # an interval in points, with one decimal
FORMAT['Word'] = lambda x: (t := str(FORMAT['word'](x)))[0].upper() + t[1:]      # at the start of a sentence
def pick(s, R, missing=None):
    """{{if PATH}} one text {{else}} another {{/if}}: a verdict among the results decides which one is printed, so that both could be written before it was known"""
    def f(m):
        try: return m.group(2 if R.get(m.group(1)) else 3)
        except (KeyError, IndexError, TypeError):
            if missing is not None: missing.append('if ' + m.group(1))
            return f"[[todo:one of two texts, as {m.group(1).split('/')[-1]} comes out]]"
    return re.sub(r'\{\{if ([^{}|]+)\}\}(.*?)\{\{else\}\}(.*?)\{\{/if\}\}', f, s, flags=re.S)
def show(path, fmt, R): return FORMAT[fmt](R.get(path))


class Group(str):
    """a heading across the table, with a shorter form for the editable version, where it has to fit into the first column"""
    def __new__(c, long, short): x = str.__new__(c, long); x.short = short; return x


class Table:
    """cols: list of (heading, width as a share of the text width, 'l' | 'c' | 'r')"""
    def __init__(s, label, title, cols, rows, note='', size='footnotesize', place='t', landscape=False, over=None): s.__dict__.update(label=label, title=title, cols=cols, rows=rows, note=note, size=size, place=place, landscape=landscape, over=over)      # over: [(heading, number of columns)], a line of headings above the first; '' for none

    def markdown(s, n, dashes=False):
        c = lambda x: str(x).replace('|', '\\|').replace('\n', ' ')
        wide = lambda h, w: max(w, 1.25 * max(map(len, h.split())) + 2.5) if h else w      # a column has to hold the longest word of its heading
        L = [f'**Table {n}. {s.title}**', '']; head = lambda cols: ['| ' + ' | '.join(c(h) for h, *_ in cols) + ' |', '|' + '|'.join(('-' * max(3, round(wide(h, w) * 1.5)) if dashes else '---')[:-1] + {'l': '-', 'c': '-', 'r': ':'}[a] for h, w, a in cols) + '|']
        if s.over:      # a word processor has no room for two lines of headings, so each group of columns becomes a table of its own
            j = 0
            for t, k in s.over:
                pick = [0, *range(j, j + k)]; j += k
                if not t: continue
                keep = [r for r in s.rows if isinstance(r, str) or any(str(r[i]) not in ('', '0') for i in pick[1:])]; keep = [r for n_, r in enumerate(keep) if not isinstance(r, str) or (n_ + 1 < len(keep) and not isinstance(keep[n_ + 1], str))]      # a heading inside the table stays only if a row follows it here
                L += ([''] if len(L) > 2 else []) + [f'*{t}*', ''] + head([s.cols[i] for i in pick]) + ['| ' + ' | '.join([f"**{c(getattr(r, 'short', r))}**"] + [''] * k if isinstance(r, str) else [c(r[i]) for i in pick]) + ' |' for r in keep]
            return '\n'.join(L) + (f'\n\n*Note.* {s.note}' if s.note else '')
        L += head(s.cols)
        for r in s.rows: L.append('| ' + ' | '.join([f"**{c(getattr(r, 'short', r))}**"] + [''] * (len(s.cols) - 1) if isinstance(r, str) else [c(x) for x in r]) + ' |')
        return '\n'.join(L) + (f'\n\n*Note.* {s.note}' if s.note else '')

    def latex(s, n, md2tex):
        """md2tex turns a list of Markdown snippets into LaTeX snippets (all at once, because pandoc is slow to start)"""
        k = len(s.cols); W = sum(w for _, w, _ in s.cols); sep = 1 - 2 * .0105 * (k - 1); A = {'l': r'\raggedright', 'c': r'\centering', 'r': r'\raggedleft'}
        spec = ''.join(('' if i == 0 else r'@{\hspace{.021\linewidth}}') + '>{%s\\arraybackslash}p{%.4f\\linewidth}' % (A[a], w / W * sep) for i, (_, w, a) in enumerate(s.cols))
        flat = [h for h, *_ in s.cols] + [x for r in s.rows for x in ([r] if isinstance(r, str) else r)] + [s.title, s.note]; T = md2tex([str(x) for x in flat]); it = iter(T)
        head = ' & '.join(r'\textbf{%s}' % next(it) for _ in s.cols) + r' \\'; body = []
        for i, r in enumerate(s.rows):
            if isinstance(r, str): body.append((r'\addlinespace[5pt]' if i else '') + r'\multicolumn{%d}{@{}l@{}}{\textit{%s}} \\ \addlinespace[2pt]' % (k, next(it)))
            else: body.append(' & '.join(next(it) for _ in r) + r' \\' + (r' \addlinespace[2.5pt]' if i < len(s.rows) - 1 else ''))
        title, note = next(it), next(it)
        if s.over:
            a, i = [], 1; b = []
            for t, m in s.over: a.append(r'\multicolumn{%d}{@{}c@{}}{%s}' % (m, r'\textbf{%s}' % t if t else '')); b += [r'\cmidrule(lr){%d-%d}' % (i, i + m - 1)] if t else []; i += m
            head = ' & '.join(a) + r' \\ ' + ''.join(b) + '\n' + head
        return '\n'.join([r'\begin{table}[%s]' % s.place, r'\phantomsection\label{tbl:%s}' % s.label, r'\begin{minipage}{\linewidth}', r'\tabletitle{%s}{%s}' % (n, title), r'\%s' % s.size, r'\begin{tabular}{@{}%s@{}}' % spec, r'\toprule', head, r'\midrule', *body, r'\bottomrule', r'\end{tabular}', *([r'\tablenote{%s}' % note] if s.note else []), r'\end{minipage}', r'\end{table}'])


def bench(N, R):
    return Table('bench', 'Studies in which an AI does whole pieces of work', [('Study', 20, 'l'), ('What is tried', 27, 'l'), ('Who wrote the assignments', 18, 'l'), ('Who judged the work', 20, 'l'), ('Best published result', 19, 'l')], [
        Group('The request is complete and the files are supplied', 'Complete request'),
        ['GDPval [@patwardhan2025gdpval; @openai2026gpt55]', '1,320 tasks in 44 occupations, 220 of them public; files in, files out', 'Professionals, from their own work', 'Other professionals, against the version by the first, without being told which is which', 'Wins or ties in 85% of comparisons'],
        ['Mertens et al. [-@mertens2026crashing]', '6,648 O\\*NET tasks; answers are texts of up to 700 words', 'AI, from the task statement', 'Experienced workers', '60% usable without edits (all models tested)'],
        ['APEX [@vidgen2025apex]', '400 cases from four professions', 'Professionals', 'AI, with the professionals\' criteria', '67.0% of the score'],
        ['JobBench [@jobbench2026]', '130 tasks in 35 occupations, with cluttered files', 'Professionals, with help from AI', 'AI, with 36 yes-or-no criteria per task', '45.9% of the score'],
        ['MKA [@mka2026]', '200 tasks in 10 sectors that turn on drawings, scans and charts', 'Experts', 'AI agent, checked against experts', '73.3% of the weighted criteria'],
        ['FrontierCowork [@frontiercowork2026]', '120 tasks of office, research, engineering and media work', 'Built from experts\' requirements and real materials', 'Programs, and AI for what programs cannot check', '58.2 out of 100'],
        ['Agents\' Last Exam [@agentslastexam2026]', 'More than 1,000 tasks in 55 fields', 'More than 250 experts', 'Mostly programs', 'Under 1% fully passed in the hardest tier'],
        ['OccuBench [@occubench2026]', '100 scenarios in 65 fields; agents act through simulated tools', 'AI', 'AI, with a rubric', '79.6% completed'],
        Group('A freelance job, judged by whether a client would take it', 'Freelance job'),
        ['Remote Labor Index [@mazeika2025remote; @scale2026rli]', '240 projects from 23 fields of a freelance market', 'Real clients', 'People, by majority of three', '41% acceptable'],
        Group('The requirements are scattered, or the project runs over many stages', 'Scattered or long'),
        ['TheAgentCompany [@xu2024theagentcompany]', '175 tasks inside a simulated software company', 'Researchers', 'Programs, with some help from AI', '30% completed'],
        ['ATLAS-Finance [@lau2026atlas]', '100 investment-banking tasks across 13 simulated firms', 'Bankers, from their own deals', 'AI, with the bankers\' rubric, checked against experts', 'Under 11% passed'],
        ['DeliverBench [@liu2026deliverbench]', '11 projects with 150 stages', '13 experts, from real materials', 'AI, with experts\' rubric', '50% of stages passed'],
        Group('Ours', 'Ours'),
        ['This paper', f"{N['n_computer']} O\\*NET tasks in {N['n_occ_computer']} occupations; files in, files out", 'AI, from the task statement', f"AI, with professionals' work on {N['n_gdp']} GDPval tasks as the benchmark", '@sec:results'],
    ], note='Results are the best published by December 2026 and use different scales, so they can be compared only loosely. "AI" stands for a language model or an agent built on one.', size='scriptsize', place='t!')


def examples(N, R):
    X = json.loads((ROOT / 'draft/examples.json').read_text())
    return Table('examples', 'Ten assignments, drawn at random', [('Occupation', 15, 'l'), ('Task statement in O\\*NET', 29, 'l'), ('What the worker was asked to do', 34, 'l'), ('To be handed in', 19, 'l'), ('Hours', 6.5, 'r')],
        [[x['occ'], x['text'].replace('*', '\\*'), x['sum'].replace('*', '\\*'), x['deliv'].replace('*', '\\*'), f"{x['hours']:g}"] for x in X], note=f'A random draw from the everyday assignments finished by {N["examples_time"]}, made before we had looked at any of their grades. Hours are the author agent\'s estimate for an experienced professional.', size='scriptsize', place='t!')


def methods(N, R):
    B = Results(R).B.get('time', {}); T3 = Results(R).B.get('three', {}); V = {}
    for a, k in (('human', 'professional'), ('ai', 'claude-opus-5-6')):
        if k in B and k in T3: V.update({f'm3_{a}_matter': FORMAT['inv'](T3[k]['clean']), f'm3_{a}_better': f"{T3[k]['worse_median']:.0f} of 100", f'm3_{a}_count': f"{T3[k]['n_matter']:.1f}", f't_{a}_none': FORMAT['pct'](B[k]['none']), f't_{a}_said': FORMAT['pct'](B[k].get('said', B[k]['none'])), f't_{a}_left': f"{B[k]['left_median']:.0f}"})
    g = lambda k: V.get(k, '[to come]')
    third = lambda a: f'{g(f"m3_{a}_matter")} with a mistake that matters; {g(f"m3_{a}_better")} would do better' if SHOW else f'{g(f"m3_{a}_matter")} with a mistake that matters, {g(f"m3_{a}_count")} a piece'
    return Table('methods', 'The methods of grading', [('', 13, 'l'), ('Method 1: list the faults and price them', 22, 'l'), ('Method 2: place among professionals', 21, 'l'), ('Method 3: test first, then ' + ('place' if SHOW else 'ask'), 22, 'l'), ('Added last: time saved', 23, 'l')], [
        ['Question', 'How many minutes would it take to fix everything serious?', 'How many of 100 experienced professionals would hand in something better?', 'Which mistakes are real, and which of them matter?' + (' And then the question of method 2' if SHOW else ''), 'How many hours would it take a person from scratch? What is left to do before the work can be used?'],
        ['Graders', 'Two inspectors, a referee with a marking guide, three judges (three Claude models)', 'Three judges (the same three models)', f'Two inspectors, a checker, three judges (all run on {N["model"]})' if SHOW else f'Two inspectors and a checker (all run on {N["model"]})', f'Three who see no work, and three judges who also know the confirmed mistakes (all run on {N["model"]})'],
        ['Professionals\' work (GDPval)', f'{N["m1_human"]} minutes (median)', f'{N["m2_human_lo"]} to {N["m2_human_hi"]} would do better' + ('' if SHOW else ', where about half would be right'), third('human'), f'Nothing left to do for {g("t_human_said")}; {g("t_human_none")} with the rule of 12 December; {g("t_human_left")} minutes left (median)'],
        [f'Work by {N["model"]} on the same tasks', f'{N["m1_ai"]} minutes (median)', f'{N["m2_ai_lo"]} to {N["m2_ai_hi"]} would do better' if SHOW else 'Not reported (@app:plan)', third('ai'), f'Nothing left to do for {g("t_ai_said")}; {g("t_ai_none")} with the rule; {g("t_ai_left")} minutes left (median)'],
        ['Weakness', 'It counts the minutes to perfect work, which professionals do not deliver either', f'Judges took {N["m2_secs"]} seconds and saw the finish more than the mistakes; the average professional came out well below average', 'The graders and the worker are the same model', 'The same; the time it takes to find out whether the work is right is left out; and the judges let mistakes pass that matter by the checker\'s word, until we added a rule (@sec:rule)'],
    ], note='Methods 1 and 2 are reported for the GDPval tasks graded that way. For method 2, the range is over the averages of the three judges.' + ('' if SHOW else ' After the test, method 3 put the question of method 2 to three judges once more. We do not report their answers either (@app:plan).'), size='scriptsize', place='t!')


ALL = dict(TABLE_BENCH=bench, TABLE_EXAMPLES=examples, TABLE_METHODS=methods)


PRED = [('1', 'The share of everyday work at professional standard is higher than for the professionals\' GDPval work', 'Difference of shares, bootstrap'),
        ('2', 'The share of everyday work with a mistake that matters is lower than for the professionals\' GDPval work', 'Difference of shares, bootstrap'),
        ('3', 'Job family and occupation together account for less than 25% of the variance in "would do better" that is not grading noise', 'Nested model, bootstrap over occupations'),
        ('4', 'More professionals would do better at drawings, designs, sound and other things made to be seen or heard, and fewer at records and forms, than at other work', 'Two contrasts, both required, clustered by occupation'),
        ('5', 'More would do better as the estimated expert hours rise', 'Slope on log hours, clustered by occupation'),
        ('6', 'More would do better on the demanding version of a task than on the everyday version', 'Paired difference, bootstrap'),
        ('7', 'More would do better in occupations that need more preparation (O\\*NET job zone)', 'Weighted least squares over occupations'),
        ('8', 'Across occupations, the rank correlation between "would do better" and GPT-4 exposure is between −0.2 and 0.2', 'Bootstrap over occupations'),
        ('9', 'In the occupations that GDPval covers, the AI\'s work has a mistake that matters more often on the human-written tasks than on ours', 'Linear probability model with occupation effects, hours held constant')]


PRED_T = [('1', 'Everyday work is finished more often than the professionals\' GDPval work', 'Difference of shares, bootstrap'),      # the same nine as they were translated to time on 2026-12-11 at 03:30, before any answer about time had been read
          ('2', 'Of the hours of everyday work a smaller share is left to do than of the professionals\' GDPval work. For mistakes: a smaller share of the pieces has one that matters', 'Difference of shares, bootstrap'),
          ('3', 'Job family and occupation together account for less than 25% of the variance in time saved that is not grading noise', 'Nested model, bootstrap over occupations'),
          ('4', 'Less time is saved on drawings, designs, sound and other things made to be seen or heard, and more on records and forms, than on other work', 'Two contrasts, both required, clustered by occupation'),
          ('5', 'The more hours a task takes, the less often the work is finished', 'Slope on log hours, clustered by occupation'),
          ('6', 'Less time is saved on the demanding version of a task than on the everyday version', 'Paired difference, bootstrap'),
          ('7', 'Less time is saved in occupations that need more preparation (O\\*NET job zone)', 'Weighted least squares over occupations'),
          ('8', 'Across occupations, the rank correlation between time saved and GPT-4\'s exposure score is between \u22120.2 and 0.2', 'Bootstrap over occupations'),
          ('9', 'In the occupations that GDPval covers, the AI\'s work is finished less often on the human-written tasks than on ours. For mistakes: it has one that matters more often', 'Linear probability model with occupation effects, hours held constant')]


def verdict(v, n=''): return '**Held.**' if v['held'] else ('Inside the range, but not safely.' if n == '8' else 'Right direction, not significant.') if v['direction_as_predicted'] else '**Failed.**' if v['p_holm'] < .05 else 'Did not hold.'
def ci_(c, f, k=1, flip=False): c = [-c[1], -c[0]] if flip else c; return f"({minus(format(k * c[0], f))} to {minus(format(k * c[1], f))})"
def e_(x, f, k=1, sign=True): return minus(format(k * x, ('+' if sign else '') + f))


def predicted(r, F=None):
    """the result of each test in a few words: {(n, family): text}. "Would do better" is 100 minus the plan's standing, so signs are turned round for the family of the plan. F: other families of the same form (nexttests.json)"""
    out = {}; P = {k[0]: v for k, v in r.A['predictions'].items() if 'p' in v} if F is None else {}; F = F or r.B['families_of_tests']; q = lambda v: ('p < 0.001' if v['p_holm'] < .001 else f"p = {v['p_holm']:.3f}" if v['p_holm'] < .1 else f"p = {v['p_holm']:.2f}")
    def put(n, fam, v, t): out[n, fam] = f"{verdict(v, n)} {t}, {q(v)}"
    for n, v in P.items():
        if n in '12': put(n, 'plan', v, f"{100 * v['everyday']:.0f}% against {100 * v['people']:.0f}%; difference {e_(v['est'], '.0f', 100)} points {ci_(v['ci'], '.0f', 100)}")
        elif n == '3': put(n, 'plan', v, f"{100 * v['between']:.0f}% {ci_(v['ci'], '.0f', 100)}")
        elif n == '4': put(n, 'plan', v, f"Things seen or heard {e_(-v['draw']['est'], '.1f')} {ci_(v['draw']['ci'], '.1f', 1, True)}; records {e_(-v['record']['est'], '.1f')} {ci_(v['record']['ci'], '.1f', 1, True)}")
        elif n == '5': put(n, 'plan', v, f"{e_(-v['est'], '.1f')} for twice the hours {ci_(v['ci'], '.1f', 1, True)}")
        elif n == '6': put(n, 'plan', v, f"{e_(-v['est'], '.1f')} {ci_(v['ci'], '.1f', 1, True)} on {v['n']} tasks")
        elif n == '7': put(n, 'plan', v, f"{e_(-v['est'], '.1f')} for each step of the job zone {ci_(v['ci'], '.1f', 1, True)}")
        elif n == '8': put(n, 'plan', v, f"{e_(-v['est'], '.2f')} {ci_(v['ci'], '.2f', 1, True)}")
        elif n == '9': put(n, 'plan', v, f"{e_(v['est'], '.0f', 100)} points {ci_(v['ci'], '.0f', 100)}")
    for fam in ('time', 'demanding', 'demanding_time'):
        tm = 'time' in fam; s_ = 1 if tm else -1
        for n, v in F.get(fam, {}).items():
            fl = not tm
            if n == '1': put(n, fam, v, f"Nothing left for {100 * v['everyday']:.0f}% against {100 * v['people']:.0f}%; difference {e_(v['est'], '.0f', 100)} points {ci_(v['ci'], '.0f', 100)}")
            elif n == '2': put(n, fam, v, f"{100 * v['everyday']:.0f}% of the hours left against {100 * v['people']:.0f}%; difference {e_(v['est'], '.0f', 100)} points {ci_(v['ci'], '.0f', 100)}")
            elif n == '3': put(n, fam, v, f"{100 * v['between']:.0f}% {ci_(v['ci'], '.0f', 100)}")
            elif n == '4': put(n, fam, v, f"Things seen or heard {e_(s_ * v['draw']['est'], '.1f')} {ci_(v['draw']['ci'], '.1f', 1, fl)}; records {e_(s_ * v['record']['est'], '.1f')} {ci_(v['record']['ci'], '.1f', 1, fl)}")
            elif n == '5': put(n, fam, v, (f"Nothing left {e_(v['est'], '.0f', 100)} points for twice the hours {ci_(v['ci'], '.0f', 100)}" if tm else f"{e_(-v['est'], '.1f')} for twice the hours {ci_(v['ci'], '.1f', 1, True)}"))
            elif n == '6': put(n, fam, v, f"{e_(v['est'], '.1f')} points {ci_(v['ci'], '.1f')} on {v['n']} tasks")
            elif n == '7': put(n, fam, v, f"{e_(s_ * v['est'], '.1f')} for each step of the job zone {ci_(v['ci'], '.1f', 1, fl)}")
            elif n == '8': put(n, fam, v, f"{e_(s_ * v['est'], '.2f')} {ci_(v['ci'], '.2f', 1, fl)}")
            elif n == '9': put(n, fam, v, f"{e_(v['est'], '.0f', 100)} points {ci_(v['ci'], '.0f', 100)}")
    return out


WAIT = 'Waits for the full run'
def turned(r, rule=False):
    """the verdicts of the tests of 11 December that would be different with the grades in use now: (family, number, holds now). The tests about time mean the judges' word alone (said/); rule: with the stricter count of "no human effort needed" instead"""
    if not r.old: return []
    P = lambda A, B: {'plan': {k[0]: v for k, v in A['predictions'].items() if 'p' in v}, **{f: B['families_of_tests'].get(f, {}) for f in ('time', 'demanding', 'demanding_time')}}; a, b = P(r.old.A, r.old.B), P(r.A, (r if rule or not r.said else r.said).B)
    return [(f, n, bool(b[f][n]['held'])) for f in a for n in a[f] if n in b[f] and bool(a[f][n]['held']) != bool(b[f][n]['held'])]
def in_a_row(w): return ' and '.join([', '.join(w[:-1]), w[-1]] if len(w) > 1 else w)
def named(L):
    """[(family, number, holds)] as words: predictions 4 and 7 for time saved would hold"""
    out = []
    for tm in (False, True):
        for h in (True, False):
            n = [str(x[1]) for x in L if ('time' in x[0]) == tm and x[2] == h]
            if n: out.append(f"prediction{'s' if len(n) > 1 else ''} {in_a_row(n)}{' for time saved' if tm else ''} would {'' if h else 'not '}hold")
    return in_a_row(out)
def once(r, families, two=False):
    """a sentence for the note of a table with tests that were made once, before the last repair of the grading. two: the table has later tests as well, made on grades given with the message"""
    if not r.old: return ''
    ok = lambda f, n: f in families and (SHOW or 'time' in f or (f == 'plan' and n in '29')); a, b = ([x for x in turned(r, s) if ok(*x[:2])] for s in (False, True)); rule = 'the stricter rule of @sec:rule'
    same = 'every one of them comes out the same' if not a else named(a) + ', and the others come out the same'
    if any('time' in f for f in families) and r.said:      # with the stricter count: the same verdicts, or those that differ from the ones just named
        same += f', also with {rule}' if a == b else f'. With {rule} ' + named([(f, n, not h) for f, n, h in a if (f, n, h) not in b] + [x for x in b if x not in a])
    same += '.'
    if two and not SHOW and r.said:      # the five together, by the judges' word alone and with the stricter count
        out = lambda d: [n for n in '34578' if not d.B['families_of_tests']['demanding_time'][n]['held']]; w, s = out(r.said), out(r); say = lambda m, all_: all_ if not m else f"{in_a_row(['the ' + {'3': 'third', '4': 'fourth', '5': 'fifth', '7': 'seventh', '8': 'eighth'}[n] for n in m])} {'does' if len(m) == 1 else 'do'} not"
        return f" Those of the first round were made on 11 December 2026, on grades given without the AI's message, and the later ones on grades given with it (@sec:history). Asked of all {r.B['n']['hard']:,} demanding assignments with the message at hand, " + (say(w, 'all five hold') if not w else say(w, '') + ' hold and the others do') + (f', also with {rule}.' if w == s else f'. With {rule} {say(s, "all five hold")}' + (' hold' if s and w else '') + '.')
    if two: return f" Those of the first round were made on 11 December 2026, on grades given without the AI's message, and the later ones on grades given with it (@sec:history). Asked of all {r.B['n']['hard']:,} demanding assignments with the message at hand, " + same
    return ' The tests were made on 11 December 2026, on grades given without the AI\'s message (@sec:history). With the message at hand ' + same


def predictions(N, R):
    X = Results(R) if R else None; r = predicted(X.old or X) if R else {}; none = WAIT if R else 'To come'
    if not SHOW: return Table('predictions', 'Nine predictions and their results', [('', 2.5, 'l'), ('Prediction', 34, 'l'), ('Test', 17.5, 'l'), ('Time saved', 25, 'l'), ('Mistakes that matter', 21.5, 'l')], [[n, p, t, r.get((n, 'time'), none), r.get((n, 'plan'), none) if n in '29' else ''] for n, p, t in PRED_T],
        note='The predictions were fixed before any grade of the final method was read, and their translation to time before any answer about time. Work is finished if nothing is left to do by the word of our judges alone. In the plan itself, the second and the ninth are about mistakes that matter and the others about answers that we leave out (@app:plan has the verdicts). Prediction 6 is about the demanding assignments of the first round (@sec:assign), as the plan says. Prediction 8 is about the exposure score that the plan had named, in which a task for which a language model needs additional software counts half. Brackets hold 95% intervals. P-values are adjusted with Holm\'s method within each family of nine.' + (once(X, ('plan', 'time')) if R else ''), size='scriptsize', place='t!')
    return Table('predictions', 'Nine predictions, asked of grades and of time', [('', 2.5, 'l'), ('Prediction', 32, 'l'), ('Test', 17, 'l'), ('Result', 24.5, 'l'), ('The same for time saved', 24.5, 'l')], [[n, p, t, r.get((n, 'plan'), none), r.get((n, 'time'), none)] for n, p, t in PRED],
        note='The predictions were fixed before any grade of the final method was read, and their translation to time before any answer about time. For time saved, "at professional standard" and "without a mistake that matters" become "nothing is left to do" by the word of our judges (in prediction 2, the share of the hours left), and "more would do better" becomes "less time is saved". Prediction 6 is about the demanding assignments of the first round (@sec:assign), as the plan says. Brackets hold 95% intervals. P-values are adjusted with Holm\'s method within each family of nine.' + (once(X, ('plan', 'time')) if R else ''), size='scriptsize', place='t!')


def hard_predictions(N, R):
    """five of the plan's predictions asked of demanding work: of the first round, as they came out then, and of the assignments that came later (nexttests.py)"""
    X = Results(R) if R else None; r = predicted(X.old or X) if R else {}; none = WAIT if R else 'To come'; new = X.T.get('next', {}).get('A') if R else None; T = 'Five of the predictions on the demanding assignments'
    if not SHOW:
        g = lambda d, n: d.get((n, 'demanding_time'), none); F = [(n, p) for n, p, _ in PRED_T if n in '34578']; few = 'All of these predictions but the eighth were suggested by the first grading of 323 demanding assignments'
        if not new: return Table('hardpred', T, [('', 3, 'l'), ('Prediction', 52, 'l'), ('Time saved', 45, 'l')], [[n, p, g(r, n)] for n, p in F], note='A further family of tests, with its own Holm correction. Work is finished if nothing is left to do by the word of our judges alone. The family guards against a ceiling on the everyday assignments. ' + few + ', so for the tasks in that round this is a test of whether the pattern survives a new grading method.', size='scriptsize', place='t!')
        q = predicted(X, dict(demanding_time=new['time'])); n_ = X.T['next']['n']
        return Table('hardpred', T, [('', 3, 'l'), ('Prediction', 41, 'l'), (f"First round ({n_['first']:,} assignments)", 28, 'l'), (f"Later ones ({n_['new']:,} assignments)", 28, 'l')], [[n, p, g(r, n), g(q, n)] for n, p in F], note='Two families of tests, each with its own Holm correction. Work is finished if nothing is left to do by the word of our judges alone. ' + few + ', which belong to the first round. The tests of the later assignments were fixed before any of those was finished (@app:plan).' + once(X, ('demanding_time',), True), size='scriptsize', place='t!')
    if not new: return Table('hardpred', T, [('', 2.5, 'l'), ('Prediction', 37, 'l'), ('Result', 30, 'l'), ('The same for time saved', 30.5, 'l')], [[n, p, r.get((n, 'demanding'), none), r.get((n, 'demanding_time'), none)] for n, p, _ in PRED if n in '34578'], note='Two further families of tests, each with its own Holm correction. They guard against a ceiling on the everyday assignments. All of these predictions but the eighth were suggested by the first grading of 323 demanding assignments, so for the tasks in that round this is a test of whether the pattern survives a new grading method.', size='scriptsize', place='t!')
    q = predicted(X, dict(demanding=new['standing'], demanding_time=new['time'])); n_ = X.T['next']['n']; g = lambda d, n, f: d.get((n, f), none)
    return Table('hardpred', T, [('Prediction', 26, 'l'), ('Would do better', 18.5, 'l'), ('Time saved', 18.5, 'l'), ('Would do better', 18.5, 'l'), ('Time saved', 18.5, 'l')], [[f'No. {n}: {p}', g(r, n, 'demanding'), g(r, n, 'demanding_time'), g(q, n, 'demanding'), g(q, n, 'demanding_time')] for n, p, _ in PRED if n in '34578'], over=[('', 1), (f"First round ({n_['first']:,} assignments)", 2), (f"Later ones ({n_['new']:,} assignments)", 2)],
        note='Four families of tests, each with its own Holm correction. All of these predictions but the eighth were suggested by the first grading of 323 demanding assignments, which belong to the first round. The tests of the later assignments were fixed before any of those was finished (@app:plan).' + once(X, ('demanding', 'demanding_time'), True), size='scriptsize', place='t!')


EXPECTED = dict(B1='demanding work has more mistakes at the same number of hours', B2='the everyday version says little about the demanding one', B3='records and forms come back best', B4='calculations lose much of their lead', B5='the AI does not slip in rank', B6='mistakes grow more slowly than the hours', B7='no kind of work comes back without a mistake half of the time', B8='the first round was representative', C1='family and occupation account for little in demanding work', C2='the same jobs have more mistakes in both versions', D1='less everyday work needs nothing more once the graders have the message', D2='it has more mistakes once the graders have the message', D3a='records have the fewest mistakes and documents the most', D3b='documents come behind calculations', D3c='more hours mean more mistakes', D3d='family and occupation account for little in everyday work')
def strict_note(r):
    """the sentence under the table of the later tests: which of them would come out differently with the stricter count of "no human effort needed"""
    a, b = (r.T.get(k, {}).get('held') for k in ('next', 'next_rule'))
    if not a or not b: return ''
    d = [k for k in a if k in b and bool(a[k]) != bool(b[k]) and (SHOW or not ('standing' in k or k.startswith('B5')))]; A_ = [('time', k[1], bool(b[k])) for k in d if k[0] == 'A' and 'time' in k and ',' not in k]; rest = [k for k in d if k[0] != 'A']
    w = [f"the expectation that {EXPECTED[k.split()[0]]} would {'hold' if b[k] else 'fail'}" for k in rest] + ([named(A_) + ' on these assignments (@tbl:hardpred)'] if A_ else [])
    return 'In this table "nothing left" is the word of our judges alone, because the tests were written before the stricter rule of @sec:rule. With that count ' + ('every one of them comes out the same. ' if not w else in_a_row(w) + ', and the others come out the same. ')


KINDS_ = dict(record='records and forms', calc='calculations', code='programs', judge='reviews', draw='things to be seen or heard', plan='plans', write='documents')
def later(N, R):
    """what was fixed on 2026-12-12 at 01:16 UTC, before any of the later demanding assignments was finished, and how it came out (nexttests.py)"""
    r = Results(R) if R else None; X = r.T.get('next') if R else None; T = 'Expectations for the later demanding assignments and the new grades, with results'
    if not X: return Table('later', T, [('', 100, 'l')], [['To come']])
    B, C, D, H, n = X['B'], X['C'], X['D'], X['held'], X['n']; p = lambda x: f'{100 * x:.0f}%'; c = lambda v, f='.1f', k=1: f"({minus(format(k * v[0], f))} to {minus(format(k * v[1], f))})"; m = D.get('message'); t = D['stands']; ok = lambda k: (lambda v: 'Holds' if v else '**Fails**')(next(v for a, v in H.items() if a.split()[0] == k))
    def was(f):
        """what we had seen when the test was fixed, from the delivered version"""
        try: return f(r.old)
        except (KeyError, TypeError, AttributeError): return ''
    Pn = r.T.get('pairs', {}).get('new'); pairs_ = []
    if Pn:
        s_ = Pn['mistakes']; cl = s_['clean']; w_ = later_tests(r); yes = lambda k: 'Holds' if w_[k] else '**Fails**'
        pairs_ = [['The more mistakes in the everyday version, the more in the demanding one', was(lambda o: f"rank correlation {o.T['pairs']['all']['rho']['est']:.2f}"), f"{minus(format(Pn['rho']['est'], '.2f'))} {c(Pn['rho']['ci'], '.2f')}", 'the interval lies above 0.3', yes('E1')],
            ['What the two have in common is the task more than the job', was(lambda o: f"{p(o.T['pairs']['all']['mistakes']['clean']['statement']['est'])} of the differences for both together"), f"{p(cl['task']['est'])} for the task and {p(cl['job']['est'])} for the job, {100 * cl['task_minus_job']['est']:.0f} points apart {c(cl['task_minus_job']['ci'], '.0f', 100)}", 'the interval lies above 0', yes('E2')],
            ['It is more than the size and the kind of product', was(lambda o: f"correlation {o.T['pairs']['all']['mistakes']['given']['est']:.2f} with both held fixed"), f"{minus(format(s_['given']['est'], '.2f'))} {c(s_['given']['ci'], '.2f')}", 'the interval lies above 0', yes('E3')]]
    few = lambda x: 'fewer' if x < 0 else 'more'; k3 = B['3']; top = k3['kinds'][k3['most_nothing']]; lead = k3['most_nothing'] == k3['fewest_mistakes'] == 'record'; b7 = max(B['7'], key=lambda k: B['7'][k]['clean']); rec = k3['kinds']['record']; o_ = lambda o: o.T['all']
    rows = [Group(f"Demanding assignments for {n['new']:,} tasks that had none in the first round", 'New demanding assignments'),
        ['At the same number of hours they have more mistakes that matter than everyday ones', was(lambda o: f"{o_(o)['power']['times_same_size']:.1f} times as many"), f"{B['1']['factor']:.1f} times as many {c(B['1']['ci'])}", 'the interval lies above 1', ok('B1')],
        ['The everyday version of a task says little about the demanding one', was(lambda o: f"kappa {o_(o)['carry']['nothing']['kappa']:.2f}"), f"kappa {B['2']['kappa']:.2f} {c(B['2']['kappa_ci'], '.2f')}", 'kappa for "nothing left" is below 0.2', ok('B2')],
        *pairs_,
        ['Records and forms come back best', was(lambda o: f"nothing left for {p(o.B['cuts']['hard']['kind']['record']['none'])}, {o.B['cuts']['hard']['kind']['record']['n_matter']:.1f} mistakes"), f"nothing left for {p(rec['none'])}, {rec['n_matter']:.1f} mistakes" + ('' if lead else f" (the best are {KINDS_[k3['most_nothing']]} and {KINDS_[k3['fewest_mistakes']]})"), 'they lead the seven kinds on both', ok('B3')],
        ['Calculations lose much of their lead over documents of the same size', was(lambda o: f"{-100 * o.T['new']['lead']['change']['est']:.0f} points {c([-x for x in o.T['new']['lead']['change']['ci']][::-1], '.0f', 100)}, so it failed"), f"{100 * B['4']['none']['change']['est']:.0f} points {c(B['4']['none']['change']['ci'], '.0f', 100)}", 'the interval lies above 0', ok('B4')],
        *([] if not SHOW else [['The AI does not slip in rank against the everyday version', was(lambda o: f"{abs(o.A['difficulty_all']['est']):.1f} {few(-o.A['difficulty_all']['est'])} would do better"), f"{abs(B['5']['est']):.1f} {few(B['5']['est'])} would do better {c(B['5']['ci'])}", 'the interval lies below 1', ok('B5')]]),
        ['Mistakes grow more slowly than the hours', was(lambda o: f"to the power of {o.X['grow']['hard']['power']:.2f}"), f"to the power of {B['6']['power']:.2f} {c(B['6']['ci'], '.2f')}", 'the interval lies below 1', ok('B6')],
        ['No kind of work comes back without a mistake that matters half of the time', was(lambda o: f"at most {p(max(v['clean'] for k, v in o.B['cuts']['hard']['kind'].items() if v['n'] >= 20))}"), f"at most {p(B['7'][b7]['clean'])} ({KINDS_[b7]})", 'all seven are below half', ok('B7')],
        ['The first round was representative', f"nothing left for {p(B['8']['first'])}", f"{p(B['8']['new'])}, a difference of {abs(100 * B['8']['difference']):.1f} points", 'less than 5 points apart', ok('B8')],
        Group(f"Jobs, in all {n['demanding']:,} demanding assignments", 'Jobs, in all demanding work'),
        ['Family and occupation account for little of the differences in mistakes', '', f"{p(C['1']['logn']['between'])} {c(C['1']['logn']['ci'], '.0f', 100)}", 'the interval lies below 25%', ok('C1')],
        *([['Where everyday work has more mistakes, demanding work does too', was(lambda o: f"rank correlation {o_(o)['family_rank']['n_matter']['rho']:.2f} over {o_(o)['family_rank']['n_matter']['families']} job families"), f"{C['2']['n_matter']['rho']:.2f} {c(C['2']['n_matter']['ci'], '.2f')} over {C['2']['occupations']} occupations", 'the interval lies above 0', ok('C2')]] if 'n_matter' in C['2'] else []),
        Group(f"Everyday work graded again with the AI's message at hand ({D['n']:,} pieces)", 'Everyday work, with the message') if m else Group('Everyday work', 'Everyday work'),      # without m the second grading of everyday work is not in yet, and its two tests wait
        *([['Less of it needs nothing more', was(lambda o: f"{minus(format(100 * o.U['check']['none']['change'], '.0f'))} points {c(o.U['check']['none']['ci'], '.0f', 100)} on {o.U['check']['n']} pieces"), f"{minus(format(100 * m['none']['change'], '.1f'))} points {c(m['none']['ci'], '.1f', 100)}", 'the interval lies below 0', ok('D1')]] if m else []),
        *([['It has more mistakes that matter', was(lambda o: f"{minus(format(o.U['check']['n_matter']['change'], '+.2f'))} {c(o.U['check']['n_matter']['ci'], '.2f')}"), f"{minus(format(m['n_matter']['change'], '+.2f'))} {c(m['n_matter']['ci'], '.2f')}", 'the interval lies above 0', ok('D2')]] if m else []),
        ['In all everyday work, records have the fewest mistakes and documents the most', was(lambda o: f"{o.B['cuts']['everyday']['kind']['record']['n_matter']:.1f} and {o.B['cuts']['everyday']['kind']['write']['n_matter']:.1f}"), f"{t['kinds']['means']['record']:.1f} and {t['kinds']['means']['write']:.1f}" + ('' if (t['kinds']['fewest'], t['kinds']['most']) == ('record', 'write') else f" (the fewest: {KINDS_[t['kinds']['fewest']]}; the most: {KINDS_[t['kinds']['most']]})"), 'each lies apart from the other kinds', ok('D3a')],
        ['Documents come behind calculations of the same size', was(lambda o: f"{minus(format(o.X['write_calc']['at_same_size']['est'], '+.1f'))} mistakes, nothing left {100 * o_(o)['lead']['everyday']['est']:.0f} points less often"), f"{minus(format(t['documents_calculations']['n_matter']['est'], '+.1f'))} mistakes, nothing left {abs(100 * t['documents_calculations']['none']['est']):.0f} points {'less' if t['documents_calculations']['none']['est'] < 0 else 'more'} often", 'both intervals leave out 0', ok('D3b')],
        ['More hours, more mistakes', was(lambda o: f"to the power of {o.X['grow']['everyday']['power']:.2f}"), f"to the power of {t['hours']['power']:.2f} {c(t['hours']['ci'], '.2f')}", 'the interval lies above 0', ok('D3c')],
        ['Family and occupation account for little of the differences in mistakes', was(lambda o: f"{p(o.E['split']['mistakes']['job'])}"), f"{p(t['jagged']['logn']['between'])} {c(t['jagged']['logn']['ci'], '.0f', 100)}", 'the interval lies below 25%', 'Holds' if later_tests(r)['D3d'] else '**Fails**'] if not SHOW else ['Family and occupation account for little of the differences', was(lambda o: f"{p(o.A['predictions']['3 jagged inside jobs']['between'])} in rank, {p(o.E['split']['mistakes']['job'])} in mistakes"), f"{p(t['jagged']['standing']['between'])} in rank {c(t['jagged']['standing']['ci'], '.0f', 100)}, {p(t['jagged']['logn']['between'])} in mistakes {c(t['jagged']['logn']['ci'], '.0f', 100)}", 'both intervals lie below 25%', ok('D3d')]]
    return Table('later', T, [('Expectation', 33, 'l'), ('Seen before', 19, 'l'), ('Result', 23, 'l'), ('It holds if', 17, 'l'), ('', 8, 'l')], rows, note=strict_note(r) + 'The list and the rules were fixed at 01:16 UTC on 12 December 2026, before any of the later assignments was finished and before anyone had read a new grade, on the basis of what is in the second column.' + (' The three rows on what the two versions of a task have in common were added at 02:19, when some assignments were finished and none had been read.' if pairs_ else '') + ' Brackets hold 95% intervals. "Mistakes" are mistakes that matter, per piece.' + ('' if SHOW else ' One more expectation, and a part of the last, were about the answers that we leave out (see above).'), size='scriptsize', place='t!')


GROUPS = [('everyday', 'Everyday'), ('hard', 'Demanding'), ('professional', 'Professionals'), ('claude-opus-5-6', None), ('claude-opus-4-7', 'Claude Opus 4.7'), ('claude-opus-4-5', 'Claude Opus 4.5')]
def three(N, R):
    r = Results(R); T, L, A = r.B.get('three', {}), r.B.get('time', {}), r.B.get('as_good', {}); G = [(k, n or N['model_h']) for k, n in GROUPS if k in T]; br = lambda c, f, k=1: f" ({minus(format(k * c[0], f))}\u2013{minus(format(k * c[1], f))})"
    def row(t, f): return [t] + [f(k) for k, _ in G]
    rows = [row('Pieces of work', lambda k: f"{T[k]['n']:,}"), row('Hours from scratch, median', lambda k: FORMAT['hrs'](T[k]['hours'])), Group('Time saved', 'Time saved'),
            row('Share of the hours saved, repairs alone', lambda k: f"{100 * T[k]['saved']:.0f}%" + br(L[k]['saved_ci'], '.0f', 100)), row('Pass our checks', lambda k: f"{100 * T[k]['none']:.0f}%" + br(L[k]['none_ci'], '.0f', 100)), *([row('The same by the judges\' word alone', lambda k: f"{100 * L[k]['said']:.0f}%" + br(L[k]['said_ci'], '.0f', 100))] if 'said' in L.get('everyday', {}) else []), row('Minutes left, median', lambda k: f"{L[k]['left_median']:.0f}"), row('The same if each piece is also read through', lambda k: f"{100 * L[k]['saved_reading']:.0f}%"), row('The same with a review like GDPval\'s', lambda k: f"{100 * L[k]['saved_review']:.0f}%"),
            Group('Mistakes that matter', 'Mistakes that matter'), row('Per piece', lambda k: f"{T[k]['n_matter']:.1f}" + br(T[k]['n_matter_ci'], '.1f')), row('Pieces without one', lambda k: f"{100 * T[k]['clean']:.0f}%" + br(T[k]['clean_ci'], '.0f', 100)),
            *([Group('Of 100 professionals, would do better', 'Would do better'), row('Median', lambda k: f"{T[k]['worse_median']:.0f}"), row('Mean', lambda k: f"{T[k]['worse']:.0f}" + br(T[k]['worse_ci'], '.0f'))] if SHOW else [])] if T else []
    U = {k: v for k, v in r.U.get('fixed', {}).items() if v['n'] >= 80} if T and r.U.get('fixed', {}).get('everyday', {'n': 0})['n'] >= .9 * T['everyday']['n'] else {}      # pieces with two gradings, the first without the AI's message
    if U and 'msg' not in N: was = lambda t, f, y: row(t, lambda k: f(U[k][y]['without']) if k in U else ''); rows += [Group("The first grading, before the graders saw the AI's message", "Before the message was seen"), was('Pass our checks', FORMAT['pct'], 'none'), was('Mistakes that matter, per piece', FORMAT['f1'], 'n_matter'), *([was('Would do better, mean', FORMAT['f0'], 'better')] if SHOW else [])]
    return Table('three', 'The three measures' if SHOW else 'Time saved and mistakes that matter', [('', 25, 'l')] + [(n, 12.5, 'r') for _, n in G], rows, note=f'The first two columns are {N["model"]}\'s work on our assignments. The others are work on the same {T["professional"]["n"] if "professional" in T else 98} GDPval tasks, or as many as were finished. Brackets hold 95% intervals. A piece passes our checks if our judges say that nothing is left to do and our checker has confirmed no mistake that matters. The row under it leaves out the second condition, which we added after we had seen the results (@sec:rule).' + (f' Of the demanding assignments only the {U["hard"]["n"]} of the first round were graded twice. With the message at hand, {FORMAT["pct"](U["hard"]["none"]["with"])} of those passed.' if 'hard' in U else '') + ' "A review like GDPval\'s" adds 27% of the hours (109 minutes against 404).' + (f' Mistakes are those that our own checker confirmed. On {r.N["n"]["tasks"]} of the everyday pieces a neutral judge confirmed {r.N["lists"]["neutral"]["per_piece"]["est"]:.1f} per piece where our checker had {r.N["lists"]["ours"]["per_piece"]["est"]:.1f} (@sec:howmany).' if r.N else ''), size='scriptsize', place='t!') if T else Table('three', 'The three measures' if SHOW else 'Time saved and mistakes that matter', [('', 100, 'l')], [['To come']])


def valid(N, R):
    r = Results(R); A, B = r.A.get('validity', {}), r.B.get('validity_time', {}); rows = []; g = lambda d, k: d.get(k)
    def line(t, *c): rows.append([t, *c])
    for lay, nm in (('everyday', 'everyday'), ('hard', 'demanding')):
        for v in ('hurried', 'sabotaged'):
            a, b = g(A, f'{lay}: careful over {v}'), g(B, f'{lay}: careful over {v}')
            if not SHOW: a = r.inst.get('careful', {}).get(f'{lay}: over {v}')      # fewer mistakes that matter than the other version
            if a or b: n = (b or a)['n']; line(f"Careful work comes out ahead of {v} work ({nm}, {n} pairs)", f"{100 * b['share']:.0f}%" if b else '', f"{100 * a['share']:.0f}%" if a else '')
    for lay, nm in (('everyday', 'everyday'), ('hard', 'demanding')):
        for v in ('hurried', 'sabotaged'):
            b = g(B, f'{lay}: careful over {v}')
            if b: line(f"{v[0].upper() + v[1:]} work of which the judges say that nothing is left ({nm})", f"{b.get('said_k', b['none_k'])} of {b['n']}", '')
    pm = r.T.get('planted')
    if pm: line(f"Careful work comes out ahead of sabotaged work (demanding, {pm['n']} pairs graded with the AI's message)", f"{100 * pm['pairs']['left']['share']:.0f}%", f"{100 * pm['pairs']['better']['share']:.0f}%" if SHOW else f"{100 * r.inst['message']['share']:.0f}%" if 'message' in r.inst else ''); line('Sabotaged work of which the judges say that nothing is left (the same pairs)', f"{pm['none']['sabotaged']} of {pm['n']}", '')
    for lay, nm in (('everyday', 'everyday'), ('hard', 'demanding')):
        a, b = g(A, f'{lay}: graded twice'), g(B, f'{lay}: graded twice')
        if a or b: line(f"Same work graded twice, correlation ({nm}, {(a or b)['n']} pieces)", f"{b['icc']:.2f}" if b and b.get('icc') is not None else '', f"{a['icc' if SHOW else 'icc_count']:.2f}" if a else ''); line(f"Same work graded twice, kappa ({nm})", f"{b['kappa_none']:.2f} (passes)" if b and b.get('kappa_none') is not None else '', f"{a['kappa_matter']:.2f} (a mistake that matters)" if a else '')
    for k, nm in (('everyday', 'everyday'), ('hard', 'demanding')):
        if r.regr['say'][k]: x = r.regr['new'][k]; line(f"Same work graded twice with the AI's message, correlation ({nm}, {x['n']} pieces)", '', f"{x['icc']['est']:.2f}"); line(f"Same work graded twice with the AI's message, kappa ({nm})", f"{x['free']['kappa']:.2f} (passes)", f"{x['matter']['kappa']:.2f} (a mistake that matters)")
    pl = r.A.get('planted', {}); [line(f"Planted mistakes confirmed by the checker: {k}", '', f"{100 * x['found']:.0f}% of {x['n']}") for k, x in pl.items()]
    if pm: [line(f"Planted mistakes confirmed by the checker, with the AI's message at hand: {k}", '', f"{100 * x['found']:.0f}% of {x['n']}") for k, x in pm['found'].items() if k != 'all']
    w, h = r.Q.get('who'), r.Q.get('invented'); pc = lambda x: f"{100 * x['est']:.0f}% of {x['n']}"
    if w: line("Source guessed: professionals' work taken for a person's (GDPval)", '', pc(w['person'])); line("Source guessed: the AI's work taken for an AI's (GDPval)", '', pc(w['ai']))
    for g_, nm in (('person', "professionals' work"), ('ai', "the AI's work")):
        a, b = (r.Q.get(k, {}).get(m, {}).get(g_) for k, m in (('told', 'nothing'), ('rank', 'better')))
        if not SHOW: b = None
        if a or b: line(f"Told that an AI did it, against told that a person did: {nm}, {(a or b)['effect']['n']} pieces", f"{e_(a['effect']['est'], '.0f', 100)} points {ci_(a['effect']['ci'], '.0f', 100)} (nothing left)" if a else '', f"{e_(b['effect']['est'], '.1f')} {ci_(b['effect']['ci'], '.1f')} (would do better)" if b else '')
    if h: line('Invented mistakes confirmed by the checker: would matter if true', '', pc(h['would matter'])); line('Invented mistakes confirmed by the checker: would be slips', '', pc(h['would be a slip']))
    return Table('valid', 'Tests of the grades', [('Check', 52, 'l'), ('Time left', 22, 'l'), ('Mistakes, or would do better' if SHOW else 'Mistakes, and other checks', 26, 'l')], rows or [['To come', '', '']], note='A hurried version was made by the same agent told to rush, and a sabotaged version is the finished work with three planted mistakes. ' + ('Ties count half.' if SHOW else 'Careful work is ahead if less is left to do in it, or if it has fewer mistakes that matter, and ties count half' + (f" ({r.inst['careful']['everyday: over hurried']['ties']} of the {r.inst['careful']['everyday: over hurried']['n']} everyday pairs with hurried work have the same number of mistakes)." if 'careful' in r.inst else '.')) + (" All of this work was graded without the AI's message, except where it says so." if pm else '') + (' The questions about who did the work were asked about pieces on GDPval\'s requests, and the invented mistakes are about 60 of these pieces and 30 everyday ones.' + (' A plus under "would do better" means that the judges put more professionals ahead of the work.' if SHOW else '') if w else ''), size='scriptsize', place='t!')


def lean_table(N, R):
    r = Results(R); S, A, Z, O = r.S, r.A.get('lean', {}), r.B.get('lean_time', {}), r.O.get('side', {}); G = [('claude-opus-4-5', 'Claude Opus 4.5'), ('claude-opus-4-7', 'Claude Opus 4.7'), ('claude-opus-5-6', N['model_h'])]; p = lambda x: f'{100 * x:.0f}%' if x is not None else 'not published'
    if not S or not A: return Table('lean', 'The AI\'s work against the professional\'s: our graders, other companies\' models and people', [('', 100, 'l')], [['To come']])
    an = A['anchors']; at = Z['anchors']
    tested = ['After testing: no more professionals would do better', *(p(an[k]['judged']) if k in an else p(A['gdpval_raw']) for k, _ in G)] if SHOW else ['After testing: no more mistakes that matter', *(p(r.inst.get('pairs', {}).get(k, {}).get('no_more')) if r.inst else '' for k, _ in G)]
    rows = [['People, side by side (all 220 tasks, published)', *(f"{100 * an[k]['published']:.1f}%" if k in an else 'not published' for k, _ in G)], Group('Our graders', 'Our graders'), ['Side by side', *(p(S[k]['win_or_tie']) for k, _ in G)], tested, ['After testing: no more is left to do', *(p(at[k]['no_more']) if k in at else p(Z['gdpval_no_more']) for k, _ in G)],
            Group('Models of other companies, side by side', 'Other companies'), *([n, *(p(O[k][j]['win_or_tie']) for k, _ in G)] for j, n in (('sol', 'GPT-6.2 Sol (OpenAI)'), ('hydrogen', 'Gemini 4 Hydrogen (Google)')))]
    return Table('lean', 'How often the AI\'s work is judged as good as the professional\'s or better', [('', 46, 'l'), *((n, 18, 'r') for _, n in G)], rows, note=f"Our graders saw {S['claude-opus-4-5']['tasks']}, {S['claude-opus-4-7']['tasks']} and {S['claude-opus-5-6']['tasks']} of the 220 tasks, and each of the other two models about {O['claude-opus-4-5']['sol']['tasks']} of those. No one was told who made which piece. The published figure for Claude Opus 4.7 comes from a page that does not say who judged.", size='scriptsize', place='t!')


NO_NOTE = ' Our figures are from the grades that our graders gave without the AI\'s message, because the other models never saw it (@sec:history).'
def outside_table(N, R):
    r = Results(R); O, M, K = r.O, r.D.get('match2', {}), r.D.get('check', {}); G = [('professional', 'Professionals'), ('ai', N['model_h'] + ', same requests'), ('everyday', 'Everyday work'), ('demanding', 'Demanding work')]
    if not O: return Table('outside', 'The same work judged by models of other companies', [('', 100, 'l')], [['To come']])
    ch, ti, J = O['chain']['groups'], dict(O['time']['groups']), r.J; both = lambda k, J=J: dict(theirs=J['level'][k]['set']['est'], ours=J['level'][k]['ours']['est'])
    if J: ti['everyday'] = dict(pieces=J['n']['tasks'], nothing=both('nothing'), saved=both('saved'), left=both('left'), **({'said': both('nothing', r.said.J)} if r.said and r.said.J else {}))      # the second round, with many more pieces
    F = r.F; K, M = dict(K), dict(M)
    if F:      # the everyday assignments that two of the cheaper models graded from the start in the second round, in place of the few that the stronger ones did
        l = F['level']; ch = dict(ch, everyday=dict(pieces=F['n']['tasks'], **{k: dict(theirs=l[k]['theirs']['est'], ours=l[k]['ours']['est']) for k in ('n_matter', 'better', 'nothing', 'said', 'left', 'saved') if k in l}))
        if 'check' in F: K['everyday'] = dict(n_swap=F['check']['n_swap'], n_ours=F['check']['n_ours']); M['everyday'] = dict(seen=F['match']['seen'], back=F['match']['back'], total=F['match']['total'])
    f1 = lambda x: f'{x:.1f}'; f0 = lambda x: f'{x:.0f}'; p = lambda x: f'{100 * x:.0f}%'
    def row(t, d, k, f): return [t] + [f"{f(d[g][k]['theirs'])} / {f(d[g][k]['ours'])}" if g in d and k in d[g] else '' for g, _ in G]
    rows = [Group('Every step from the start', 'Every step from the start'), ['Pieces of work'] + [f"{ch[g]['pieces']}" for g, _ in G], row('Mistakes that matter, per piece', ch, 'n_matter', f1), *([row('Of 100 professionals, would do better', ch, 'better', f0)] if SHOW else []), row('Pass our checks', ch, 'nothing', p), *([row('The same by the judges\' word alone', ch, 'said', p)] if 'said' in ch['ai'] else []), row('Share of the hours saved', ch, 'saved', p), row('Minutes left, mean', ch, 'left', f0)]
    rows += [Group('Only the question about time, with our list of mistakes', 'Only the question about time'), ['Pieces of work'] + [f"{ti[g]['pieces']}" if g in ti else 'none' for g, _ in G], row('Pass our checks', ti, 'nothing', p), *([row('The same by the judges\' word alone', ti, 'said', p)] if 'said' in ti['ai'] else []), row('Share of the hours saved', ti, 'saved', p), row('Minutes left, mean', ti, 'left', f0)]
    if M and K: rows += [Group('Their search and ours, with our checker ruling on both', 'Two searches, one checker'), ['Mistakes that matter, per piece'] + [f"{f1(K[g]['n_swap']['est'])} / {f1(K[g]['n_ours']['est'])}" for g, _ in G], ['Share that is also on the other list'] + [f"{p(M[g]['seen']['est'])} / {p(M[g]['back']['est'])}" for g, _ in G], ['Number per piece that this points to'] + [f1(M[g]['total']['est']) for g, _ in G]]
    return Table('outside', 'The same work judged by models of other companies (theirs / ours)', [('', 36, 'l')] + [(n, 16, 'r') for _, n in G], rows, note='In each cell the first number is theirs and the second is ours on the same pieces. "Theirs" are GPT-6.2 Sol, Gemini 4 Hydrogen and Kimi K3.1 Pro, each on its own share of the pieces (three GDPval requests went to all of them).' + (f' Everyday work is the exception: each of its {F["n"]["tasks"]} pieces was graded by two of three cheaper models (GPT-6.1 Terra, Muse Ember and DeepSeek V4.1 Flash), and the figures are averages over both.' if F else '') + ((' The answers about time on everyday work are from ' + ('these models too, two to a piece.' if F else 'the second round, in which two of three cheaper models judged each piece.') + f' They are set to the level of the stronger models on the {J["n"]["checked"]} pieces that those have judged.') if J else '') + ' A piece passes if the judge says that nothing is left and the list of mistakes has none that matters: in the first block each side\'s own list, in the second ours for both. Above the last block, ours are averages of single judgments, so that one judgment is compared with one. In the last block their inspectors searched and our checker decided what counts, and "also on the other list" gives first the share of their mistakes that our list has and then the share of ours that theirs has. The last row is our number divided by the share of their mistakes that our list has as mistakes that matter.' + (NO_NOTE if r.U else ''), size='scriptsize', place='t!')


def families(N, R):
    f = [x for x in csv.DictReader(open(R / 'families2.csv'))] if R and (R / 'families2.csv').exists() else []; E, Q = [{x['fam']: x for x in f if x['layer'] == l} for l in ('everyday', 'hard')]; F = float; pc = lambda x: f'{100 * F(x):.0f}%'
    rows = [[x['family'], x['n'], FORMAT['hrs'](F(x['hours'])), pc(x['saved']), pc(x['none']), f"{F(x['n_matter']):.1f}", f"{F(x['worse']):.0f}", *((Q[k]['n'], pc(Q[k]['saved']), pc(Q[k]['none']), f"{F(Q[k]['n_matter']):.1f}", f"{F(Q[k]['worse']):.0f}") if k in Q else ('0', '', '', '', ''))] for k, x in sorted(E.items(), key=lambda t: -F(t[1]['none']))]
    if not SHOW: return Table('families', 'Time saved and mistakes that matter by job family', [('', 27, 'l'), ('Tasks', 5.5, 'r'), ('Hours', 6, 'r'), ('Time saved', 7.5, 'r'), ('Pass', 7.5, 'r'), ('Mistakes', 9.5, 'r'), ('Tasks', 7, 'r'), ('Time saved', 7.5, 'r'), ('Pass', 7.5, 'r'), ('Mistakes', 9.5, 'r')], [x[:6] + x[7:11] for x in rows] or [['To come'] + [''] * 9], over=[('', 1), ('Everyday assignments', 5), ('Demanding assignments', 4)], note='Hours are medians. "Pass" is the share of pieces that pass our checks, and "mistakes" are mistakes that matter per piece. The families are in the order of the share that passes.' + (' Where there are fewer than ten assignments, the figures are only a hint.' if any(0 < int(x[k]) < 10 for x in rows for k in (1, 7)) else ''), size='scriptsize', place='t!')
    return Table('families', 'The three measures by job family', [('', 23, 'l'), ('Tasks', 4.9, 'r'), ('Hours', 5.2, 'r'), ('Time saved', 5.8, 'r'), ('Pass', 5.8, 'r'), ('Mistakes', 10.2, 'r'), ('Better', 6.6, 'r'), ('Tasks', 5.4, 'r'), ('Time saved', 5.8, 'r'), ('Pass', 5.8, 'r'), ('Mistakes', 10.2, 'r'), ('Better', 6.6, 'r')], rows or [['To come'] + [''] * 11], over=[('', 1), ('Everyday assignments', 6), ('Demanding assignments', 5)], note='Hours are medians. "Pass" is the share of pieces that pass our checks, "mistakes" are mistakes that matter per piece, and "better" is the mean number of 100 professionals who would do better. The families are in the order of the share that passes.' + (' Where there are fewer than ten assignments, the figures are only a hint.' if any(0 < int(x[k]) < 10 for x in rows for k in (1, 7)) else ''), size='scriptsize', place='t!')


def drawn(N, R):
    """eight mistakes drawn at random (draw_examples.py), in the checker's words: the first two of each of the four main kinds"""
    L = list(csv.DictReader(open(R / 'examples_drawn.csv'))) if R and (R / 'examples_drawn.csv').exists() else []; rows = []; low = lambda t: t[0].lower() + t[1:]
    for k, n in (('missing', 'Something is missing'), ('fact or figure', 'A fact or figure is wrong'), ('reasoning or advice', 'The reasoning or the advice is unsound'), ('does not work', 'Something does not work when it is used')):
        g = [x for x in L if x['kind'] == k][:2]
        if g: rows += [Group(n, n)] + [[x['job'], x['title'].replace('*', '\\*'), x['what'].replace('*', '\\*')] for x in g]
    return Table('drawn', 'Eight mistakes that matter, drawn at random', [('Occupation', 20, 'l'), ('Assignment', 22, 'l'), ('What is wrong, in the checker\'s words', 58, 'l')], rows or [['To come', '', '']], note='For each of the four main kinds, the first two everyday assignments in an order fixed by a hash, with the first mistake of that kind on the checker\'s list.', size='scriptsize', place='t!')


def robust(N, R):
    r = Results(R); B, A = r.B, r.A
    if not B: return Table('robust', 'The main results, counted in other ways', [('', 100, 'l')], [['To come']])
    T, L, W, H_, M, Z, S = B['three']['everyday'], B['time']['everyday'], B['weighted'], B.get('hours_check', {}), B['missing_time'], B.get('lean_time', {}), B.get('same_jobs', {}); p0 = lambda x: f'{100 * x:.0f}%'; f1 = lambda x: f'{x:.1f}'; f0 = lambda x: f'{x:.0f}'
    rows = [['As reported', p0(T['saved']), p0(T['none']), f1(T['n_matter']), f0(T['worse'])]] + [[{'importance within occupations': 'Weighted by the importance of the task within its job', 'employment': 'Weighted by employment', 'each occupation equal': 'Every job counts the same'}[k], p0(w['saved']), p0(w['none']), f1(w['n_matter']), f0(w['worse'])] for k, w in W.items()]
    if r.W.get('employment_once'): w = r.W['employment_once']; rows.insert(3, ['The same, with each published employment figure counted once', p0(w['saved']), p0(w['none']), f1(w['n_matter']), f0(w['worse'])])
    if 'said' in L: rows.insert(1, ['By the judges\' word alone, whatever our checker had confirmed', '', p0(L['said']), '', ''])
    if S: rows.append([f"Only the {S['occupations']} jobs that GDPval covers", p0(S['saved']['everyday']), p0(S['none']['everyday']), f1(S['n_matter']['everyday']), f0(S['worse']['everyday'])])
    rows.append([f"Counting {M['not_in_data']} unfinished tasks as worthless", p0(M['saved_worst']), p0(M['none_worst']), '', ''])
    if H_: rows += [['Hours raised to the published mean, minutes left unchanged', p0(H_['saved_if_only_hours_wrong']['everyday']), '', '', ''], ['Hours cut in half, minutes left unchanged', p0(H_['saved_if_shorter']['everyday']), '', '', '']]
    z = Z.get('saved_everyday_corrected') if Z else None; hard_on_time = z is not None and z >= T['saved']      # no correction where the graders are harder on the older models than people were
    if Z: rows.append(['Corrected for graders that lean toward AI', '' if hard_on_time else p0(z), '', '', f0(T['worse'] + A['lean']['take_off']) if 'lean' in A else ''])
    rows += [['With the time to read each piece through', p0(L['saved_reading']), '', '', ''], ['With a review of each piece like GDPval\'s', p0(L['saved_review']), '', '', '']]
    blind = all_seen(r)      # then the first row was graded with the AI's message. So were the last two once the others had been asked again with it, and before that our own count without it stands between them
    both = blind and bool(r.E.get('again') and r.E.get('strict')); U_, N_ = (r.E['now'], r.nmsg) if both else (r.E.get('use', {}), r.N)
    if blind: b = r.U['all']['everyday']['before']; rows.append(['Graded without the AI\'s message' + ('' if both else ', like the two rows that follow'), p0(b['saved']), p0(b['none']), f1(b['n_matter']), f0(b['better'])])
    if U_.get('nothing') and r.J: rows.append([f"If other companies' judges are right about what is left, with our list of mistakes", p0(U_['saved']['est']), p0(U_['nothing']['est']), '', ''])
    if N_: a, l = N_['again'], N_['lists']; c = lambda f, x: f"{f(x['neutral'])} ({f(x['ours'])})"; rows.append([f"With a neutral judge's list of mistakes, {N_['n']['tasks']} pieces (with ours, on the same pieces)", c(p0, {k: r.refix['everyday']['all'][k]['saved']['est'] for k in ('neutral', 'ours')}) if r.refix.get('everyday') else '' if 'rule' in N_ else c(p0, a['saved']), c(p0, {k: N_['rule'][k]['est'] for k in ('neutral', 'ours')} if 'rule' in N_ else a['nothing']), c(f1, {k: v['per_piece']['est'] for k, v in l.items()}), c(f0, a['better'])])
    if not SHOW: rows = [x[:4] for x in rows if any(x[1:4])]
    return Table('robust', 'The main results for everyday work, counted in other ways', [('', 46, 'l'), ('Time saved', 13, 'r'), ('Pass', 13, 'r'), ('Mistakes per piece', 14, 'r'), ('Would do better', 14, 'r')] if SHOW else [('', 55, 'l'), ('Time saved', 14, 'r'), ('Pass', 14, 'r'), ('Mistakes per piece', 17, 'r')], rows, note='An empty cell means that the change does not apply.' + (' For the last row three agents put a time on every mistake that matters on either list.' if r.refix.get('everyday') else ' For the last row no one was asked how long it would take to correct what the neutral judge\'s list has beyond ours, so the time is left open.' if N_ and 'rule' in N_ else '') + (' The plan\'s correction compares our graders with published judgments by people on two older models. On time our graders are harder on those models than people were, so there is nothing to take off.' if hard_on_time and SHOW else ' The plan\'s correction for graders that lean toward AI has no row, because on the whole our graders are harder on two older models than people were (@sec:trust).' if hard_on_time else ''), size='scriptsize', place='t!')


ALL.update(TABLE_LEAN=lean_table, TABLE_OUTSIDE=outside_table, TABLE_HARDPRED=hard_predictions, TABLE_THREE=three, TABLE_VALID=valid, TABLE_FAMILIES=families, TABLE_ROBUST=robust)
ALL['TABLE_PREDICTIONS'] = predictions; ALL['TABLE_DRAWN'] = drawn; ALL['TABLE_LATER'] = later


def scratch(N, R):
    """the everyday assignments of the second round that the cheaper outside models graded from the start, judge by judge (fromscratch.json)"""
    r = Results(R); F, J = r.F, r.J; G = [('terra', 'GPT-6.1 Terra'), ('deepseek', 'DeepSeek V4.1 Flash'), ('ember', 'Muse Ember')]
    if not F or 'check' not in F: return Table('scratch', 'Everyday work that outside models graded from the start, judge by judge', [('', 100, 'l')], [['To come']])
    use = {x['id'] for x in csv.DictReader(open(R / 'fromscratch_pieces.csv'))}; own = [x for x in csv.DictReader(open(R / 'pieces.csv')) if x['layer'] == 'everyday' and x['variant'] == 'careful' and x['grading'] in ('1', '3') and x['id'] in use]; early = {x['id'] for x in own if x['grading'] == '3'}; own = [x for x in own if x['grading'] == ('3' if x['id'] in early else '1')]; s = lambda k: sum(float(x[k]) for x in own); n = len(own); L = F['level']; V, K = F['judges'], F['check']['judges']; f1, f0, p = (lambda x: f'{x:.1f}'), (lambda x: f'{x:.0f}'), (lambda x: f'{100 * x:.0f}%')
    row = lambda t, f, ours: [t] + [f(j) for j, _ in G] + [ours]
    rows = [row('Pieces of work', lambda j: f"{V[j]['n']}", f'{n}'), row('Mistakes reported by the two inspectors, per piece', lambda j: f1(V[j]['reports']), f1(s('reports') / n)), row('Share of the reports upheld by its own checker', lambda j: p(V[j]['upheld']), p(s('upheld') / s('reports'))), row('Share upheld by our checker', lambda j: p(K[j]['ours_real']), ''), *([row(f"Share upheld by a neutral judge ({r.N['n']['tasks']} of the pieces)", lambda j: p(r.N['upheld_all'][j]['neutral']['est']), p(r.N['upheld_all']['ours']['neutral']['est']))] if r.N else []),
            row('Mistakes that matter, per piece, by its own checker', lambda j: f1(V[j]['n_matter']), f1(L['n_matter']['ours']['est'])), row('Mistakes that matter, per piece, by our checker', lambda j: f1(K[j]['n_swap']), ''), row('Pieces with a mistake that matters', lambda j: p(V[j]['any']), p(L['any']['ours']['est'])), *([row('Of 100 professionals, would do better', lambda j: f0(V[j]['better']), f0(L['better']['ours']['est']))] if SHOW else []),
            row('Pass our checks', lambda j: p(V[j]['nothing']), p(L['nothing']['ours']['est'])), *([row('The same by its word alone', lambda j: p(V[j]['said']), p(L['said']['ours']['est']))] if 'said' in L else []), row('Pass, with our list of mistakes in hand', lambda j: p(J['judges'][j].get('strict', J['judges'][j]['nothing'])), ''), row('Share of the hours saved', lambda j: p(V[j]['saved']), p(L['saved']['ours']['est']))]
    return Table('scratch', 'Everyday work that outside models graded from the start, judge by judge', [('', 50, 'l')] + [(t, 12.5, 'r') for _, t in G] + [('Our graders', 12.5, 'r')], rows, note=f'Chance decided which two of the three models got which of the {n} assignments, so the columns can be compared. The figures for our graders are for all {n}. The row about our list is from the same round and covers all the pieces on which a model answered the question about time with our list in hand (about {round(sum(J["judges"][j]["n"] for j, _ in G) / 3, -1):.0f} each).' + (NO_NOTE if r.U else ''), place='t!')


ALL['TABLE_SCRATCH'] = scratch
def all_seen(r): return r.U.get('with_message', {}).get('everyday', 0) >= .9      # are the everyday grades in use those that were given with the AI's message at hand? (the second grading of 12 and 13 December)
def one_footing(r): return all_seen(r) and bool(r.E.get('one_footing'))      # ... and are the others' answers about everyday work held against the list that our checker made with the message?
def who_grades(N, R):
    """how much everyday work passes, by who says which mistakes are real and who says what is left: the range across graders"""
    r = Results(R); T = 'How much work passes, by who grades it' if 'range_hard' in r.E else 'How much everyday work passes, by who grades it'
    if 'range' not in r.E: return Table('range', T, [('', 100, 'l')], [['To come']])
    p = lambda x: f'{100 * x:.0f}%'; c = lambda d: f"{p(d['est'])} ({100 * d['ci'][0]:.0f}\u2013{100 * d['ci'][1]:.0f})"; L, F, Z = r.B['time']['everyday'], r.F, r.N['rule']; U, s = ((x.E.get('level_alike') or x.E['level'])['nothing'] for x in (r, r.said)); V = F['judges']; w = r.U.get('all', {}).get('everyday', {}).get('before', {}); one = lambda j, n: [f'{n} alone', 'The same model', f"{V[j]['n']}", p(V[j]['nothing']), p(V[j]['said']), p(V[j]['ours_nothing'])]
    if one_footing(r): return two_footings(r, T, p, c)
    rows = [['Our checker', 'Our judges, the middle one of three', f"{L['n']:,}", c(dict(est=L['none'], ci=L['none_ci'])), p(L['said']), ''],
            *([['Our checker, without the AI\'s message', 'The same judges, without it', f"{w['n']:,}", c(dict(est=w['none'], ci=w['none_ci'])), p(w['said']), '']] if all_seen(r) else []),
            ['Our checker', 'Seven models of other companies, two or three to a piece', f"{r.J['n']['tasks']}", c(U['theirs']), p(s['theirs']['est']), p(U['ours']['est'])],
            ['Three models of other companies, two to a piece, each with a search of its own', 'The same models', f"{F['n']['tasks']}", c(F['level']['nothing']['theirs']), p(F['level']['said']['theirs']['est']), p(F['level']['nothing']['ours']['est'])],
            one('ember', 'Muse Ember'), one('deepseek', 'DeepSeek V4.1 Flash'), one('terra', 'GPT-6.1 Terra'),
            ['A neutral judge, who ruled on the reports of all searches', 'Our judges, the middle one of three, with that list', f"{r.N['n']['tasks']}", c(Z['neutral']), p(Z['neutral']['said']), p(Z['ours']['est'])]]
    if 'range_hard' in r.E:      # judges from other companies and the neutral one on demanding work, all with the AI's message
        Q, M, D = r.B['time']['hard'], r.mid, r.ndem['rule']
        rows = [Group('Everyday assignments', 'Everyday'), *rows, Group('Demanding assignments', 'Demanding'), ['Our checker', 'Our judges, the middle one of three', f"{Q['n']:,}", c(dict(est=Q['none'], ci=Q['none_ci'])), p(Q['said']), ''], *([['Our checker', 'Three models of other companies, two to a piece', f"{M['all']['judged']:,}", c(M['all']['theirs']), p(M['all']['more']['said']['theirs']['est']), p(M['all']['ours']['est'])]] if M else []), ['A neutral judge, who ruled on the reports of all searches', 'Our judges, the middle one of three, with that list', f"{r.ndem['n']['tasks']}", c(D['neutral']), p(D['neutral']['said']), p(D['ours']['est'])]]
    return Table('range', T, [('Who says which mistakes are real and matter', 25, 'l'), ('Who says what is left to do', 23, 'l'), ('Pieces', 8, 'r'), ('Pass our checks', 19, 'r'), ('By the word of the second alone', 13, 'r'), ('Our graders on the same pieces', 12, 'r')], rows, note=f'Brackets hold 95% intervals, which say how far chance in the choice of tasks may have moved a number. They do not show who is right, and the rows differ by more than these intervals. The row of the seven models is carried over from the {r.J["n"]["tasks"]} judged pieces to all everyday assignments. Where models of other companies judge, one judgment is compared with one, so ours are averages of single judgments there.' + ((' In everyday work only' if 'range_hard' in r.E else ' Only') + ' the graders of the first row had the AI\'s message, and all our figures in the last column are from grades without it (@sec:message).' if all_seen(r) else NO_NOTE if r.U else '') + (' In demanding work all graders had the AI\'s message. The three models judged nearly every piece of the first demanding round in which our checker had confirmed no mistake that matters (one that has such a mistake does not pass, whoever judges), and ' + f"{r.mid['n']['sample_asked']}" + ' drawn at random. Their answers, too, are carried over to all demanding assignments.' if 'range_hard' in r.E and r.mid else ''), size='scriptsize', place='t!')


def two_footings(r, T, p, c):
    """the table of the range: who passed how many of the pieces that they saw, how many of the same pieces our own graders pass, and what that makes for all assignments (lower.py, middle.py). Since 2026-12-13, when one way of carrying a number over took the place of two"""
    L, F, Z, V, M, D = r.B['time']['everyday'], r.F, r.nmsg['rule'], r.F['judges'], r.mide, r.low; w = r.U['all']['everyday']['before']; e = lambda x: c(dict(est=x['none'], ci=x['none_ci'])); one = lambda j, n: [f'{n} alone', 'The same model', f"{V[j]['n']}", p(V[j]['nothing']), p(V[j]['ours_nothing']), '', p(V[j]['said'])]; H, Q, K = r.mid, r.B['time']['hard'], r.ndem['rule']; m = lambda x: p(x) if x else 'none'
    rows = [Group("Everyday assignments, graded with the AI's message", 'Everyday, with the message'),
            ['Our checker', 'Our judges, the middle one of three', f"{L['n']:,}", e(L), '', '', p(L['said'])],
            ['Our checker', 'Three models of other companies, two to a piece', f"{M['all']['judged']:,}", c(M['first']['theirs']), p(M['first']['ours']['est']), c(M['all']['theirs']), p(M['all']['more']['said']['theirs']['est'])],
            ['A neutral judge, who ruled on the reports of six inspectors', 'Our judges, the middle one of three, with that list', f"{r.nmsg['n']['tasks']}", c(Z['neutral']), p(Z['ours']['est']), c(D['everyday']['carried']), p(Z['neutral']['said'])],
            Group('Everyday assignments, graded from the files alone', 'Everyday, files alone'),
            ['Our checker', 'Our judges, the middle one of three', f"{w['n']:,}", e(w), '', '', p(w['said'])],
            ['Three models of other companies, two to a piece, each with a search of its own', 'The same models', f"{F['n']['tasks']}", c(F['level']['nothing']['theirs']), p(F['level']['nothing']['ours']['est']), '', p(F['level']['said']['theirs']['est'])],
            one('ember', 'Muse Ember'), one('deepseek', 'DeepSeek V4.1 Flash'), one('terra', 'GPT-6.1 Terra'),
            Group("Demanding assignments, graded with the AI's message", 'Demanding'),
            ['Our checker', 'Our judges, the middle one of three', f"{Q['n']:,}", e(Q), '', '', p(Q['said'])],
            ['Our checker', 'Three models of other companies, two to a piece', f"{H['all']['judged']:,}", c(H['first']['theirs']), p(H['first']['ours']['est']), c(H['all']['theirs']), p(H['all']['more']['said']['theirs']['est'])],
            ['A neutral judge, who ruled on the reports of six inspectors', 'Our judges, the middle one of three, with that list', f"{r.ndem['n']['tasks']}", c(K['neutral']), p(K['ours']['est']), c(D['demanding']['carried']), p(K['neutral']['said'])]]
    return Table('range', T, [('Who says which mistakes are real and matter', 22, 'l'), ('Who says what is left to do', 20, 'l'), ('Pieces', 7, 'r'), ('Pass, of these pieces', 14, 'r'), ('Our graders, same pieces', 11, 'r'), ('Carried over to all', 14, 'r'), ('By the word of the second alone', 12, 'r')], rows, note=f"Brackets hold 95% intervals, which say how far chance in the choice of tasks may have moved a number. They do not show who is right, and the rows differ by more than these intervals. \"Carried over\" takes the share that passes by the others' count among the pieces that pass by ours, and among those that do not, and weights the two by their shares in all everyday or all demanding assignments. Three models were asked about all but a few of the pieces in which our checker had confirmed no mistake that matters, and about {M['n']['sample_asked']} pieces drawn at random at each level. Where models of other companies judge, one judgment is compared with one, so ours are averages of single judgments there. The last column leaves out whether a mistake that matters was confirmed, and for the three models it is carried over, too.", size='scriptsize', place='t!')


ALL['TABLE_RANGE'] = who_grades
def repairs(N, R):
    """one try against the same work gone over again: without feedback, with the mistakes that our graders had confirmed, and by a team of reviewers and a reviser (repair.py). The third round, where there is one, has a column of its own"""
    r = Results(R); T = 'The same work after another look, after feedback and after review'; G = [(k, t) for k, t in (('everyday', 'Everyday'), ('demanding', 'Demanding')) if k in r.repair]
    if not G: return Table('repair', T, [('', 100, 'l')], [['To come']])
    three = r.repair.get('third', {}).get('pieces', 0) >= 90; V = ('O', 'A', 'T', 'F1', 'F2') + ('F3',) * three; p = lambda x: f'{100 * x:.0f}%'; f1 = lambda x: f'{x:.1f}'; pm = lambda x, f: ('+' if x > 0 else '\u2212' if x < 0 else '') + f(abs(x)); ci = lambda c, f: f"({pm(c[0], f)} to {pm(c[1], f)})"; rows = []; i = lambda x: f'{x:.0f}'
    for k, t in G:
        d = r.repair['third' if three and k == 'demanding' else k]; L, D, M, S_ = d['level'], d['diff'], d['mended'], d['side']; row = lambda n, f, first=True: [n, *(f(v) if v in L and (first or v != 'O') else '' for v in V)]
        ch = lambda m, f, s=1.: lambda v: (lambda x: f"{pm(s * x['est'], f)} {ci([s * y for y in x['ci']], f)}")(D[f'{v}-O'][m]); pair = lambda v: (lambda s: f"{s['new']} : {s['old']}" if s.get('votes') else '')((S_.get(v) or {}).get('others') or {})
        rows += [Group(f"{t} assignments ({d['pieces']} pieces)", t), row('Pass our checks', lambda v: p(L[v]['free']['est'])), row('Change in points', ch('free', i, 100.), False), row('Mistakes that matter', lambda v: f1(L[v]['matter']['est'])), row('Change', ch('matter', f1), False), row('Corrected', lambda v: f1(M[v]['mended']['est']), False), row('New', lambda v: f1(M[v]['new']['est']), False), row('Corrected for each new one', lambda v: i(M[v]['for_each_new']['est']), False), row('The same, strict count', lambda v: i(M[v]['for_each_new_strict']['est']), False), row('New among those left', lambda v: p(d['made'][v]['est']), False), *([row('Found by both inspectors', lambda v: p(V_[f'{k} {v}']['all']['est']))] if (V_ := r.evi.get('twice', {}).get('by')) else []), *([row('Of 100, would do better', lambda v: i(L[v]['better']['est']))] if SHOW else []), row('Minutes left for a person', lambda v: i(L[v]['left']['est'])), row("Minutes of the AI's time", lambda v: i(L[v]['minutes'])), row('Votes, for : against', pair, False), row('Handed back unchanged', lambda v: i(L[v]['unchanged']), False)]
    w = 14.8 if three else 16; return Table('repair', T, [('', 100 - w * (len(V) - 1) - 6, 'l'), ('One try', 6, 'r'), ('Another look, no feedback', w, 'r'), ('Told what our graders had found', w, 'r'), ('Two reviewers, one round', w, 'r'), ('Two reviewers, two rounds', w, 'r')] + [('Two reviewers, three rounds', w, 'r')] * three, rows, note='All versions were graded afresh by graders who did not know that there were versions. Mistakes are those that matter, per piece, and brackets hold 95% intervals from drawing whole pieces again. An agent that saw the version and the first try side by side, without being told which was which, said what was corrected and what is new ("partly" counts as half). The strict count takes only mistakes that a grader had confirmed who saw one version alone. "Found by both inspectors" is the share of one inspector\'s mistakes, large and small, that the other found too. Votes are those of other companies\' judges for the version and for the first try. A piece is handed back unchanged when there was nothing to tell the AI, or when it found nothing to change. It keeps its grades, and counts as a tie in our comparisons (not in the votes shown).' + (' Everyday work had no third round, because the second had not been clearly better than the first.' if three else ''), size='scriptsize', place='t!')


ALL['TABLE_REPAIR'] = repairs
def factory_table(N, R):
    """all assignments through the reviewers (factory.py): the first try beside the version after the last planned round. Without the judges' word alone, because the judges became milder on the evening before this run (drift.py), so that it cannot be compared"""
    r = Results(R); T = 'Every assignment after one try and after review'; L = r.fac.get('level', {}); G = [k for k in ('everyday', 'demanding') if k in L]
    if not G: return Table('factory', T, [('', 100, 'l')], [['To come']])
    P = lambda x: f'{100 * x:.0f}%'; P1 = lambda x: f'{100 * x:.1f}%'; f = lambda k: lambda x: f'{x:.{k}f}'; i = lambda x: f'{100 * x:.0f}'; i1 = lambda x: f'{100 * x:.1f}'; pm = lambda x, g: ('+' if x > 0 else '\u2212' if x < 0 else '') + g(abs(x)); ch = lambda x, g: f"{pm(x['est'], g)} ({pm(x['ci'][0], g)} to {pm(x['ci'][1], g)})"; plain = lambda x, g: f"{g(x['est'])} ({g(x['ci'][0])}\u2013{g(x['ci'][1])})"; tr = r.fac.get('trace', {})
    def row(n, c, g, h=None): return [n, *(y for k in G for y in (g(L[k]['O'][c]['est']), g(L[k]['R'][c]['est']), ch(L[k]['diff'][c], h or g)))]
    def last(n, get): return [n, *(y for k in G for y in ('', '', get(k)))]
    rows = [['Assignments', *(y for k in G for y in (f"{L[k]['pieces']:,}", f"{L[k]['pieces']:,}", ''))], row('Pass our checks', 'free', P, i), row("Mistakes that matter on our graders' list, per piece", 'matter', f(2)), last('Reduction on the list', lambda k: plain(L[k]['gone'], P)), *([last('Reduction with unlisted mistakes counted, too', lambda k: f"{P(r.fate[k]['ways']['low'])} to {P(r.fate[k]['ways']['high'])}")] if all('ways' in r.fate.get(k, {}) for k in G) else []), *([row('Of 100 professionals, would do better', 'better', f(1))] if SHOW else []), row('Minutes left for a person', 'left', f(0)), row('Share of the hours saved', 'saved', P1, i1), row("Minutes of the AI's time", 'minutes', f(0))]
    if all(k in tr for k in G): rows += [last('Mistakes corrected for each new one', lambda k: plain(tr[k]['for_each_new'], f(1))), last('New among those that are left', lambda k: plain(tr[k]['made'], P))]
    rows += [last('Handed back unchanged', lambda k: P(L[k]['unchanged'] / L[k]['pieces']))]; ro = {'F1': 'one round', 'F2': 'two rounds', 'F3': 'three rounds'}; w = 72 / len(G)
    return Table('factory', T, [('', 28, 'l'), *[(h, x * w, 'r') for _ in G for h, x in (('One try', .22), ('Reviewed', .25), ('Change', .53))]], rows, note='Without the 200 pieces of the test in @sec:repair. The first tries have the grades that the rest of the paper reports, and the reviewed versions were graded by other agents of the same kind, who did not know that there had been a first one. A piece for which the reviewers had nothing that must be corrected keeps its grades. Brackets hold 95% intervals from drawing whole occupations again. The row with unlisted mistakes gives the lowest and the highest result of three ways to allow for mistakes that no one had listed (@fig:real). Mistakes corrected and new ones are those that matter and that were confirmed by a grader who saw one version alone, by the word of an agent that laid both side by side ("partly" counts as half).', size='scriptsize', place='t!', over=[('', 1), *[(f"{k.capitalize()} assignments, {ro[r.fac['last'][k]]}", 3) for k in G]])


ALL['TABLE_FACTORY'] = factory_table
def fate_table(N, R):
    """how many mistakes that matter there are in the first tries and after the reviewers, by the list and by three ways that also reckon with the ones that nobody listed (factory_match.py, factory_fate.py)"""
    r = Results(R); T = 'Mistakes that matter before and after review, counted in four ways'; G = [k for k in ('everyday', 'demanding') if 'ways' in r.fate.get(k, {}) and k in r.fac.get('level', {})]
    if not G: return Table('fate', T, [('', 100, 'l')], [['To come']])
    f = lambda x: f'{x:.1f}'; P = lambda x: f'{100 * x:.0f}%'; less = lambda q: f"{P(q['est'])} ({100 * q['ci'][0]:.0f}\u2013{100 * q['ci'][1]:.0f})"; L, M, F = (lambda k: r.fac['level'][k]), (lambda k: r.facm[k]['use']['matter']), (lambda k: r.fate[k]['use']['matter']); W = lambda k: r.fate[k]['followed']
    both = lambda b: b['listed']['est'] * b['share']['est'] / (2 - b['share']['est']); who = lambda n: ' and '.join(f'{n(k):,} {k}' for k in G)      # of the mistakes that at least one inspector had reported, the ones that both had
    def row(n, get): return [n, *(y for k in G for y in (get(k) + ['', '', ''])[:3])]
    two = lambda n, g: row(n, lambda k: [g(M(k)['by']['O']), g(M(k)['by']['R'])]); rows = [Group(f"The list of our graders ({who(lambda k: L(k)['pieces'])} pieces)", 'The list'), row('Mistakes on it', lambda k: [f(L(k)['O']['matter']['est']), f(L(k)['R']['matter']['est']), less(L(k)['gone'])]),
        Group(f"From the overlap of our two inspectors ({who(lambda k: r.facm[k]['use']['pieces'])} pieces)", 'Two inspectors'), two('Found by both', lambda b: f(both(b))), two('Found by one of them', lambda b: f(b['listed']['est'] - both(b))), two('Missed by both, at least', lambda b: f(b['missed']['est'])), row('Together, at least', lambda k: [f(M(k)['by']['O']['total']['est']), f(M(k)['by']['R']['total']['est']), less(M(k)['R-O']['gone_total'])]), two("One's mistakes that the other found, too", lambda b: P(b['share']['est'])),
        Group('Group by group, with an agent that saw both versions (the same pieces)', 'Group by group'), row('Corrected, at least', lambda k: [f(F(k)['gone_total']['est'])]), row('Still there, at least', lambda k: [f(F(k)['kept_total']['est'] + F(k)['same_total']['est'])] * 2), row('New, at least', lambda k: ['', f(F(k)['new_total']['est'])]), row('Together, at least', lambda k: [f(F(k)['before']['est']), f(F(k)['after']['est']), less(F(k)['fall'])]), row('Share of them on our list', lambda k: [P(F(k)['seen_first']['est']), P(F(k)['seen_last']['est'])]),
        Group(f"Every version searched for what was found in any of eleven ({who(lambda k: W(k)['pieces'])} pieces)", 'Eleven versions'), *(row(n, lambda k, g=g: [f(W(k)[g]['before']['est']), f(W(k)[g]['after']['est']), less(W(k)[g]['fall'])]) for g, n in (('graders', 'Found by our graders'), ('both', "The same with the reviewers' comments")))]
    ro = {'F1': 'one round', 'F2': 'two rounds', 'F3': 'three rounds'}; w = 66 / len(G)
    return Table('fate', T, [('', 34, 'l'), *[(h, x * w, 'r') for _ in G for h, x in (('One try', .26), ('Reviewed', .29), ('Fewer', .45))]], rows, note='Per piece. "At least" stands where a number is calculated as first search times second search over what both found, which would be right if all mistakes were equally easy to find and is too low because they are not. In the first two parts a mistake matters if the checker said so who saw that version alone, and in the last two if an agent said so that saw both versions, or all eleven, side by side. Such agents call more mistakes serious, so the levels of the parts cannot be compared, only the changes. In the third part "partly" counts as half, and a mistake that is still there was looked for twice, by the graders of the first try and by those of the reviewed version. Brackets hold 95% intervals from drawing whole occupations again (in the last part, whole pieces).', size='scriptsize', place='t!', over=[('', 1), *[(f"{k.capitalize()} assignments, {ro[r.fac['last'][k]]}", 3) for k in G]])


ALL['TABLE_FATE'] = fate_table
def factory_tests(N, R):
    """the ten things that we expected of the run through the reviewers, as they were written down on 2026-12-12 at 16:37, 17:31 and 17:40 UTC, with what came out (factory.py)"""
    r = Results(R); Q = r.fac.get('tests', {}); T = 'Expectations for the reviewers, with results'; c = [('', 4, 'l'), ('Expectation', 43, 'l'), ('Result', 39, 'l'), ('It holds', 14, 'l')]
    if not Q: return Table('factests', T, [('', 100, 'l')], [['To come']])
    m = lambda x, k=0: minus(f'{x:.{k}f}'); i = lambda x: m(100 * x); ci = lambda x, g=i: f"({g(x['ci'][0])} to {g(x['ci'][1])})"; pts = lambda x: f"{'+' if x['est'] > 0 else ''}{i(x['est'])} points {ci(x)}"; less = lambda x: f"{i(x['est'])}% fewer {ci(x)}"; yes = lambda b: '' if b is None else 'Yes' if b else 'No'; rows = []; f1, f2 = (lambda x: m(x, 1)), (lambda x: m(x, 2))
    def add(no, said, key, out, held=lambda q: yes(q.get('holds'))):
        if (q := Q.get(key)): rows.append([no, said, out(q), held(q)])
    add('1', 'Everyday work, one round: at least 8 points more of it passes, with a quarter fewer mistakes that matter', '1 gain, everyday', lambda q: f"{pts(q['free'])}, {less(q['gone'])}")
    add('', 'Demanding work, two rounds: at least 10 points more, with a third fewer', '1 gain, demanding', lambda q: f"{pts(q['free'])}, {less(q['gone'])}")
    add('2', 'In everyday work reviewers help more where the AI was better: of the mistakes in calculations and records a smaller share is left than in documents, plans and reviews of the same length', '2 kinds, everyday', lambda q: f"The share that is left is {f2(q['ratio']['est'])} times as large {ci(q['ratio'], f2)}")
    add('3', "What is left is harder to find: one inspector's mistakes are found by the other at least 4 points less often in everyday work", '3 harder, everyday', lambda q: f"{i(q['O']['est'])}% and then {i(q['R']['est'])}%, {i(q['diff']['est'])} points {ci(q['diff'])}")
    add('', 'In demanding work at least 8 points less often', '3 harder, demanding', lambda q: f"{i(q['O']['est'])}% and then {i(q['R']['est'])}%, {i(q['diff']['est'])} points {ci(q['diff'])}")
    add('4', 'An everyday task can be at least half as long again before half of the pieces have a mistake that matters', '4 longer, everyday', lambda q: f"{f1(q['half']['O']['est'])} and then {f1(q['half']['R']['est'])} hours, {f2(q['times']['est'])} times as long {ci(q['times'], f2)}")
    add('', 'Mistakes grow with the hours as fast as before (the power changes by less than 0.2)', '4 longer, everyday', lambda q: f"{'+' if q['power']['est'] > 0 else ''}{f2(q['power']['est'])} {ci(q['power'], f2)}", lambda q: yes(q.get('power_stays')))
    add('5', 'At least a third fewer pieces have a dangerous mistake', '5 danger', lambda q: f"{q['first']:,} and then {q['reviewed']:,} of {q['pieces']:,} pieces, {f2(q['ratio']['est'])} times as many {ci(q['ratio'], f2)}")
    for lv, t, n in (('everyday', 'Everyday pieces that passed still pass, as often as if the same file had been graded twice', '6'), ('demanding', 'The same in demanding work', '')): add(n, t, f'6 sound, {lv}', lambda q: f"{i(q['after']['est'])}%" + (f", against {i(q['twice']['est'])}% ({pts(q['diff'])})" if q.get('twice') else ''))
    add('7', "On GDPval's requests, two rounds: at least 8 points more of the AI's work passes", '7 people', lambda q: f"{pts(q['free'])}, {less(q['gone'])}")
    add('8', 'Another look by the AI alone gets rid of at least 10 points less of the faulty reasoning than of the wrong figures and omissions', '8 blind', lambda q: f"{i(q['another_look']['est'])} points {ci(q['another_look'])}")
    add('', 'What reviewers add to that is at least 10 points more for faulty reasoning', '8 blind', lambda q: f"{i(q['reviewers']['est'])} points {ci(q['reviewers'])}", lambda q: yes(q.get('reviewers_see_more')))
    add('9', 'In demanding work at least 8 points more pass after the reviewers than after another look, with a quarter fewer mistakes', '9 needed', lambda q: f"{pts(q['free'])}, {less(q['gone'])}")
    add('10', 'In demanding work at least 5 points more pass after the second round than after the first, with a tenth fewer mistakes', '10 second round', lambda q: f"{pts(q['free'])}, {less(q['gone'])}")
    return Table('factests', T, c, rows, note='Written down on 12 December before the reviewers began (tests 1 to 7 at 16:37 UTC, 8 and 9 at 17:31, 10 at 17:40), with what we had seen on the 200 pieces of the test, which are left out here. Brackets hold 95% intervals from drawing whole occupations again. A test holds if the number is at least as large as expected and its interval leaves out no change (test 6: if the interval of the difference does not lie below zero). Tests 8 and 9 are about the ' + (f"{r.fac['look']['pieces']:,} " if r.fac.get('look') else '') + 'demanding assignments that also got another look, test 10 about the one in five that was graded after the first round, too.', size='scriptsize', place='t!')


ALL['TABLE_FACTESTS'] = factory_tests
def rounds_table(N, R):
    """the curve over ten rounds of review (rounds.py), round by round"""
    r = Results(R); Q = r.ten; T = 'Results of each of ten rounds of review'
    if not Q['ready']: return Table('rounds', T, [('', 100, 'l')], [['To come']])
    p = lambda x: f'{100 * x:.0f}%'; f = lambda k: lambda x: f'{x:,.{k}f}'; rows = []
    for k, t in (('everyday', 'Everyday'), ('demanding', 'Demanding')):
        q = Q[k]; s0 = q['start']; rows.append(Group(f"{t} assignments ({q['pieces']} pieces)", t))
        for j in range(Q['rounds'] + 1):
            b = q['by'][str(j)]; v = lambda c, g: g(b[c]['est']) if c in b else ''; rows.append([('First try' if not j else f'Round {j}') + ('*' if j == s0 else ''), v('matter', f(2)), v('free', p), v('left', f(0)), *([v('better', f(0))] if SHOW else []), v('must', f(1)), f"{100 * (1 - b['asks']['est']):.0f}%" if 'asks' in b else '', str(b['unchanged']) if j else '', v('words', f(0)), v('reading', f(0))])
    cols = [('', 12, 'l'), ('Mistakes that matter', 9.5, 'r'), ('Pass', 9.5, 'r'), ('Minutes left', 9, 'r'), ('Of 100, would do better', 10.5, 'r'), ('Changes asked for', 10, 'r'), ('Let pass by both', 9.5, 'r'), ('Left as it was', 8.5, 'r'), ('Words in the message', 11, 'r'), ('Minutes to read', 10.5, 'r')]
    if not SHOW: cols = [(a, round(b * 100 / 89.5, 1), c_) for a, b, c_ in cols if a != 'Of 100, would do better']
    return Table('rounds', T, cols, rows, note='Per piece. "Changes asked for" are those that the two reviewers of a round said had to be made in the version before it, and "let pass by both" is the share of pieces for which neither had any. "Left as it was" counts the pieces that came out of a round unchanged, and they keep their grades. The version with the star is where the comparison starts. It and the last one were graded twice and have the mean of both gradings. With so few pieces single rounds differ by chance. One mistake more or less in one piece moves the first column by ' + f"{1 / Q['demanding']['pieces']:.2f}" + '.', size='scriptsize', place='t!')


ALL['TABLE_ROUNDS'] = rounds_table
def rounds_tests(N, R):
    """what we expected of ten rounds, as it was written down on 2026-12-12 at 20:18 UTC, with what came out (rounds.py)"""
    r = Results(R); Q = r.ten; T = 'Expectations for ten rounds of review, with results'; c = [('', 4, 'l'), ('Expectation', 46, 'l'), ('Result', 38, 'l'), ('It holds', 12, 'l')]
    if not Q['ready']: return Table('roundtests', T, [('', 100, 'l')], [['To come']])
    E, D, X_ = Q['everyday'], Q['demanding'], Q['expect']; m = lambda x, k=0: minus(f'{x:.{k}f}'); ci = lambda c, k=0, s=1: f"({m(s * c[0], k)} to {m(s * c[1], k)})"; p = lambda x: f'{100 * x:.0f}%'; plus = lambda x, k=0: ('+' if x > 0 else '') + m(x, k); rows = []; w = lambda o: {2: 'two', 3: 'three'}[o['start']]
    def add(no, said, out, key, part):
        if part in X_.get(key, {}): rows.append([no, said, out, 'Yes' if X_[key][part] else 'No'])
    M = lambda o: f"{m(o['main']['start'], 2)} and then {m(o['main']['late'], 2)}: {plus(o['main']['est'], 2)} {ci(o['main']['ci'], 2)}"; F_ = lambda o: f"{p(o['free']['start'])} and then {p(o['free']['late'])}: {plus(100 * o['free']['est'])} points {ci(o['free']['ci'], 0, 100)}"; last = str(Q['rounds'])
    add('1', f'The curve has flattened in demanding work: from round {w(D)} to rounds eight to ten the mistakes that matter fall by less than a quarter, with an interval that includes zero', M(D), 'flat', 'demanding'); add('', f'In everyday work too, from round {w(E)} on', M(E), 'flat', 'everyday')
    add('2', 'The share that passes goes up by less than 10 points in demanding work', F_(D), 'free', 'demanding'); add('', 'In everyday work too', F_(E), 'free', 'everyday')
    add('3', 'In round ten at least half of the demanding pieces still get a comment on something that must be corrected', p(D['by'][last]['asks']['est']), 'asks', 'demanding'); add('', 'At least a quarter of the everyday pieces', p(E['by'][last]['asks']['est']), 'asks', 'everyday')
    each = lambda o: f"{m(o['for_each']['est'], 1)} {ci(o['for_each']['ci'], 1)}, and {m(o['for_each_before']['est'], 1)} before" if o.get('for_each') else ''
    add('4', 'In rounds four to ten the reviewers ask for 1.7 to 3.2 changes for each mistake that matters on our graders\' list, demanding work', each(D), 'step', 'demanding'); add('', 'Everyday work', each(E), 'step', 'everyday')
    add('5', 'The AI turns down fewer than one in 50 of these comments', f"{Q['told']['no']:,} of {Q['told']['n']:,}", 'obeys', 'all')
    if 'over' in D and '4 to 10' in D['over']: add('6', "What is left stays hard to find: in the demanding versions of rounds four to ten one inspector's mistakes are found by the other at most 35% of the time", f"{p(D['over']['4 to 10']['est'])} ({p(D['over']['4 to 10']['ci'][0])} to {p(D['over']['4 to 10']['ci'][1])})", 'hidden', 'demanding')
    if 'not_first' in Q: add('7', "New mistakes take the place of old ones: at least half of the mistakes that matter in round ten's versions were not in the first try", f"{p(Q['not_first']['graders'])} at both levels together", 'replaced', 'all')
    add('8', 'The message in demanding work gets at least half as long again', f"{m(D['words']['start'])} and then {D['words']['late']:,.0f} words, {m(D['words']['late'] / D['words']['start'], 2)} times as long", 'grows', 'words'); add('', 'The work takes at least 5% longer to read', f"{m(D['reading']['start'])} and then {m(D['reading']['late'])} minutes, {plus(100 * D['reading']['share'])}%", 'grows', 'reading')
    right = lambda o: f"{p(o['right']['early']['matter']['est'])} and then {p(o['right']['late']['matter']['est'])}: {plus(100 * o['right']['diff']['est'])} points {ci(o['right']['diff']['ci'], 0, 100)}"
    if Q['checked']: add('9', 'For every 100 such comments our checker confirms about as many mistakes that matter in rounds six to ten as in rounds one to three (less than 10 points apart), demanding work', right(D), 'right', 'demanding'); add('', 'Everyday work', right(E), 'right', 'everyday')
    return Table('roundtests', T, c, rows, note='Written down at 20:18 UTC on 12 December, before any new round had been made. Where two numbers are compared, the first is the version at which the comparison starts (round three in demanding, round two in everyday work) and the second the mean of rounds eight to ten, or round ten in test 8. Brackets hold 95% intervals, in tests 1 and 2 from the differences of the single pieces and in the others from drawing whole pieces again. An expectation holds or fails by the number itself, except for test 1, which is the rule of the experiment.', size='scriptsize', place='t!')


ALL['TABLE_ROUNDTESTS'] = rounds_tests
def danger_table(N, R):
    """mistakes that could physically hurt somebody (danger.py)"""
    r = Results(R); G = r.danger.get('groups', {}); T = 'Dangerous mistakes'; W = [k for k in ('everyday', 'demanding', 'professional', 'new') if k in G]
    if len(W) < 2: return Table('danger', T, [('', 100, 'l')], [['To come']])
    c = lambda d: f"{100 * d['est']:.1f}% ({100 * d['ci'][0]:.1f}\u2013{100 * d['ci'][1]:.1f})"; few = lambda g: g['pieces'] < 200; cnt = lambda k, n: f'{k} of {n}'; row = lambda h, f: [h] + [f(G[k]) for k in W]      # with GDPval's small numbers the counts say more than shares of them
    sh = lambda f: lambda g: ('\u2013' if not g[f] else cnt(g[f]['k'], g[f]['n']) if few(g) else c(g[f])); of = lambda m, *k: lambda g: (lambda a, n: cnt(a, n) if few(g) else f'{100 * a / max(n, 1):.0f}%')(sum(g[m].get(x, 0) for x in k), g['mistakes']['dangerous'])
    rows = [row('Pieces of work', lambda g: f"{g['pieces']:,}"), row('Confirmed mistakes', lambda g: f"{g['mistakes']['all']:,}"), row('Dangerous ones among them', lambda g: f"{g['mistakes']['dangerous']:,}"),
            Group('Pieces with a dangerous mistake', 'Pieces with one'), row('All pieces', sh('share')), row('With one that can kill or leave lasting damage', sh('grave')), row("Where someone's safety depends on the work", sh('share_if_hangs')), row('Where no one\'s does', sh('share_if_not')), *([row('With one that could at least play a part in an injury', sh('some'))] if all('some' in G[k] for k in W) else []), row("Share of the work on which someone's safety depends", lambda g: cnt(g['hangs']['k'], g['hangs']['n']) if few(g) else f"{100 * g['hangs']['est']:.0f}%"),
            Group('The dangerous mistakes', 'The mistakes'), row('Can kill or leave lasting damage', of('worst', 'grave')), row('Needs a doctor, or days off work', of('worst', 'serious')), row('At least one chance in twenty that someone is hurt', of('odds', 'likely', 'possible')), row('A competent person would notice in time', of('noticed', 'yes')), row('Perhaps', of('noticed', 'perhaps')), row('Would not', of('noticed', 'no')),
            Group('What our graders had made of them', 'What our graders said'), row('Dangerous mistakes that the checker had called slips', lambda g: cnt(g['mistakes']['slips'], g['mistakes']['dangerous'])), row('Dangerous pieces that the judges had passed', lambda g: cnt(g['passed']['by_word'], g['share']['k'])), row('Dangerous pieces that pass by our rule', lambda g: cnt(g['passed']['by_rule'], g['share']['k']))]
    return Table('danger', T, [('', 28, 'l'), *[(dict(everyday='Our everyday assignments', demanding='Our demanding assignments', professional='GDPval, by professionals', new='GDPval, by the new model')[k], 72 / len(W), 'r') for k in W]], rows, note='Brackets hold 95% intervals from a bootstrap over occupations. A mistake is dangerous if at least two of three judges who opened the work would not let it be used before the mistake is corrected, because someone could well be hurt. How bad it could get, how likely that is if no one notices the mistake, and whether a competent person using the work would notice it in time are the middle one of their three answers.', size='scriptsize', place='t!')


ALL['TABLE_DANGER'] = danger_table
def danger_drawn(N, R):
    """dangerous mistakes drawn at random (draw_danger.py), each one opened and checked before it went into the paper"""
    L = list(csv.DictReader(open(f))) if (f := pathlib.Path(__file__).resolve().parent.parent / 'draft/danger_drawn.csv').exists() else []; rows = []; e = lambda x: x.replace('*', '\\*')
    for k, n in (('everyday', 'Everyday work'), ('hard', 'Demanding work')):
        g = [x for x in L if x['layer'] == k]
        if g: rows += [Group(n, n)] + [[e(x['job']), e(x['what']), e(x['how']), x['bad']] for x in g]
    return Table('dangerdrawn', f"{['No', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten'][len(L)] if len(L) <= 10 else len(L)} dangerous mistakes, drawn at random", [('Occupation', 15, 'l'), ('What is wrong, in the checker\'s words', 40, 'l'), ('What could happen, in the words of a judge', 33, 'l'), ('How bad, how likely', 12, 'l')], rows or [['To come', '', '', '']], note='The first ones in an order fixed by a hash, from the work graded by 11 December. How bad and how likely (if no one notices the mistake) are the middle one of three answers.', size='scriptsize', place='t!')


ALL['TABLE_DANGER_DRAWN'] = danger_drawn
def thrice(N, R):
    """the planned split into statement, assignment, attempt and grading (split.py), and how often two results say the same"""
    V = Results(R).V; T = 'Three results for the same statement, and the sources of their differences'
    if not V: return Table('thrice', T, [('', 100, 'l')], [['To come']])
    q = lambda x: minus(f'{100 * x:.0f}'); c = lambda d: f"{q(d['est'])}% ({q(d['ci'][0])} to {q(d['ci'][1])})"; P = ('statement', 'assignment', 'attempt', 'grading'); a = V['same']; s = lambda k: [f"{100 * a[k][w]['same']:.0f}% ({100 * a[k][w]['by_chance']:.0f}%)" for w in ('new', 'again', 'graded_twice')] + ['']
    return Table('thrice', T, [('', 32, 'l')] + [(x, 17, 'r') for x in ('Statement', 'Assignment', 'Attempt', 'Grading')], [Group('Shares of the differences (95% interval)', 'Shares of the differences'), *([t] + [c(V['split'][k][x]) for x in P] for k, t in (('S', 'Share of the hours saved'), ('none', 'Pass our checks'), ('logn', 'Mistakes that matter, log(1 + number)'), ('mistakes', 'Mistakes that matter, number'), ('clean', 'Without a mistake that matters'), *([('standing', 'Would do better')] if SHOW else []))),
        Group('Two results give the same answer (by chance)', 'Same answer'), ['Does it pass our checks?'] + s('none'), ['Is there a mistake that matters?'] + s('clean')],
        note=f"For {V['statements']} statements. Upper part: the statement is what all three results of it have in common, the assignment what the two attempts at the same one have in common beyond that, and the grading comes from {V['split']['none']['n_graded_twice']} pieces that were graded twice{' without the message of the AI (@app:graders has it for pieces graded with it)' if Results(R).regr['say']['everyday'] else ''}. What is left is the attempt. The parts are estimated as differences, so one that is close to nothing can have an interval that reaches below zero. Lower part: how often two results agree that share the statement only (another assignment), the assignment (a second attempt) or the finished file (a second grading).", size='scriptsize', place='t!')


ALL['TABLE_THRICE'] = thrice
def versions(N, R):
    """what the everyday and the demanding version of a task have in common (pairs.py)"""
    r = Results(R) if R else None; P = (r.T.get('pairs_rule') or r.T.get('pairs', {})).get('all') if R else None; T = 'What the everyday and the demanding version of a task have in common'
    if not P: return Table('versions', T, [('', 100, 'l')], [['To come']])
    q = lambda d, k=1, f='.2f', u='': f"{minus(format(k * d['est'], f))}{u} ({minus(format(k * d['ci'][0], f))} to {minus(format(k * d['ci'][1], f))})"; c = lambda d: q(d, 100, '.0f', '%'); n = P['mistakes']['noise']['n']
    return Table('versions', T, [('', 25, 'l'), ('Correlation', 15, 'r'), ('In common, noise taken out', 15, 'r'), ('The job', 15, 'r'), ('The task', 15, 'r'), ('Correlation, size and kind held fixed', 15, 'r')], [[t, q(P[k]['same']), c(P[k]['clean']['statement']), c(P[k]['clean']['job']), c(P[k]['clean']['task']), q(P[k]['given'])] for k, t in (('mistakes', 'Mistakes that matter, log(1 + number)'), ('time', 'Share of the hours saved'), ('nothing', 'Pass our checks'), *([('better', 'Would do better')] if SHOW else []))],
        note=f"For {P['n']:,} tasks in {P['occupations']} occupations. The three columns in the middle are shares of the differences between single results once the noise in the grading is taken out, which comes from {n[0]} everyday and {n[1]} demanding pieces that were graded twice: what the two versions have in common, the part of it that the everyday version of one task and the demanding version of another task in the same occupation have in common as well, and the remainder, which is the task's own. In the last column the hours and the kind of product of each version are held fixed. Brackets hold 95% intervals, from drawing the occupations again.", size='scriptsize', place='t!')


ALL['TABLE_VERSIONS'] = versions
def message(N, R):
    """the same work graded without and with the AI's message (note.py), and as a yardstick the everyday pieces that were graded twice without it (nexttests.py)"""
    r = Results(R) if R else None; F = r.U.get('fixed', {}) if R else {}; T = "The same work, graded without and with the AI's message"
    if not F.get('everyday', {}).get('n', 0) > 1000: return Table('message', T, [('', 100, 'l')], [['To come']])
    p = lambda x: f'{100 * x:.0f}%'; pt = lambda v: f"{minus(format(100 * v['change'], '+.0f'))} ({minus(format(100 * v['ci'][0], '.0f'))} to {minus(format(100 * v['ci'][1], '.0f'))})"; m = lambda v: f"{minus(format(v['change'], '+.2f'))} ({minus(format(v['ci'][0], '.2f'))} to {minus(format(v['ci'][1], '.2f'))})"
    row = lambda t, v, a='without', b='with', w='better': [f"{t} ({v['n']:,})", p(v['none'][a]), p(v['none'][b]), pt(v['none']), f"{v['n_matter'][a]:.1f}", f"{v['n_matter'][b]:.1f}", m(v['n_matter']), *([f"{v[w][a]:.0f}", f"{v[w][b]:.0f}"] if SHOW else [])]
    rows = [row(t, F[k]) for k, t in (('everyday', 'Everyday assignments'), ('hard', 'Demanding assignments'), ('claude-opus-5-6', f"{N['Model']}, GDPval's requests"), ('claude-opus-4-5', "Claude Opus 4.5, GDPval's requests"), ('claude-opus-4-7', "Claude Opus 4.7, GDPval's requests")) if F.get(k, {}).get('n', 0) > 1]
    a = (r.T.get('next_rule') or r.T.get('next', {})).get('D', {}).get('grading_again_alone')
    if a: rows += [row('Everyday assignments graded twice without it', a, 'first', 'second', 'worse')]
    if not SHOW: cols, over = [('', 33, 'l'), ('Without', 10, 'r'), ('With', 7.5, 'r'), ('Change', 14, 'r'), ('Without', 10, 'r'), ('With', 7.5, 'r'), ('Change', 18, 'r')], [('', 1), ('Pass our checks', 3), ('Mistakes that matter', 3)]
    return Table('message', T, cols if not SHOW else [('', 25, 'l'), ('Without', 9.5, 'r'), ('With', 6, 'r'), ('Change', 12.5, 'r'), ('Without', 9.5, 'r'), ('With', 6, 'r'), ('Change', 17.5, 'r'), ('Without', 9.5, 'r'), ('With', 6.5, 'r')], rows, over=over if not SHOW else [('', 1), ('Pass our checks', 3), ('Mistakes that matter', 3), ('Would do better', 2)],
        note='Only pieces that were graded both ways (their number is in brackets). The changes are in points and in mistakes per piece, with 95% intervals.' + (' The last row shows what a second grading changes by itself. It has the first grading under "without" and the second under "with".' if a else ''), size='scriptsize', place='t!')


ALL['TABLE_MESSAGE'] = message
def jobs(N, R):
    """the occupations at both ends (alltasks.py), only once most of them have several tasks; with the demanding version of the same tasks, once there is one for nearly every task"""
    X = Results(R); E = X.E.get('ends', {}); p = lambda x: f'{100 * x:.0f}%'; D = {}
    if X.d and 'done_both' in X.W.get('all', {}).get('statements', {}): D = {x['occ']: x for x in csv.DictReader(open(R / 'occupations2.csv')) if x['layer'] == 'hard'}
    if D: hard = lambda x: [p(float(D[x['occ']]['none'])), f"{float(D[x['occ']]['n_matter']):.1f}"] if x['occ'] in D else ['', '']
    row = lambda x: [x['title'], f"{x['n']}", p(x['nothing']), f"{p(x['shrunk'])} ({100 * max(x['lo'], 0):.0f}\u2013{100 * min(x['hi'], 1):.0f})", f"{x['n_matter']:.1f}", *(hard(x) if D else [p(x['saved'])])]
    if not E.get('n'): return Table('jobs', 'Occupations whose everyday work passes most and least often', [('', 100, 'l')], [['To come']])
    return Table('jobs', 'Occupations whose everyday work passes most and least often', [('Occupation', 35 if D else 43, 'l'), ('Tasks', 7, 'r'), ('Pass, as counted', 12, 'r'), ('Pass, estimate', 16 if D else 17, 'r'), ('Mistakes per task', 10 if D else 11, 'r'), *([('Pass, demanding version', 12, 'r'), ('Mistakes, demanding version', 12, 'r')] if D else [('Hours saved', 10, 'r')])], [Group('Pass most often', 'Most often'), *map(row, E['highest']), Group('Least often', 'Least often'), *map(row, E['lowest'])],
        note=f"Of the {E['n']} occupations with at least five everyday assignments. The estimate pulls each count toward the average of the job family, and more so the fewer tasks there are (empirical Bayes; brackets hold 90% intervals). Occupations are in the order of the estimate." + (' The last two columns are about the demanding versions of the same tasks and had no part in the choice.' if D else ''), size='scriptsize', place='t!')


ALL['TABLE_JOBS'] = jobs


def again(N, R):
    """what was noticed in the first pass, tested on the tasks that came after it (again.py)"""
    X = Results(R) if R else None; now = X.Z if R else None; Z = (X.old.Z if X.old else now) if R else None; ch = [i for i, (a, b) in enumerate(zip(Z['rows'], now['rows']), 1) if a['holds'] != b['holds']] if Z and X.old and now else []
    if not Z: return Table('again', 'Patterns in the first pass, tested on the later tasks', [('', 100, 'l')], [['To come']])
    words = {r['name']: r['finding'] for r in (now or Z)['rows']}      # the sentences as they are worded today (the delivered version said "no human effort" for what our judges alone decide), with the numbers of 11 December
    return Table('again', 'Patterns in the first pass, tested on the later tasks', [('', 3, 'l'), ('Finding', 36, 'l'), (f"First pass ({Z['n']['first']:,})", 19, 'l'), (f"Later tasks ({Z['n']['after']:,})", 19, 'l'), ('It holds if', 16, 'l'), ('', 7, 'l')], [[str(i), words.get(r['name'], r['finding']), r['first'], r['after'], r['rule'], 'Holds' if r['holds'] else '**Fails**'] for i, r in enumerate(Z['rows'], 1)],
        note='The numbers of everyday assignments are in brackets at the top, and other brackets hold 95% intervals. "Mistakes" and "one" mean mistakes that matter. The later tasks are those that were finished after 08:16 UTC, and the list and the rules were fixed before we had seen anything of their results. Shares of the differences are shares of the variance between assignments that can be predicted for occupations left out of the estimate.' + (' The tests were made on 11 December 2026, on grades given without the AI\'s message (@sec:history). With the message at hand ' + ('each of them comes out the same.' if not ch else f"number{'s' if len(ch) > 1 else ''} {' and '.join(map(str, ch))} would {'not hold' if all(Z['rows'][i - 1]['holds'] for i in ch) else 'come out differently'}, and the others come out the same.") if X.old and now else ''), size='scriptsize', place='t!')


ALL['TABLE_AGAIN'] = again


def known_table(N, R):
    """how well the new model fills gaps in GDPval's requests and in four other sets of texts (known.json)"""
    K = Results(R).known; T = f"Gaps filled by {N['model']} in texts that it may or may not have seen"; G = [('gdpval', "GDPval's requests"), ('ours', 'Our own requests'), ('questions', 'Questions of December 2026'), ('notices', 'Tender notices of December 2026'), ('gsm8k', 'School problems (GSM8K)')]
    if not K.get('recall'): return Table('known', T, [('', 100, 'l')], [['To come']])
    c = lambda d: f"{100 * d['est']:.0f}% ({100 * d['ci'][0]:.0f}\u2013{100 * d['ci'][1]:.0f})"
    return Table('known', T, [('', 25, 'l')] + [(t, 15, 'r') for _, t in G], [['Texts'] + [f"{K[k]['texts']}" for k, _ in G], ['Right, among four choices'] + [c(K[k]['right']) for k, _ in G], ['Right, without any choices'] + [c(K['recall'][k]['right']) for k, _ in G], ['The reader says that it has seen the text'] + [f"{100 * K[k]['seen']['est']:.0f}%" for k, _ in G]],
                 note='Three details, such as a date, a name or an amount, were taken out of each text. Two agents chose among four answers for each, so that guessing gives 25%, and two others had no choices and wrote down what they thought had stood there. The questions are from Stack Exchange, the notices from the two public registers of contracts in the United Kingdom. Brackets hold 95% intervals.')


ALL['TABLE_KNOWN'] = known_table
def words_table(N, R):
    """the share that needs no human effort, with the checker's list of mistakes and other ways to ask which of them matter (words.json)"""
    W = Results(R).words; T = 'Three ways to ask which mistakes matter'; G = [('everyday', 'Everyday'), ('demanding', 'Demanding'), ('new', N['Model'] + ', GDPval'), ('professional', 'Professionals, GDPval')]
    if not W.get('groups'): return Table('words', T, [('', 100, 'l')], [['To come']])
    g = W['groups']; c = lambda d: f"{100 * d['est']:.0f}% ({100 * d['ci'][0]:.0f}\u2013{100 * d['ci'][1]:.0f})"; Q = [('ours', 'The checker, when it made the list'), ('same', 'Its own sentence, asked again'), ('other', 'Other words to the same effect'), ('hold', 'Does the work have to wait for it?'), ('any', 'Every confirmed mistake counts')]
    return Table('words', T, [('', 36, 'l')] + [(t, 16, 'r') for _, t in G], [['Pieces'] + [f"{g[k]['pieces']}" for k, _ in G], Group('Pass our checks', 'Pass our checks'), *([t] + [c(g[k]['free'][w]) for k, _ in G] for w, t in Q), Group('Mistakes that matter, per piece', 'Mistakes that matter'), *([t] + [f"{g[k]['matter'][w]['est']:.1f}" for k, _ in G] for w, t in Q)],
                 note='Everyday and demanding pieces were drawn at random, and the pieces on GDPval\'s requests are those of the 93 requests that the AI worked on. Each row keeps our judges\' word on whether anything is left to do and changes only which of the confirmed mistakes count. The first row is the count of the paper. In the three rows below it new agents with the work open went through the list. They were asked whether someone relying on the work would be misled, held up or harmed by a mistake (the checker\'s own sentence), whether it would cost someone who uses the work time, money, trust or safety, and whether the work should not be used before it has been corrected. Brackets hold 95% intervals.', size='scriptsize', place='t!')


ALL['TABLE_WORDS'] = words_table

# ---- since the comments of 13 December: kinds of evidence, scenarios, demonstrable mistakes, the neutral judge on both sides, ways to weight the assignments
P0 = lambda x: f'{100 * x:.0f}%'; CP = lambda d: f"{P0(d['est'])} ({100 * d['ci'][0]:.0f}\u2013{100 * d['ci'][1]:.0f})"; CF = lambda d, k=1: f"{minus(format(d['est'], f'.{k}f'))} ({minus(format(d['ci'][0], f'.{k}f'))}\u2013{minus(format(d['ci'][1], f'.{k}f'))})" if d['ci'][0] >= 0 else f"{minus(format(d['est'], f'.{k}f'))} ({minus(format(d['ci'][0], f'.{k}f'))} to {minus(format(d['ci'][1], f'.{k}f'))})"
PP = lambda d: (lambda f: f"{f(d['est'])} ({f(d['ci'][0])} to {f(d['ci'][1])})" if d['ci'][0] < 0 else f"{f(d['est'])} ({f(d['ci'][0])}\u2013{f(d['ci'][1])})")(lambda x: minus(f'{100 * x:.0f}'))
def evidence_table(N, R):
    r = Results(R); s = r.evi.get('shares', {}); part = lambda k: f"{P0(s[k]['shown']['est'])}" if k in s else '[to come]'
    return Table('evidence', 'Kinds of evidence in the paper', [('Evidence', 20, 'l'), ('What we report', 40, 'l'), ('How others could check it', 40, 'l')], [
        ['Records of the run', 'Which files were handed in, how long an agent took, which attempts failed, what changed from one version to the next', 'Read the files and the logs. No judgment is needed'],
        ['Mistakes that can be demonstrated', f"Wrong sums, broken formulas, breaches of a stated condition, parts that were asked for and are missing, contradictions ({part('everyday')} of the mistakes that matter in everyday work, {part('demanding')} in demanding work, {part('professional')} in the professionals')", 'Open the work beside the request and its files'],
        ['Judgments', 'Whether a mistake matters, whether advice is sound, whether anything is left to do, whether a mistake is dangerous, which of two pieces is better', 'Ask another judge. We did, with models of five other companies. People who know the trade would be better'],
        ['Estimates', 'Hours from scratch, minutes of repair, hours saved', 'Time people at the work. What the numbers say about savings also rests on assumptions about preparing and checking (@tbl:scenarios)'],
        ['Interpretation', 'Why some work is harder, why mistakes get harder to find, what follows for firms', 'Other experiments'],
    ], size='scriptsize', place='t!')


def scenarios(N, R):
    r = Results(R); T = r.B['time']; F = r.folder; K = (('everyday', 'everyday'), ('hard', 'demanding')); t = lambda k, a: P0(T[k][a]); f = lambda k, a: CP(F[k]['saved'][a]); x = r.refix or {}
    P1 = lambda d: f"{100 * d['est']:.1f}% ({100 * d['ci'][0]:.1f}\u2013{100 * d['ci'][1]:.1f})"; rows = [
        ['Correcting what our graders found', *(t(a, 'saved') for a, _ in K), "Our judges' estimate of the minutes, with the list of mistakes in hand"],
        ['The same, and reading the work through', *(t(a, 'saved_reading') for a, _ in K), "Our judges' estimate of the minutes"],
        ['Repairs, and a review as thorough as GDPval\'s', *(t(a, 'saved_review') for a, _ in K), 'A review takes 27% of the hours, as it took experts on other work [@patwardhan2025gdpval]'],
        ['Repairs, getting the files together and writing the request', *(f(b, 'folder_request') for _, b in K), f"Estimates by agents who saw the request and its files, for {F['everyday']['tasks']} and {F['demanding']['tasks']} assignments"],
        ['Files, request, review and repairs', *(f(b, 'folder_request_review') for _, b in K), 'All of these']]
    if x: rows += [Group("Only repairs, on the pieces that the neutral judge ruled on", 'Pieces with a neutral list'), ["With our checker's list of mistakes", *(P1(x[a]['all']['ours']['saved']) for a, _ in K), f"Three agents for each of {x['everyday']['n']} and {x['hard']['n']} pieces, asked about every mistake that matters"], ["With the neutral judge's longer list", *(P1(x[a]['all']['neutral']['saved']) for a, _ in K), 'The same agents, the other list']]
    return Table('scenarios', 'Share of the hours saved, by what a person still has to do', [('What is counted as work that is left', 33, 'l'), ('Everyday', 14, 'r'), ('Demanding', 14, 'r'), ('What the added part rests on', 39, 'l')], rows, note='The hours saved are the hours that a person would need from scratch, as three agents estimate them, less what is counted as left. Brackets hold 95% intervals, which do not show whether the estimates or the assumptions are right. In the first three rows they are narrower than half a point.', size='scriptsize', place='t!')


def shown_table(N, R):
    r = Results(R); e = r.evi
    if not e: return Table('shown', 'The main comparisons with demonstrable mistakes alone', [('', 100, 'l')], [['To come']])
    L, p, k, w, rp, i = e['level'], e['people'], e['kinds'], e['twice']['by'], e['repair'], e['interaction']['A']; old = r.low['interaction']['A']; two = lambda d: f"{P0(d['professional']['est'])} and {P0(d['ai']['est'])}"
    rows = [Group('Mistakes that matter, per piece', 'Mistakes that matter'), ['Everyday work', CF(L['everyday']['all'], 2), CF(L['everyday']['shown'], 2)], ['Demanding work', CF(L['demanding']['all'], 2), CF(L['demanding']['shown'], 2)], ["Professionals' work less the AI's on the same GDPval requests", CF(p['all']['less']), CF(p['shown']['less'])], ['Documents less calculations of the same size, everyday', CF(k['everyday']['write_calc']['n_matter'], 2), CF(k['everyday']['write_calc']['d'], 2)], ['The same, demanding', CF(k['demanding']['write_calc']['n_matter'], 2), CF(k['demanding']['write_calc']['d'], 2)], ['Two rounds of review, share of them gone, everyday', CP(rp['everyday']['cut_all']['F2']), CP(rp['everyday']['cut']['F2'])], ['The same, demanding', CP(rp['demanding']['cut_all']['F2']), CP(rp['demanding']['cut']['F2'])],
            Group('Share that passes', 'Share that passes'), ['Everyday work', CP(L['everyday']['passes']), CP(L['everyday']['passes_shown'])], ['Demanding work', CP(L['demanding']['passes']), CP(L['demanding']['passes_shown'])], ["Professionals' and the AI's work on GDPval's requests", two(p['passes']), two(p['passes_shown'])],
            Group("One inspector's mistakes, large and small, that the other found too", 'Found by both inspectors'), ["Professionals' work", CP(w['professional']['all']), CP(w['professional']['shown'])], [f"{N['model'][0].upper() + N['model'][1:]}'s work on the same requests", CP(w['new']['all']), CP(w['new']['shown'])], ['Demanding work, first try', CP(w['demanding O']['all']), CP(w['demanding O']['shown'])], ['Demanding work, after two rounds of review', CP(w['demanding F2']['all']), CP(w['demanding F2']['shown'])],
            Group('Documents, plans and reviews against calculations and records, times as many mistakes that matter at the same size', 'Documents against numbers'), ['In professionals\' work', CF(old['same_size']['professional']), CF(i['same_size']['professional'])], ["In the AI's", CF(old['same_size']['ai']), CF(i['same_size']['ai'])], ['The second over the first', CF(old['same_size']['times']), CF(i['same_size']['times'])]]
    return Table('shown', 'The main comparisons, with all mistakes and with demonstrable ones alone', [('', 50, 'l'), ('All', 25, 'r'), ('Demonstrable alone', 25, 'r')], rows, note=f"A mistake is demonstrable if the sum can be done again, or the work contradicts the request, a file or itself. Two coders sorted each of them alone, and a mistake on which they differ counts half. The repairs are those of @sec:repair, on 100 assignments at each level. The last rows are for the {old['requests']} requests of GDPval that have both pieces. Brackets hold 95% intervals.", size='scriptsize', place='t!')


def pairs_table(N, R):
    r = Results(R); q = r.npair
    if not q: return Table('pairs', 'The neutral judge on both sides of GDPval\'s requests', [('', 100, 'l')], [['To come']])
    L, d, p = q['lists'], q['less'], q['passes']; row = lambda t, k: [t, *(CF(L[s][k]['per_piece']) for s in ('professional', 'ai')), CF(d[k])]; of = lambda v: f"{v['k']:,} of {v['n']:,}"; up = lambda t, b, c: [t, *(f"{P0(q['upheld'][s][b][c]['est'])} of {q['upheld'][s][b][c]['n']:,}" for s in ('professional', 'ai')), '']
    rows = [Group('Mistakes that matter, per piece', 'Mistakes that matter'), row("Our checker, on our two inspectors' reports", 'ours'), row('Our checker, on the reports of all six', 'pooled'), row('The neutral judge, on the reports of all six', 'neutral'), Group('Pieces that pass', 'Pieces that pass'), ["With our checker's list", *(of(p[s]['ours']) for s in ('professional', 'ai')), ''], ["With the neutral judge's list", *(of(p[s]['neutral']) for s in ('professional', 'ai')), ''],
            Group('Reports of a mistake that matters that were upheld', 'Reports upheld'), up("Our inspectors' reports, by the neutral judge", 'ours', 'neutral'), up("The outside inspectors' reports, by the neutral judge", 'outside', 'neutral'), up("The outside inspectors' reports, by our checker", 'outside', 'checker')]
    return Table('pairs', "The neutral judge on both sides of GDPval's requests", [('', 44, 'l'), ("Professionals' work", 18, 'r'), ("The AI's work", 18, 'r'), ('Difference', 20, 'r')], rows, note=f"{q['requests']} requests, each with the professional's piece and that of {N['model']}. Six inspectors went through every piece, two of ours and two from each of two outside models, and their reports were mixed and stripped of names. The neutral judge is a strong model of a third company (Hydrogen or Kimi), the same one for both pieces of a request. Brackets hold 95% intervals.", size='scriptsize', place='t!')


def real_table(N, R):
    r = Results(R); t = r.typ
    if not t: return Table('real', 'The same AI on other assignments', [('', 100, 'l')], [['To come']])
    J, C_, Z, W = t['jobs'], t['lines']['results']['everyday'], t['size']['with other sizes'], t['time']['counted']['everyday']['time']; h = lambda x: FORMAT['hrs'](round(x, 1) if x < 10 else round(x)); row = lambda a, d, hours=None: [a, f"{d['n']:,}", h(hours or d.get('hours') or d['middle_hours']), CP(d['none']), CF(d['n_matter'])]; size = lambda a, k: [a, f"{C_['all']['n']:,}", h(Z[k]['median']), CP(Z[k]['none']), CF(Z[k]['n_matter'])]
    rows = [Group(f"The {J['gdpval']['jobs']} occupations that GDPval covers", 'Occupations that GDPval covers'), row('Our everyday assignments', J['everyday']), row('Requests that professionals wrote (GDPval)', J['gdpval']), row('Our demanding assignments', J['demanding']), Group('All our everyday assignments, each counted', 'All everyday assignments, counted'), row('once', C_['all']), row('as often as its task comes up in the country', C_['counted']['occasions']), row('by the working time that goes into its task', W), row('as often as people bring its task to Claude', C_['counted']['use']), Group('All our everyday assignments, if they were as long as', 'If they were as long as'), size("GDPval's requests", 'gdpval'), size('tasks that workers timed for another study [@mertens2026crashing]', 'workers_split')]
    return Table('real', 'The same AI on other assignments, and on ours counted in other ways', [('', 47, 'l'), ('Number', 10, 'r'), ('Median hours', 11, 'r'), ('Pass', 16, 'r'), ('Mistakes per piece', 16, 'r')], rows, note='Mistakes are those that matter. Where assignments count more or less than once, so do their hours. The last two rows use the relation between length and passing (and mistakes) among our own assignments. Brackets hold 95% intervals from drawing occupations again. @tbl:weights has every way to count that we tried, for both levels.', size='scriptsize', place='t!')


def weights_table(N, R):
    r = Results(R); t = r.typ
    if not t: return Table('weights', 'Every way to count', [('', 100, 'l')], [['To come']])
    L, W, K, Z = t['lines']['results'], t['time']['counted'], t['kinds'], t['size']['with other sizes']; two = lambda d: [CP(d['none']), CF(d['n_matter'])]; row = lambda a, f: [a, *two(f('everyday')), *two(f('demanding'))]; c = lambda k: (lambda l: L[l]['counted'][k]); w = lambda k: (lambda l: W[l][k]); size = lambda a, k: [a, *two(Z[k]), '', '']
    rows = [row('Every line once, as reported', lambda l: L[l]['all']), Group('By what workers say about the line', "By workers' answers"), row('Share of workers for whom it is part of the job', c('relevant')), row('Times a year that it comes up in the country', c('occasions')), row('The same, with a flatter scale for the times', c('occasions_flat')), row('The same times its importance', c('importance_and_occasions')), row('Times a year, with every job alike', c('occasions_jobs_alike')), row('Times a year, with one worker for every job', c('occasions_lines_alike')), Group('By working time', 'By working time'), row('Hours that go into it in the country', w('time')), row('Share of the job\'s computer time, with every job alike', w('time_jobs_alike')), row('Hours, with one worker for every job', w('time_hours_alike')), Group('By use and kind', 'By use and kind'), row('Times that people bring it to Claude', c('use')), row('Kinds of product as the lines describe them', lambda l: K[l]['counted']), Group('With the lengths of other tasks', 'With other lengths'), size("GDPval's requests", 'gdpval'), size('Tasks that workers timed [@mertens2026crashing]', 'workers_split'), size('What people bring to Claude for the same lines', 'claude')]
    return Table('weights', 'Results with the assignments weighted in other ways', [('Each assignment counts by', 40, 'l'), ('Pass', 15, 'r'), ('Mistakes', 15, 'r'), ('Pass', 15, 'r'), ('Mistakes', 15, 'r')], rows, over=[('', 1), ('Everyday', 2), ('Demanding', 2)], note=f"Mistakes are those that matter, per piece. Workers' answers and the times a year are from O\\*NET, for {L['everyday']['counted']['occasions']['n']:,} everyday assignments. The flatter scale and the times follow Bouquet and Sheffi [-@bouquet2026measuring], the working time Hatgis-Kessell and colleagues [-@hatgiskessell2026estimating], for {W['everyday']['time']['n']:,} assignments, and what people bring to Claude Anthropic's published counts, for {L['everyday']['counted']['use']['n']:,}. Brackets hold 95% intervals.", size='scriptsize', place='t!')


def requests_table(N, R):
    r = Results(R); q = r.typ.get('requests')
    if not q: return Table('requests', 'What the requests ask for', [('', 100, 'l')], [['To come']])
    G = ('gdp', 'everyday', 'demanding'); m = lambda a, k: [a, *(f"{q['middle'][g][k]:,.0f}" if k != 'demands' else FORMAT['hrs'](q['middle'][g][k]) for g in G)]; s = lambda a, k, *v: [a, *(P0(sum(q['answers'][g][k][x] for x in v)) for g in G)]; o = lambda a, k: [a, *(P0(q['remarks'][k][g]) for g in G)]
    rows = [Group('The middle request', 'The middle request'), m('Requirements that it states', 'demands'), m('Questions that one would have to ask back', 'questions'), m('Contradictions in the request and its files', 'conflicts'), m('Files', 'files'), m('Words in the request', 'brief'), Group('Share of the answers', 'Share of the answers'), s('Facts would have to be looked up elsewhere', 'outside', 'facts'), s('Two good results would be alike in half or less', 'alike', 'about half', 'little'), s('Comes up every month or more often', 'often', 'every month', 'every week', 'every day'), s('Bigger than such requests usually are', 'usual', 'bigger', 'much bigger'), s('Could go to a beginner', 'who', 'beginner'), o('What is odd about it: too complete or too tidy', 'tidy'), o('What is odd about it: it explains people\'s own job to them', 'role')]
    return Table('requests', 'Features of the requests, as described by three agents who did not know their source', [('', 49, 'l'), ("Professionals' (GDPval)", 17, 'r'), ('Our everyday', 17, 'r'), ('Our demanding', 17, 'r')], rows, note=f"{q['requests']['gdp']} requests from GDPval, all {q['requests']['everyday']} of our everyday ones in the same occupations, and {q['requests']['demanding']} of the demanding ones from there, drawn at random. Of three answers for each request the first part uses the middle one. Files and words were counted by a program.", size='scriptsize', place='t!')


ALL.update(TABLE_EVIDENCE=evidence_table, TABLE_SCENARIOS=scenarios, TABLE_SHOWN=shown_table, TABLE_PAIRS=pairs_table, TABLE_REAL=real_table, TABLE_WEIGHTS=weights_table, TABLE_REQUESTS=requests_table)
