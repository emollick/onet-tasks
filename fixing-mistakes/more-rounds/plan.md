# Do even more rounds help? Plan, written down before the first new version was graded

The study's author asked on 2026-12-12 at 19:53Z for a sample of 25 hard and 25 easy tasks, to see how much even more rounds help, because it would be interesting to see whether the curve goes on.

The test (plan_v1.md) had one to three rounds of "two reviewers look at the work, the AI revises it". Mistakes that matter per task fell from 2.61 to 1.55, 1.28 and 1.18 on demanding tasks (100 tasks), and from 1.12 to 0.64 and 0.61 on everyday tasks (100 tasks). Here 25 tasks of each kind go on to round ten.

> In this copy the sums of money are left out, because nothing about what the runs cost is published yet
> (the study's author decided this on 12 December 2026). The study's author is named by that description
> instead of by name, as everywhere in this repository. Nothing else is changed, so the hash that the log
> gives is that of the original, not of this copy.

## The tasks
25 of the 100 demanding and 25 of the 100 everyday tasks of the test. Two tasks were left out before the draw because their last version had lost its message to the client (754 demanding, 21607 everyday; additions.md, point 14). The other 99 were put in order of the mistakes that matter after the last round of the test, then of those in the first try, and every 3.96th was taken, from a start given by a hash. So each task had the same chance, and the 25 are spread over good and bad pieces as all 99 are. Program: code/draw_more.py. Drawn at 20:09Z:
- demanding: 18931, 5584, 1972, 7401, 19434, 21575, 2153, 21195, 6166, 15580, 12873, 16982, 22612, 5724, 1315, 4007, 20497, 15466, 16239, 16054, 16147, 12574, 10591, 388, 18993
- everyday: 23278, 13692, 6884, 19833, 1842, 7246, 19147, 20183, 7195, 16608, 5884, 18055, 21921, 22571, 15428, 14741, 23354, 23217, 21917, 3922, 19524, 15382, 17697, 18971, 2560

In the test these 25 had (mistakes that matter per task; the 99 in brackets): demanding 2.48, 1.12, 1.36, 1.16 for the first try and rounds one to three (2.62, 1.56, 1.28, 1.16), everyday 1.28, 0.60, 0.48 for the first try and rounds one and two (1.13, 0.63, 0.59).

## The rounds
- Each round is the same as in the test: two new reviewers, who know no grades, no answer key and no earlier rounds, look at the work. The AI gets their comments and revises. Same prompts, same model, same limits. The first rounds are taken from the test (made this morning), all others are new.
- **All 50 tasks go to round ten.** The number is fixed now. Nobody looks at the grades to decide whether to go on.
- **Nobody stops early.** In the test a piece was finished as soon as two reviewers had nothing that must be put right. That rule would hide part of the question, so here two new reviewers look at the work in every round. Rounds that the test had left out under its rule are made now. If neither reviewer has anything that must be put right, or the AI changes nothing, the piece stays as it is and keeps its grades for that round. What the rule of the test would have given is read from the same records: the first version that two reviewers let pass.

## The grading
- Every new version is graded by the same nine graders as everything else in this project, who are not told that there are versions.
- Two versions are graded twice, each time from scratch: the one where the comparison starts (round three on demanding, round two on everyday tasks) and the last one (round ten). This makes the comparison more exact. It also shows whether tonight's graders judge as this morning's did.

## What is compared
The main measure is the number of mistakes that matter per task.

**Main comparison, for each kind of task:** the mean of rounds eight, nine and ten, minus round three (demanding) or round two (everyday), on the same 25 tasks, with a 95% interval from the 25 differences. A version that was graded twice counts with the mean of both. Three rounds are taken together at the end because one grading of one piece is rough.

What we will say:
- **The curve goes on:** the whole interval is below zero.
- **The curve has flattened, as far as 25 tasks can show:** the interval includes zero, and the best estimate is a fall of less than a quarter of what was left at the start.
- **It turns around:** the whole interval is above zero.
- **25 tasks cannot tell:** anything else.

With 25 tasks the interval will be about 0.3 to 0.4 mistakes wide on either side. So a small gain from each further round cannot be told from none.

Also reported, for every round from zero to ten:
1. the share of tasks that need no human effort (nothing left to do, and no mistake that matters), the minutes left for a person, and the place among 100 professionals;
2. the same comparison for rounds four to six, to see where a gain comes;
3. how many comments the reviewers make that must be put right, how many pieces they would let pass, and what the AI does with the comments;
4. how long the message and the files become, how long reading takes, and the time of the AI;
5. what the stop rule of the test would have given: after how many rounds each piece would have stopped, and how good it was then.

## Old mistakes and new ones
A grader who sees one version misses things. So after the last round two agents per task, who work apart from each other, get all versions of a piece under shuffled letters, and one shuffled list of every mistake that matters that was confirmed in any version. They put reports of the same mistake together and say for every version whether the mistake is in it (yes, partly, no). From this come, for each round: how many mistakes were put right, how many are new, how many come back after they had been gone, and how many of those left at the end were already in the first try. This count has a known flaw: a mistake that was in many versions had more chances to be found than one that came and went, and the versions at both ends have fewer neighbours. We say so next to the numbers.

## Judges from another company
Two outside models compare the last version with the one where the comparison starts, side by side, without any list of mistakes. GPT-6.1 Terra also says for rounds five and ten, shown alone, whether anything is left to do, as it did for the first try and round two in the test. This costs a small part of the experiment's outside money.

## What it cannot tell
- 25 tasks of each kind show a shape, not small differences between single rounds.
- Each task has one chain of rounds. Another chain of the same task could go another way.
- Reviewers, reviser and graders are the same model. What none of them sees is not counted. In the test, what was left after reviews was harder to find, so the true number of mistakes in late rounds is probably higher than the measured one. The outside judges and the check across all versions are there to see how much.

## What does not change
The factory on all tasks (two rounds on demanding, one on everyday tasks) does not wait for this. Whatever comes out is told to its thread.
