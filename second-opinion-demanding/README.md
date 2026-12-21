# Demanding tasks, judged by AI models from other companies

[Front page](../README.md)

The work in this repository was graded by copies of the model that did it. This folder holds a second opinion on the demanding tasks, made on 12 December 2026 with judges from other companies. Start with [results.md](results.md).

- [results.md](results.md): what came out, with [a picture](range.png) of the range for "no human effort needed", from strict to lenient graders.
- [plan.md](plan.md): the plan, written before the first answer of an outside judge, and what changed afterwards.
- [checked.md](checked.md): 25 of the neutral judge's mistakes beside what the files say.
- [`first_round.csv`](first_round.csv): one row for each of the first 835 demanding tasks in the run's order, one for nearly every job. Two outside judges were asked about 199 of them. Elsewhere a mistake that matters was confirmed, so a person has to do something whatever a judge says.
- [`demanding.csv`](demanding.csv) and [`everyday_same_tasks.csv`](everyday_same_tasks.csv): one row for each of the 99 tasks drawn at random, in their demanding and in their everyday version, with what each kind of grader says.
- [`reports.csv`](reports.csv): every report of a mistake in the 60 tasks that went to a neutral judge (998 reports by our inspectors and by two outside judges), with the neutral judge's ruling and our own checker's.
- [`neutral_mistakes.csv`](neutral_mistakes.csv): the mistakes that the neutral judge lists for these tasks (495).
- [`votes.csv`](votes.csv): every answer about these tasks, one row each, by the outside judges and by our own.
- [`ranges.json`](ranges.json): all numbers of results.md with their intervals.

All graders are AI models. Nobody has checked their answers by hand, except for the 25 mistakes in checked.md, and that reader runs on the same model as our own graders.
