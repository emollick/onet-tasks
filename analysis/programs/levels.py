"""The demanding assignments as a data set of their own, in the form that the programs for the everyday ones read, so that every question asked of everyday work is asked of demanding work by the same program.
usage: levels.py <results folder>      writes <results folder>/demanding/ with pieces.csv, times.csv, mistakes.csv, todo.csv, hours.csv and kinds.csv in which the two layers have changed places ("everyday" there means demanding, and the other way round)
What differs: of the demanding pieces graded without the AI's message and then with it, the first grading stands in for a second one (code 2), because hardly any demanding piece was graded twice under the same conditions. The grading noise measured this way contains the effect of the message. Hurried and sabotaged versions are left out (they were all graded without the message, and the everyday ones have enough). No outside judge has seen enough demanding work for the corrections that alltasks.py and whole.py make, so onejob and outside files are not copied."""
import pathlib, shutil, sys, pandas as pd
X = pathlib.Path(sys.argv[1]); Y = X / 'demanding'; Y.mkdir(exist_ok=True); OTHER = {'everyday': 'hard', 'hard': 'everyday'}
for n in ('pieces', 'times', 'mistakes', 'todo', *(['fix'] if (X / 'fix.csv').exists() else [])):
    t = pd.read_csv(X / f'{n}.csv', low_memory=False); h = t.layer == 'hard'; t = t[~(h & (t.variant != 'careful')) & ~(h & t.grading.isin([2, 4]))].copy(); h = t.layer == 'hard'
    t.loc[h & (t.grading == 3), 'grading'] = 2; t['layer'] = t.layer.replace(OTHER)
    if 'msg' in t: t.loc[h, 'msg'] = 0      # so that sample.py takes the two gradings for a pair and does not look for one without the message
    t.to_csv(Y / f'{n}.csv', index=False)
for n in ('hours', 'kinds'): t = pd.read_csv(X / f'{n}.csv', low_memory=False); t['layer'] = t.layer.replace(OTHER); t.to_csv(Y / f'{n}.csv', index=False)
for n in ('partly.json', 'left_out.csv', 'outside_pieces.csv', 'gdpkinds_A.csv', 'gdpkinds_B.csv', 'MEANINGLESS'):
    if (X / n).exists(): shutil.copy(X / n, Y / n)
p = pd.read_csv(Y / 'pieces.csv', low_memory=False); e = p[(p.layer == 'everyday') & (p.grading == 1)]; print(len(e), 'demanding assignments in', e.occ.nunique(), 'occupations;', int(((p.layer == 'everyday') & (p.grading == 2)).sum()), 'of them also graded without the message')
