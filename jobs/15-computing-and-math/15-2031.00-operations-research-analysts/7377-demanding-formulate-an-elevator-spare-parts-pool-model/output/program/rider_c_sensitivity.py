"""Further runs of the Rider C model: range of appropriations, number of ML-84 CPU boards, and changed estimates.

These runs supply the fixed values on the Funds and Sensitivity sheets of the workbook.
Run:  python3 rider_c_sensitivity.py INPUT_FOLDER OUTPUT_FOLDER     (about three minutes)
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
from rider_c_model import Model, LOC, BUDGET, AVAIL, FINAL_BUY

inp, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
m = Model(inp)


def best(model, budget=BUDGET, **kw):
    S = model.solve(budget, **kw)
    return (S, True) if S is not None else (model.solve(budget, need_avail=False, **kw), False)


def row(model, S, **first):
    e = model.evaluate(S)
    return dict(first, cost=model.cost(S), units=int(model.buy(S).sum()), los_hours_per_year=round(e['los'] / 3, 1),
                **{l: round(e['avail'][r].min(), 5) for r, l in enumerate(LOC)})


# 1. Range of appropriations, and the least sum that meets paragraph 2
rows = []
for b in range(85_000, 305_000, 10_000):
    S, met = best(m, b); rows.append(row(m, S, sum_available=b, paragraph2_met=met))
lo, hi = 170_000, 175_000
while hi - lo > 100:
    mid = (lo + hi) // 2
    if m.solve(mid) is None: lo = mid
    else: hi = mid
rows.append(row(m, m.solve(hi), sum_available=hi, paragraph2_met=True))
pd.DataFrame(rows).sort_values('sum_available').to_csv(out / 'range_of_funds.csv', index=False)

# 2. Least sum that gives as few Loss-of-Service Hours as paragraph 4 applied in full
target = m.evaluate(m.paragraph4())['los']; lo, hi = 250_000, 744_000
while hi - lo > 2_500:
    mid = (lo + hi) // 2
    if m.evaluate(m.solve(mid))['los'] <= target: hi = mid
    else: lo = mid
print(f'Paragraph 4 in full costs ${m.cost(m.paragraph4()):,.0f}; the same hours can be had for about ${hi:,.0f}')

# 3. Number of ML-84 CPU boards
on_time, half = Model(inp, phase3_on_time=True), Model(inp, p_final=0.5); rows = []
for q in range(2, 9):
    S, met = best(m, fixed={FINAL_BUY: q})
    rows.append(row(m, S, boards=q, paragraph2_met=met, los_phase3_on_time=round(on_time.evaluate(S)['los'] / 3, 1),
                    los_half_condemned=round(half.evaluate(S)['los'] / 3, 1)))
pd.DataFrame(rows).to_csv(out / 'cpu_boards.csv', index=False)

# 4. Changed estimates: recommended plan kept, then re-solved
S0 = m.solve(); i = m.ix['LC-1108']
recent = ((m.jobs.part_no == 'LC-1108') & (m.jobs.job_date >= '2025-05-01')).sum() / m.U[~m.cars.joining.values, i].sum()
cases = [('Base case', {}), ('Phase 3 cars leave on their target dates', dict(phase3_on_time=True)),
         ('All failure rates 20% higher', dict(rate_mult={'all': 1.2})), ('All failure rates 20% lower', dict(rate_mult={'all': 0.8})),
         ('Failure rates from our record alone', dict(rates=lambda s: np.where(s.n_fail > 0, s.n_fail / s.exposure, s.maker))),
         ("Failure rates from the makers' figures alone", dict(rates=lambda s: s.maker.copy())),
         ('LC-1108 at its rate of the last 12 months', dict(rate_mult={'LC-1108': recent / m.lam[i]})),
         ('Repair and purchase times 20% longer', dict(time_mult=1.2)), ('Repair and purchase times 20% shorter', dict(time_mult=0.8)),
         ('Half of LC-1010 boards condemned', dict(p_final=0.5)), ('One-sixth of LC-1010 boards condemned', dict(p_final=1 / 6)),
         ('Other-cause down hours doubled', dict(down_mult=2.0))]
rows = []
for name, kw in cases:
    x = Model(inp, **kw); S, met = best(x); d = S.sum(1) - S0.sum(1)
    rows.append(dict(row(x, S0, change=name), resolved_los=round(x.evaluate(S)['los'] / 3, 1), resolved_paragraph2_met=met,
                     change_in_units=', '.join(f'{m.P[k]} {d[k]:+d}' for k in np.where(d)[0])))
pd.DataFrame(rows).to_csv(out / 'sensitivity.csv', index=False)
print(f'Results written to {out}')
