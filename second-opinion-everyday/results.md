# Everyday work, judged from outside with the AI's message

Made 2026-12-13 07:03Z from the plan in plan.md. The work was done by Claude Opus 5.6, and our graders run on the same model.

## In short

1. **All three figures are now measured in the same way, and they run from 33% to 54%.** Our own graders say that 54% of 837 everyday tasks need no human effort. If two judges from other companies decide, it is 45%. With a neutral judge's list of mistakes it is 33%, on 70 of these tasks. All of them saw the message that came with the files. [The picture](range.png) shows the three figures beside those for demanding work (12%, 7% and 0 of 60).
2. **From the files alone the same three figures had been 61%, 51% and 31%.** The first two are about 7 points lower now. The third has moved by no more than chance can explain. The drop comes from our checker: with the message at hand it confirms a mistake that matters in 382 of the 837 tasks, before in 317. What the judges leave to do has hardly changed, neither with ours nor with the outside ones.
3. **The judges from other companies are 9 points stricter than ours.** The first time it was 10.
4. **The time saved holds up.** On the 70 tasks every kind of grader puts it between 97% and 98%. This counts the work that is left to do, not the time for reading and checking what the AI made.
5. **The low end is a strict floor.** On 17 of the 70 tasks our graders find nothing left to do, while the neutral judge lists a mistake that matters. The AI agent that wrote this page opened the files for all 28 of these mistakes. Four are wrong, 22 are small or open to argument, and two matter somewhat. With the same list in hand our own judges still left nothing to do on all 17. That agent runs on the same model as our graders, so this is no independent check. [checked.md](checked.md) shows all 28.
6. **What to keep in mind.**
   - The middle figure rests partly on our own checker. The outside judges had its list of mistakes in hand, and a mistake that it confirmed counts whatever they say.
   - On the 70 tasks our own graders say 57%, against 54% on all 837. So the small sample is close to typical.
   - These are 837 tasks, one for nearly every job. The figure for all 5,324 everyday tasks comes from the main run.
   - All graders are AI models. Only people can say where the line should be.

## The range for "no human effort needed"

Nothing is left to do, and no mistake that matters was confirmed. In brackets: the 95% interval.

|  | Everyday, with the AI's message | Everyday, from the files alone (11 December) | Difference on the same tasks | Demanding, with the AI's message |
|---|---|---|---|---|
| **High end**: our graders | 451 of 837: 54% (50% to 57%) | 511 of 837: 61% (58% to 64%) | -7.2 (-9.8 to -4.5) | 102 of 835: 12% (10% to 14%) |
| **Middle**: two judges from other companies | 45% (41% to 48%), 837 tasks | 51% (48% to 54%), 837 tasks | -6.5 (-9.2 to -3.8) | 7% (6% to 9%), 835 tasks |
| **Low end**: our judges with the neutral judge's list | 23 of 70: 33% (21% to 44%) | 21 of 67: 31% (21% to 42%) | +3.0 (-9.0 to +14.9) | 0 of 60: 0% (0% to 6%) |

The 837 everyday tasks are one for nearly every job. In 455 of them our checker, with the message at hand, confirmed no mistake that matters (520 of 837 with the files alone). Only there can a judge say that no human effort is needed, so only those were put to the outside judges. Both outside judges leave nothing to do on 332 of them, one does on 82 and neither on 41. Judge by judge, the share with nothing left is 73% for DeepSeek V4.1 Flash (297 tasks), 92% for Muse Ember (309 tasks), 80% for GPT-6.1 Terra (304 tasks).

## Does the message change the outside judges' minds?

On 422 tasks our checker confirmed no mistake that matters either time, and the same two outside judges answered both times. With the files alone they left nothing to do in 85% of 844 answers, with the message in 83% (difference -2.0 (-5.1 to +1.2) points). In 635 answers nothing was left both times, in 81 only with the files alone, in 64 only with the message.

Our own judges leave nothing to do on 639 of 837 tasks with the message and on 638 with the files alone, whatever was confirmed.

## The small sample in full

The tasks with a ruling by the neutral judge, so every column rests on the same tasks. In brackets: the 95% interval.

**With the AI's message, 70 tasks**

|  | Our graders | Two judges from other companies, with our list | Our judges with the neutral judge's list | Our graders with everybody's reports, checked by us |
|---|---|---|---|---|
| No human effort needed | 40 of 70: 57% (46% to 69%) | 46% (36% to 57%) | 23 of 70: 33% (21% to 44%) | 38 of 70: 54% (43% to 66%) |
| Time saved | 98.3% (97.5 to 99.0) | 97.7% (96.8 to 98.4) | 97.0% (96.0 to 97.9) |  |
| Minutes a person still needs, middle task | 0 (0 to 4) | 6 (0 to 14) | 10 (5 to 16) |  |
| Hours from scratch, middle task | 11 (8 to 14) | 15 (10 to 18) | 11 (8 to 14) | 11 (8 to 14) |
| Mistakes that matter, per task | 1.0 (0.7 to 1.4) | same as ours | 2.6 (2.0 to 3.3) | 1.2 (0.8 to 1.6) |
| The judges leave nothing to do, whatever was confirmed | 56 of 70: 80% (70% to 89%) | 49% (39% to 60%) | 54 of 70: 77% (67% to 87%) | 51 of 70: 73% (63% to 83%) |
| Time saved, going only by what the judges leave | 99.5% (99.2 to 99.7) | 97.8% (96.9 to 98.5) | 99.3% (98.9 to 99.6) | 99.3% (99.0 to 99.6) |

**From the files alone, 67 tasks**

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

| Reports | With the message: by the neutral judge | With the message: by our checker | Files alone: by the neutral judge | Files alone: by our checker |
|---|---|---|---|---|
| Our inspectors, said to matter | 94% of 94 | 97% of 94 | 98% of 65 | 94% of 65 |
| Our inspectors, said to be a slip | 91% of 112 | 96% of 112 | 96% of 118 | 98% of 118 |
| The outside judges, said to matter | 84% of 213 | 48% of 213 | 84% of 173 | 46% of 173 |
| The outside judges, said to be a slip | 59% of 88 | 35% of 88 | 64% of 80 | 50% of 80 |

## Judge by judge, with our list in hand

All tasks of the sample on which the judge was asked the quick questions.

| Judge | Seen | Tasks | No human effort needed | Nothing left, whatever was confirmed | Time saved |
|---|---|---|---|---|---|
| GPT-6.1 Terra (OpenAI) | files alone | 69 | 46% | 46% | 98.1% |
| GPT-6.1 Terra (OpenAI) | with the message | 69 | 46% | 48% | 97.6% |
| Muse Ember (Meta) | files alone | 65 | 49% | 52% | 98.4% |
| Muse Ember (Meta) | with the message | 65 | 52% | 62% | 98.2% |
| DeepSeek V4.1 Flash (DeepSeek) | files alone | 64 | 34% | 34% | 97.8% |
| DeepSeek V4.1 Flash (DeepSeek) | with the message | 64 | 33% | 33% | 97.1% |
