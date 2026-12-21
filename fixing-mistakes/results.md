# What happens when the AI gets its mistakes back

**The AI puts right nearly every mistake it is told about, and a factory of AI reviewers beats one try. On everyday work, though, a plain second look does about as well.**

- **Everyday work: a second look is enough.** The share of work that needs no human effort rises from 51% to 63% when the AI simply goes over its own work again, without any feedback. One round of reviewers gets it to 64%.
- **Demanding work: the factory is clearly better.** The share rises from 13% to 25% after one round of reviewers and a revision, and to 35% after two rounds. A second look alone gets it to 18%. A third round brought no clear further gain.
- **Putting right is easy, finding is hard.** Told what was wrong, the AI put right 379 of 386 mistakes. Reviewers who had to find the same mistakes themselves got rid of about two in three in one round, and of about four in five in two.
- **Revising brings in new mistakes.** After two rounds, about four in ten of the mistakes that are left were not in the first try.

## What was compared

100 everyday and 100 demanding assignments were drawn at random from this repository, by the hash of the task number, so nobody chose them. They were not picked for their mistakes: some have none, which shows whether revising breaks work that was already good. Each piece was then revised in several ways, and every version, the first try included, was graded again from scratch by the same graders as in the run, who were not told that there were versions.

| Version | What happens |
|---|---|
| One try | The work as it stands in this repository |
| Second look | The AI gets its own work back and goes over it once more, without feedback |
| Told its mistakes | The AI gets the mistakes that the graders had confirmed, and revises |
| Factory, one round | Two AI reviewers, who know neither grades nor answers, comment on the work. The AI revises it |
| Factory, two rounds | Two new reviewers comment on the result. The AI revises it again |
| Factory, three rounds | Once more, on the demanding assignments only |

| | No human effort needed | Mistakes that matter, per piece | Known mistakes gone | Minutes left for a person | Minutes the AI works |
|:---|---:|---:|---:|---:|---:|
| **Everyday work** | | | | | |
| One try | 51% | 1.12 | – | 15 | 11 |
| Second look | 63% | 0.69 | 47% | 13 | 15 |
| Told its mistakes | 66% | 0.60 | 100% | 10 | 15 |
| Factory, one round | 64% | 0.64 | 69% | 10 | 18 |
| Factory, two rounds | 67% | 0.61 | 77% | 11 | 23 |
| **Demanding work** | | | | | |
| One try | 13% | 2.61 | – | 41 | 18 |
| Second look | 18% | 2.20 | 36% | 35 | 23 |
| Told its mistakes | 30% | 1.55 | 97% | 29 | 25 |
| Factory, one round | 25% | 1.55 | 66% | 30 | 30 |
| Factory, two rounds | 35% | 1.28 | 80% | 25 | 42 |
| Factory, three rounds | 39% | 1.18 | 83% | 28 | 54 |

Known mistakes are the ones the graders had confirmed in the first try. Only one version was told about them. "No human effort needed" means that the judges leave nothing to do and that no mistake that matters was confirmed, the same rule as on the front page. Every number here, with its 95% interval, is in [`tables.txt`](tables.txt), and the third round in [`third/tables.txt`](third/tables.txt).

## Where the mistakes that are left come from

Even after the AI had put right everything it was told about, new graders found 155 mistakes per 100 demanding assignments. About four in five of them had been in the first try all along, and most of those nobody had noticed. So the limit is how many mistakes get found, not how many get put right.

New mistakes pile up with each round. Twelve of them, drawn at random, were read against the files. All twelve are real differences to the first try, though two are debatable, and eleven sit in advice or detail that a revision had added.

- **Found and put right:** a look-up tool for a freight broker answered "not in this register" when somebody typed the full e-mail address of a known impostor. Both reviewers tried that. Now the tool says "do not load". A second look alone had missed it.
- **Missed by four reviewers in a row:** a third-grade arithmetic page shows 403 in blocks and says "Count and see". Each hundred is drawn with 25 squares, so a child would count 103. Only the version that was told got it right.
- **New:** a recovery plan for an online shop relied on a "closed" sign that lifts itself after ten minutes, in a repair that takes more than an hour. The reviewers noticed, and the AI put it right. The same revision added a command with the wrong label: followed to the letter, it finds no backups.

## What judges from other companies say

Judges from OpenAI, Google and Meta got two versions side by side, without knowing which was which. They preferred the revised work to the first try in 738 of 750 answers.

They also compared a second look with the factory. On demanding work they chose two rounds of the factory 117 to 3. On everyday work it was 132 to 58 for two rounds, but 57 to 49 for one round, which is a tie.

GPT-6.1 Terra also got each version alone and was asked what a person still has to do. On demanding work it said "nothing" for 10% of the first tries and for 23% after two rounds. On everyday work it was 46% and 56%. So an outside judge sees the gain too, but a smaller one. Their answers are in [`votes.csv`](votes.csv) and [`alone.csv`](alone.csv); the same judges' second opinion on the run itself is in [another folder](../second-opinion-demanding/README.md).

## Does it work?

Before the first result, four things were written down that would have to hold for the factory to count as working: at least a fifth fewer mistakes that matter, at least 5 points more work that needs no human effort, at least two mistakes put right for each new one, and a clear preference of the judges from other companies. All four hold at both levels, for one round and for two. [`decision.txt`](decision.txt) works through them one by one, and [`plan.md`](plan.md) is the plan that fixed them.

A third round was tried on the same 100 demanding assignments. The share without human effort rose from 35% to 39% and mistakes fell from 1.28 to 1.18 per piece, but both steps are small enough to be chance, the minutes left for a person did not fall any further, and the round takes as long again. A judge from Meta still preferred the third version in 83 of 84 comparisons, so the work does keep getting a little better.

So the form to run on all tasks is two rounds on demanding work and one on everyday work. A second look would do as well on everyday work, but then the two levels would no longer show the same thing. That run has been made since: [what came of it](../factory/README.md).

## And if the rounds go on?

After this test, 25 everyday and 25 demanding assignments of the 200 went on to ten rounds, to see whether the curve continues. It does not: after round two on everyday work and round three on demanding work, our graders see no further gain, and the work takes six to eight minutes longer to read. The old mistakes do keep going, but each revision brings new ones, and the AI accepted every change the reviewers asked for, including the one in five that the checker calls wrong. [The ten rounds, with the tables](more-rounds/README.md).

## How far to trust this

- No person has graded any of this. The graders are the same model that did the work, and judges from other companies are stricter.
- With 100 pieces of each kind, a share can be off by about ten points either way. The intervals in [`tables.txt`](tables.txt) say by how much for each measure.
- What is left is harder to find. Two inspectors look at every piece separately. On demanding work, a mistake that one of them found was also found by the other 45% of the time in first tries, but only 30% of the time after two rounds. So the graders probably miss more in revised work, and the true gain is somewhat smaller than the measured one. This count was not planned; it stands as point 13 in [`later-decisions.md`](later-decisions.md).
- Two of the 748 revised versions lost the covering note that the AI writes to the client, through a flaw in the programs of this experiment, and the graders took the missing note for a mistake that matters. The numbers stay as they were measured; point 14 in [`later-decisions.md`](later-decisions.md) says what they would be without those two pieces, and the difference is less than a point.
- The first try stands at 51% here and at 52% on the front page, which counts all everyday assignments.
