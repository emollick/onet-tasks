"""One row for each demanding task of the first round (the first 838 of the run's order that have a result): what our graders say and, where they were asked, what two judges from other companies say. The columns have the names of two_judges.csv where they mean the same.
The outside judges were asked about every task in which our checker confirmed no mistake that matters, and about the 99 tasks of the sample. Elsewhere their columns are empty, and the rule decides alone: no_human_effort_outside is 0.
usage: OUTSIDE_HOME=/mnt/shared/outside/demanding first_round.py      writes first_round.csv there, and compares its averages with ranges.json
       OUTSIDE_HOME=/mnt/shared/outside/everyday_msg first_round.py   the same for the 837 everyday tasks, judged again with the AI's message: all_tasks.csv"""
import csv, json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import outside as O, pieces as P, report as R
from two_judges import FAM
X = {n: json.loads((O.HOME / f'plans/{n}.json').read_text()) for n in ('quick', 'open')}; SET = X['open']['ask'][0][0]; OUT = O.HOME / ('first_round.csv' if SET == 'demanding_msg' else 'all_tasks.csv'); J = {u['task']: u['judges'] for n in X for u in X[n]['units']}; N = {int(i): g for i, g in X['open']['round']['ours'].items()}
AT = ('judge', 'left', 'minutes_left', 'hours_from_scratch', 'time_saved', 'to_do', 'why')
COLS = ['task', 'job', 'soc_code', 'job_family', 'our_mistakes_that_matter', 'our_slips', 'our_votes_nothing_left', 'our_minutes_left', 'our_hours_from_scratch', 'our_time_saved', 'no_human_effort_ours', 'asked_outside', 'outside_votes_nothing_left', 'no_human_effort_outside', *(f'outside_{k}_{c}' for k in (1, 2) for c in AT)]


ours = lambda i: P.grading(f'{SET}/{i}/real')      # our grading with the message, read straight from the archive


def theirs(i):
    v = []
    for j in J.get(i, []):
        d = O.HOME / 'votes' / j / SET / str(i); t, h = R.look(d / 'real/time/t1.json'), R.look(d / 'a/hours/h1.json')
        if t and h: m = P.T.minutes(t, h['hours']); v.append(dict(judge=j, left=t['left'], minutes_left=round(m, 1), hours_from_scratch=h['hours'], time_saved=round(1 - m / h['hours'] / 60, 4), to_do='; '.join(f"{q['what']} ({q['minutes']} min)" for q in t['todo']), why=t['why']))
    return v


def main():
    ids = sorted(N)
    with ThreadPoolExecutor(16) as ex: A, B = list(ex.map(ours, ids)), list(ex.map(theirs, ids))
    rows = []
    for i, a, v in zip(ids, A, B):
        assert (a['big'], int(a['votes'] >= 2)) == (N[i]['big'], N[i]['nothing']), f'our grading of {i} is not the one in the plan'; assert len(v) == len(J.get(i, [])) and (v or a['big']), f'answers are missing for {i}'
        q = P.Piece(f'{SET}/{i}/real').occ; r = dict(task=i, job=q['title'], soc_code=q['code'], job_family=FAM[q['code'][:2]], our_mistakes_that_matter=a['big'], our_slips=a['slips'], our_votes_nothing_left=a['votes'], our_minutes_left=round(a['minutes'], 1), our_hours_from_scratch=a['hours'], our_time_saved=round(1 - a['minutes'] / a['hours'] / 60, 4), no_human_effort_ours=int(a['votes'] >= 2 and not a['big']), asked_outside='yes' if v else 'no', outside_votes_nothing_left=sum(x['left'] == 'nothing' for x in v) if v else '', no_human_effort_outside=0 if a['big'] else sum(x['left'] == 'nothing' for x in v) / len(v))
        for k, x in enumerate(v, 1): r |= {f'outside_{k}_{c}': x[c] for c in AT}
        rows.append(r)
    with open(OUT, 'w', newline='', encoding='utf-8') as f: w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(rows)
    s = json.loads((O.HOME / 'ranges.json').read_text())['first_round']; mean = lambda k: 100 * sum(r[k] for r in rows) / len(rows)
    print(len(rows), 'rows,', sum(r['asked_outside'] == 'yes' for r in rows), 'with two outside judges; no human effort needed: ours', round(mean('no_human_effort_ours'), 2), 'in ranges.json', s['ours']['mean'], '; outside', round(mean('no_human_effort_outside'), 2), 'in ranges.json', s['outside']['mean'])


if __name__ == '__main__': main()
