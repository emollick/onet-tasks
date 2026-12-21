# Everyday tasks, judged by AI models from other companies with the AI's message at hand

[Front page](../README.md)

The work in this repository was graded by copies of the model that did it. On 11 December 2026 judges from other companies gave a second opinion on 837 everyday tasks, one for nearly every job, from the files alone. Since then our graders also see the message that came back with the files (elsewhere in this repository it is called the covering note), and they graded all everyday work again. So the outside judges were asked again on 12 and 13 December 2026, now with the message. This folder holds these second answers beside the first ones. Start with [results.md](results.md).

- [results.md](results.md): what came out, with [a picture](range.png) of the range for "no human effort needed", from strict to lenient graders.
- [plan.md](plan.md): the plan, written before the first of these answers, and what changed afterwards.
- [checked.md](checked.md): the mistakes by which the neutral judge fails tasks that our own graders pass, beside what the files say.
- [`all_tasks.csv`](all_tasks.csv): one row for each of the 837 everyday tasks. Two outside judges were asked about those in which no mistake that matters was confirmed, and about all tasks of the small sample. Elsewhere a mistake that matters was confirmed, so a person has to do something whatever a judge says.
- [`with_message.csv`](with_message.csv) and [`files_alone.csv`](files_alone.csv): one row for each of the 99 tasks drawn at random, with what each kind of grader says with the message, and what it had said from the files alone.
- [`reports.csv`](reports.csv): every report of a mistake in the 59 tasks that went to a neutral judge (507 reports by our inspectors and by two outside judges), with the neutral judge's ruling and our own checker's.
- [`neutral_mistakes.csv`](neutral_mistakes.csv): the mistakes that the neutral judge lists for these tasks (253).
- [`votes.csv`](votes.csv): every answer about these tasks, one row each, by the outside judges and by our own.
- [`ranges.json`](ranges.json) and [`changes.json`](changes.json): all numbers of results.md with their intervals.

All graders are AI models. Nobody has checked their answers by hand, except for the mistakes in checked.md, and that reader runs on the same model as our own graders.
