# Demanding work, judged from outside

Made 2026-12-12 08:53Z from the plan in plan.md. The work was done by Claude Opus 5.6, and our graders run on the same model.

## In short

1. **On demanding work, a first attempt that needs no human effort is rare, whoever grades.** Our own graders say it for 12% of 835 tasks, and two judges from other companies for 7%. With a neutral judge's list of mistakes it is 0 of 60, so 6% at most. On the everyday versions of these tasks the same three answers are 61%, 51% and 31%. [The picture](range.png) shows all six.
2. **The time saved holds up.** The middle demanding task would take a person 23 hours from scratch by our judges' estimate, and 29 by the outside judges'. After the AI's attempt, our judges leave 27 minutes of work, the outside judges 65, and ours with the neutral judge's list 40. So each of them puts the time saved between 95% and 97%.
3. **The low end is a strict floor.** The neutral judge found a mistake that matters in every one of the 60 tasks, 6 per task on average. The AI agent that wrote this page opened the files for 25 of these mistakes. Two are wrong, 17 are small or open to argument, and six matter. It runs on the same model as our graders, so this is no independent check. [checked.md](checked.md) shows all 25.
4. **Our own graders are somewhat too kind.** On three of these 60 tasks they had left nothing to do and confirmed no mistake that matters. Each of the three has one that a careful colleague would put right.
5. **What to keep in mind.**
   - The tasks were drawn at random, but these 99 turned out harder than most: our graders say "no human effort needed" for 5% of them, against 12% of all. So the low end for all demanding tasks may lie a little above zero.
   - The judges of the demanding versions saw the message that came with the files. The judges of the everyday versions did not. The message makes graders stricter, so the true distance between the two levels is somewhat smaller than it looks here.
   - The same answers also give 48% for everyday work, where this page has 51%: 51% is the share on these 837 tasks, and 48% is the estimate for all 5,324 everyday tasks.
   - All graders are AI models. Only people can say where the line should be.

## The range for "no human effort needed"

Nothing is left to do, and no mistake that matters was confirmed. In brackets: the 95% interval.

|  | Everyday versions | Demanding versions |
|---|---|---|
| **High end**: our graders | 511 of 837: 61% (58% to 64%) | 102 of 835: 12% (10% to 14%) |
| **Middle**: two judges from other companies | 51% (48% to 54%), 837 tasks | 7% (6% to 9%), 835 tasks |
| **Low end**: our judges with the neutral judge's list | 21 of 67: 31% (21% to 42%) | 0 of 60: 0% (0% to 6%) |

The 835 demanding tasks are the first in the run's order, one for nearly every job. The 837 everyday ones are the ordinary versions of the same tasks. In 105 of the demanding tasks our checker confirmed no mistake that matters. Only there can a judge say that no human effort is needed, so only those were put to the outside judges. Both outside judges leave nothing to do on 44 of them, one does on 32 and neither on 29. Judge by judge, the share with nothing left is 38% for DeepSeek V4.1 Flash (69 tasks), 84% for Muse Ember (74 tasks), 48% for GPT-6.1 Terra (67 tasks).

## The small sample in full

The tasks with a ruling by the neutral judge, so every column rests on the same tasks. In brackets: the 95% interval.

**Demanding versions, 60 tasks**

|  | Our graders | Two judges from other companies, with our list | Our judges with the neutral judge's list | Our graders with everybody's reports, checked by us |
|---|---|---|---|---|
| No human effort needed | 3 of 60: 5% (1% to 14%) | 0.8% (0% to 2%) | 0 of 60: 0% (0% to 6%) | 2 of 60: 3% (0% to 12%) |
| Time saved | 97.3% (96.7 to 97.9) | 95.5% (94.7 to 96.2) | 96.2% (95.5 to 96.9) |  |
| Minutes a person still needs, middle task | 25 (20 to 32) | 63 (51 to 91) | 40 (28 to 55) |  |
| Hours from scratch, middle task | 24 (18 to 32) | 31 (25 to 44) | 24 (18 to 32) | 24 (18 to 32) |
| Mistakes that matter, per task | 2.9 (2.5 to 3.3) | same as ours | 6.0 (5.2 to 7.0) | 3.1 (2.6 to 3.6) |
| The judges leave nothing to do, whatever was confirmed | 14 of 60: 23% (13% to 35%) | 3% (0% to 8%) | 14 of 60: 23% (13% to 35%) | 12 of 60: 20% (10% to 30%) |
| Time saved, going only by what the judges leave | 97.7% (97.1 to 98.3) | 95.5% (94.7 to 96.3) | 97.2% (96.4 to 97.8) | 97.3% (96.7 to 97.9) |

**Everyday versions, 67 tasks**

|  | Our graders | Two judges from other companies, with our list | Our judges with the neutral judge's list | Our graders with everybody's reports, checked by us |
|---|---|---|---|---|
| No human effort needed | 39 of 67: 58% (46% to 70%) | 46% (34% to 57%) | 21 of 67: 31% (21% to 42%) | 38 of 67: 57% (45% to 69%) |
| Time saved | 98.9% (98.4 to 99.3) | 98.1% (97.5 to 98.7) | 96.7% (95.5 to 97.8) |  |
| Minutes a person still needs, middle task | 0 (0 to 5) | 5 (0 to 21) | 10 (7 to 15) |  |
| Hours from scratch, middle task | 11 (8 to 14) | 15 (10 to 18) | 11 (8 to 14) | 11 (8 to 14) |
| Mistakes that matter, per task | 0.8 (0.5 to 1.1) | same as ours | 2.3 (1.7 to 2.9) | 1.0 (0.6 to 1.3) |
| The judges leave nothing to do, whatever was confirmed | 54 of 67: 81% (70% to 90%) | 47% (36% to 58%) | 55 of 67: 82% (73% to 91%) | 50 of 67: 75% (64% to 85%) |
| Time saved, going only by what the judges leave | 99.5% (99.2 to 99.8) | 98.2% (97.5 to 98.7) | 99.5% (99.3 to 99.8) | 99.3% (98.9 to 99.6) |

The outside judges answered with our list of mistakes in hand. A mistake that was confirmed counts with the minutes that our judges need to put it right, also where a judge had left nothing to do.

## Whose reports hold up?

The share of the reports that was confirmed. All reports went to the neutral judge and to our checker mixed and without names.

| Reports | Everyday: by the neutral judge | Everyday: by our checker | Demanding: by the neutral judge | Demanding: by our checker |
|---|---|---|---|---|
| Our inspectors, said to matter | 98% of 65 | 94% of 65 | 98% of 218 | 97% of 218 |
| Our inspectors, said to be a slip | 96% of 118 | 98% of 118 | 98% of 191 | 94% of 191 |
| The outside judges, said to matter | 84% of 173 | 46% of 173 | 78% of 413 | 49% of 413 |
| The outside judges, said to be a slip | 64% of 80 | 50% of 80 | 68% of 176 | 40% of 176 |

## Judge by judge, with our list in hand

All tasks on which the judge was asked the quick questions in this sample.

| Judge | Level | Tasks | No human effort needed | Nothing left, whatever was confirmed | Time saved |
|---|---|---|---|---|---|
| GPT-6.1 Terra (OpenAI) | everyday | 69 | 46% | 46% | 98.1% |
| GPT-6.1 Terra (OpenAI) | demanding | 69 | 0% | 0% | 94.6% |
| Muse Ember (Meta) | everyday | 65 | 49% | 52% | 98.4% |
| Muse Ember (Meta) | demanding | 65 | 5% | 11% | 95.8% |
| DeepSeek V4.1 Flash (DeepSeek) | everyday | 64 | 34% | 34% | 97.8% |
| DeepSeek V4.1 Flash (DeepSeek) | demanding | 64 | 0% | 5% | 95.3% |
