"""The part of the report about ten rounds, with every number taken from results/more. usage: more_text.py -> Markdown, parts divided by lines '%% name': lead (a bullet for the top), rounds (the section), third (a sentence for the paragraph about round three), trust (a bullet for the last list). text.py puts them in their places. CHART3 stands where the chart goes."""
import csv, json, pathlib, statistics as st, sys
O = pathlib.Path('results/more'); X = json.loads((O / 'results.json').read_text()); P = list(csv.DictReader(open(O / 'pieces.csv'))); C = list(csv.DictReader(open(O / 'comments.csv'))); V = list(csv.DictReader(open(O / 'votes.csv'))); E, D = X['everyday'], X['demanding']
r0 = lambda x: int(x + .5); avg = lambda o, k, a, b: st.fmean(o['rounds'][str(i)][k] for i in range(a, b + 1)); WORD = 'none one two three four five six seven eight nine ten'.split()
half = lambda o: (o['compare']['main']['matter'][2] - o['compare']['main']['matter'][1]) / 2
new = lambda o: r0(100 * avg(o, 'new_mistakes', 8, 10) / avg(o, 'matter', 8, 10)); read = lambda o: o['compare']['main']['reading'][0]
late = lambda lv: len(finished(lv))
finished = lambda lv: {i for i in {p['task_id'] for p in P if p['level'] == lv} if all(float(p['mistakes_that_matter']) == 0 for p in P if p['level'] == lv and p['task_id'] == i and int(p['round']) >= 8)}; matter = lambda i, k: next(float(p['mistakes_that_matter']) for p in P if p['task_id'] == i and int(p['round']) == k)
done = finished('everyday') | finished('demanding'); clean = sum(matter(i, 0) == 0 for i in done); PLANS = '1842 19147 388 5884 6166 15580'.split(); plans = st.fmean(matter(i, k) for i in PLANS for k in (8, 9, 10))   # the three care plans and the three proposals of the sample
wrong = sum(c['right'] == '0' for c in C); last = sum('the last' in v['preference'] for v in V); rev = lambda o, a, b: st.fmean(o['comments'][str(i + 1)]['matter'] for i in range(a, b + 1)); A = {o: X[o]['outside']['terra_alone'] for o in X}; one = lambda lv, k: r0(A[lv][str(k)]['nothing'])
assert .15 < half(E) < .25 and .4 < half(D) < .6 and all(abs(o['compare']['main']['matter'][0]) < .05 and 'flattened' in o['compare']['verdict'] for o in (E, D)) and last == len(V)
print(f"""%% lead
- **Even more rounds hardly help.** On [a sample of 50 tasks](#do-even-more-rounds-help) the curve goes flat after two or three rounds and stays flat to round ten. The old mistakes go, but each revision brings in new ones.
%% rounds
## Do even more rounds help?

CHART3

Hardly. To see whether the curve goes on, 25 everyday and 25 demanding tasks went through ten rounds, with two new reviewers each time and no early stop. By our graders' count nothing more is gained after round two on everyday tasks and round three on demanding ones. The average of rounds eight to ten is the same as then, give or take {half(E):.1f} and {half(D):.1f} mistakes per task. Rounds four to six look a little better on demanding tasks, but that did not last and can be chance. The share that needs no human effort does not rise either ({r0(avg(E, 'free', 2, 2))}% then and {r0(avg(E, 'free', 8, 10))}% in the last rounds on everyday tasks, {r0(avg(D, 'free', 3, 3))}% and {r0(avg(D, 'free', 8, 10))}% on demanding ones), and the work takes {WORD[r0(read(E))]} to {WORD[r0(read(D))]} minutes longer to read.

The old mistakes do go. But each revision adds detail, and the detail brings mistakes of its own. Of those left in rounds eight to ten, {new(E)}% on everyday and {new(D)}% on demanding tasks came in with a revision. I checked twelve of the late ones in the files, drawn at random, and none was in the first try.

The AI also never says no. In these ten rounds the reviewers called {len(C)} changes necessary. Our checker calls one in {WORD[r0(len(C) / wrong)]} of these comments wrong, but the AI turned down none.

Some tasks do get finished. In {late('everyday')} of the 25 everyday and {late('demanding')} of the 25 demanding tasks, our graders found nothing that matters in the last three rounds, though {clean} of these {len(done)} had no such mistake in the first try either. Most are records, calculations, schedules and drawings. The three care plans and three proposals in the sample still had about {WORD[r0(plans)]} mistakes each.

Three examples from the ten rounds:

- **Still worth finding:** the test results of 78 circuit boards were missing, and nobody could say which boards. For eight rounds the note said to hold the whole lot until the tester names them or every board is checked. A reviewer of round nine saw that all 78 lie within 115 consecutive serial numbers, so only those have to be pulled.
- **Going in circles:** a counselor reports a client's drug tests to a court. A reviewer of round one wanted the judge told that three tests are in doubt. In round four a reviewer objected that this gives away confidential medical facts, and it came out. Both reviewers of round five wanted it back, and there it stayed.
- **More careful, less useful:** a controller asked for a firewall review to send to the insurer as it is. In round six a reviewer wanted it sent only after the planned change. Since then the message says not to send it, and our graders counted that as a mistake in every later round.

Judges from other companies see both sides of this. Shown one version alone, GPT-6.1 Terra finds no clear gain after round two either: it says nothing is left to do in {one('everyday', 2)}% of the everyday tasks after round two and {one('everyday', 10)}% after round ten, and in {one('demanding', 2)}% and {one('demanding', 10)}% of the demanding ones. Side by side, though, Terra and a judge from Meta preferred round ten to round two or three in all {len(V)} answers. Our reviewers also find less with time: {rev(D, 3, 3):.1f} mistakes that matter per demanding task after round three, and {rev(D, 7, 9):.1f} after rounds seven to nine. So the work probably keeps getting a little better, but a person who gets it has as much left to do as before.
%% third
The ten rounds on 50 tasks give no reason to change the plan.
%% trust
- The ten rounds rest on 25 tasks of each kind, with one chain of revisions per task. A change of less than a fifth of a mistake per everyday task, or half a mistake per demanding task, can hide in that. The split into old and new mistakes and the reviewers' own count were not planned.""")
print('ALONE', {lv: {k: (a['n'], r0(a['nothing']), r0(a['minutes'])) for k, a in A[lv].items()} for lv in A}, file=sys.stderr)
print('minutes left', [round(avg(E, 'left', *q), 1) for q in ((2, 2), (8, 10))], [round(avg(D, 'left', *q), 1) for q in ((3, 3), (8, 10))], 'reviewers everyday', round(rev(E, 2, 2), 2), round(rev(E, 7, 9), 2), file=sys.stderr)
