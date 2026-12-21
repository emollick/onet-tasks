# Do even more rounds help?

[Front page](../../README.md)

Part of [the side experiment on putting mistakes right](../README.md), which asked whether the AI improves its own work when reviewers tell it what is wrong. There, one to three rounds helped. Here 25 everyday and 25 demanding assignments, drawn at random from the 200 of that test, went on to **ten** rounds, to see whether the curve goes on.

The answer is: hardly. After round two on everyday work and round three on demanding work, nothing more is gained that our graders can see. The work does keep changing, and judges from other companies still prefer the later version every time, but a person who receives it has as much left to do as before.

Each round is the same step: two new reviewers read the work, say what must be put right, and the AI writes a new version. No piece was stopped early. Every version was graded by the same nine graders as everything else in this repository, who did not know that there were versions. The plan was written down before the first new version was graded ([`plan.md`](plan.md)); what was decided later, and what was not planned, is in [the log of later decisions](../later-decisions.md), points 15 to 18. No person has graded any of it.

## Everyday work, 25 assignments

Round 0 is the first try. The comparison starts at round two, which is where the earlier test ended.

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mistakes that matter, per task | 1.28 | 0.56 | 0.42 | 0.44 | 0.52 | 0.60 | 0.32 | 0.32 | 0.40 | 0.56 | 0.32 |
| Needs no human effort, % | 52 | 64 | 68 | 76 | 68 | 64 | 80 | 76 | 64 | 68 | 74 |
| Minutes left for a person | 13 | 8 | 7 | 8 | 10 | 8 | 5 | 4 | 7 | 9 | 7 |
| Minutes to read the work | 27 | 28 | 28 | 29 | 31 | 32 | 32 | 33 | 34 | 34 | 34 |
| Changes the reviewers called necessary | | 2.7 | 1.4 | 1.3 | 1.2 | 1.2 | 1.0 | 1.0 | 1.0 | 1.0 | 1.1 |

Rounds eight to ten, against round two: mistakes that matter +0.01 (-0.18 to +0.20), needs no human effort +0.7 points (-11.0 to +12.3), minutes left +0.3 (-4.1 to +4.7), minutes to read +5.7 (+2.3 to +9.2).

## Demanding work, 25 assignments

The comparison starts at round three, where the earlier test ended.

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mistakes that matter, per task | 2.48 | 1.12 | 1.40 | 1.12 | 0.76 | 0.84 | 0.84 | 1.12 | 1.32 | 0.88 | 1.14 |
| Needs no human effort, % | 16 | 36 | 36 | 38 | 50 | 46 | 42 | 38 | 30 | 42 | 32 |
| Minutes left for a person | 34 | 21 | 22 | 24 | 20 | 22 | 22 | 36 | 32 | 30 | 33 |
| Minutes to read the work | 38 | 40 | 42 | 43 | 47 | 47 | 49 | 50 | 49 | 52 | 52 |
| Changes the reviewers called necessary | | 5.8 | 2.7 | 3.1 | 2.5 | 2.2 | 2.0 | 1.9 | 1.8 | 2.0 | 2.0 |

Rounds eight to ten, against round three: mistakes that matter -0.01 (-0.46 to +0.45), needs no human effort -3.3 points (-24.4 to +17.8), minutes left +7.6 (-5.3 to +20.6), minutes to read +7.5 (+3.8 to +11.2). Rounds four to six look a little better than round three (-0.31 mistakes, -0.71 to +0.10), but that did not last.

By the rule the plan set before any result was seen, both levels give the same verdict: **the curve has flattened**, as far as 25 assignments of each kind can show.

## Why it flattens

The old mistakes do go. Two agents per assignment were given every version under shuffled letters, with one shuffled list of every mistake that was ever confirmed in any of them, and said for each version whether each mistake is in it. On that list the demanding work goes from 6.4 mistakes in the first try to 2.8 in round ten, and of those 2.8 only 1.3 were in the first try. Counting the reviewers' confirmed findings as well, it goes from 14.0 to 2.9. A mistake that is only partly there counts as a whole one in these figures; the paper counts it as half, and so gives 6.0 and 2.7 for the same thing.

But every revision adds detail, and the detail brings mistakes of its own. Of the mistakes our graders still find in rounds eight to ten, 77% on everyday work and 68% on demanding work came in with a revision rather than from the first try. Twelve of those late mistakes were drawn at random and checked in the files one by one: none of the twelve is in the first try.

The AI also never says no. Over the ten rounds the reviewers called 971 changes necessary. The run's checker, which saw the version and the answers worked out with the assignment, calls about one in five of those comments wrong. The AI turned down none of them.

Some assignments do get finished. In 16 of the 25 everyday and 6 of the 25 demanding ones, the graders found nothing that matters in any of the last three rounds; 13 of those 22 had nothing in the first try either. Most are records, calculations, schedules and drawings. The three care plans and the three proposals in the sample still had about two mistakes each at the end.

## Three examples from the ten rounds

- **Still worth finding.** The test results of 78 circuit boards were missing, and nobody could say which boards. For eight rounds the covering note said to hold the whole lot until the tester names them or every board is checked. A reviewer in round nine saw that all 78 lie within 115 consecutive serial numbers, so only those have to be pulled.
- **Going in circles.** A counselor reports a client's drug tests to a court. A reviewer in round one wanted the judge told that three tests are in doubt. In round four a reviewer objected that this gives away confidential medical facts, and it came out. Both reviewers of round five wanted it back, and there it stayed.
- **More careful, less useful.** A controller asked for a firewall review to send to the insurer as it is. In round six a reviewer wanted it sent only after the planned change. From then on the covering note says not to send it, and our graders counted that as a mistake in every later round.

## What judges from other companies say

Shown one version at a time and asked what a person still has to do, GPT-6.1 Terra sees no clear gain after round two either: it says nothing is left in 63% of the everyday assignments after round two and 58% after round ten, and in 17% and 22% of the demanding ones.

Shown two versions side by side, without being told which is which, Terra and Muse Ember (Meta) preferred the last round to the round where the comparison starts in **all 84 answers** (25 demanding assignments and 17 everyday ones for each judge; in the other eight everyday assignments the last version is the same files as round two, so there was nothing to compare). So the work probably does keep getting a little better. It is the amount of work left for a person that stops falling.

## The files

| File | One row for |
|---|---|
| [`plan.md`](plan.md) | (text) the plan, written down before the first new version was graded |
| [`tables.txt`](tables.txt) | (text) every table above and the counts that were not planned |
| [`results.json`](results.json) | (one object) every number of the analysis, with 95% intervals |
| [`pieces.csv`](pieces.csv) | each assignment and round: the grades of that version |
| [`comments.csv`](comments.csv) | each change a reviewer called necessary, with the checker's ruling |
| [`mistakes.csv`](mistakes.csv) | each mistake on the followed-through list, and whether it is in each version |
| [`votes.csv`](votes.csv) | each answer of a judge from another company to "which of the two would you rather have received?" |
| [`alone.csv`](alone.csv) | each answer of GPT-6.1 Terra to "what does a person still have to do?" about one version |
| code/ | the programs that made the rounds, the lists and the tables |

In [`pieces.csv`](pieces.csv): `same_files_as_round` means nothing changed since that round, so the version keeps its grades; `gradings` is 2 where a version was graded twice from scratch, and every number is then the mean of both; `no_human_effort` is 1 where our judges leave nothing to do and no mistake that matters was confirmed. In [`mistakes.csv`](mistakes.csv), `in_round_0` to `in_round_10` say whether the mistake is in that version (yes, partly or no), `found_by` says who reported it and where, and `harm` is what it would do if the work went out with it, by an agent who knew nothing of rounds. The list of mistakes grows with every look, and a late version had fewer looks after it, so a falling count from round to round is partly made by the counting; [`tables.txt`](tables.txt) has the counts that give every version the same number of looks.

## What is not here

The versions themselves are not in the repository, nor the records of the runs: they hold what each run cost and how many tokens it took, and none of that is published for now. The same programs have been run over all tasks since. [What came of that](../../factory/README.md) is in a folder of its own. In the copy of the plan the sums of money are left out, which it says at the top, so the hash the log gives is that of the original. In the programs the folder that all our machines saw is written as `/mnt/shared` and the model is called claude-opus-5-6, as everywhere in this repository.
