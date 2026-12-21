# The covering note and the grades

[Front page](../README.md) · [Checks on the graders](README.md) · [every assignment that was graded both ways, as a table](../data/graded_with_covering_note.csv)

The AI that did the work was told that its last message would be read as the covering note. At first the graders did not see this note, because the work of professionals with which the AI's is compared comes without one. But a person who gets the work reads the note too. It can say something that was asked for, and it can hold mistakes of its own. So the rule was changed, in three steps.

## How the rule was changed

**1. Requests that want something said in the reply.** Some do, such as "When you send it back, just tell me in the email how many adds, updates and deletes there are". Where the AI had said it there, the graders called it missing. So an AI reader looked at each request alone, without the work and the grades, and said whether it wants something said in the reply ([prompt](../prompts/14-read-what-the-reply-should-say.md)). Where the answer was yes or open, new graders went through the work from the start, with the note.

| | Everyday | Demanding (the first 891) |
|:---|---:|---:|
| The request wants something said in the reply | 141 (2.6%) | 27 (3.0%) |
| It leaves open whether something is to be said there | 171 (3.2%) | 136 (15.3%) |
| Everything it asks for belongs in the files | 5,012 (94.1%) | 728 (81.7%) |

**2. A check on the others.** 150 everyday assignments, drawn at random from those where everything belongs in the files, were graded again with the note as well. The new graders found 1.06 mistakes that matter per assignment, where the first ones had found 0.86, and no human effort was needed for 51% of the assignments, not 61%. A note can hold mistakes, such as a figure that differs from the files. So leaving it out makes the AI look a little better than it is. Grading twice alone does not do this: where other everyday work was graded twice without the note (133 assignments, see [Checks on the graders](README.md)), no human effort was needed for 64% the first time and 60% the second, with 0.83 and 0.74 mistakes that matter.

**3. All work.** Now the graders have the note with every assignment. New work gets it from the start, and the work from before was graded again with it, whether its first result was good or bad. Where there are two gradings, the one with the note counts. The first one is kept on the assignment's page and in its `record.json`.

## What it changed

Two gradings of the same work always differ a little, so single results can go either way. The two also lie on either side of an hour in which our judges of what is left grew milder, at about 22:00 UTC on 12 December ([the front page](../README.md) tells of it): the first grades are mostly from before it and the second from after. That step was in the judges' own answers. Across it the share that needs no human effort and the number of confirmed mistakes stayed where they were, and those are the two measures in the table.

| Level | Something wanted in the reply | Assignments | No human effort needed: without the note | with it | Mistakes that matter, per assignment: without | with |
|:---|:---|---:|---:|---:|---:|---:|
| Everyday | yes | 141 | 51% | 64% | 0.81 | 0.70 |
| Everyday | open | 171 | 55% | 51% | 0.98 | 1.04 |
| Everyday | no | 5,012 | 59% | 52% | 0.82 | 0.95 |
| Demanding | yes | 27 | 7% | 7% | 2.67 | 2.67 |
| Demanding | open | 136 | 11% | 10% | 2.81 | 2.91 |
| Demanding | no | 728 | 15% | 13% | 2.43 | 2.56 |

In 323 of the 6,215 assignments that were graded again for this, no human effort is needed by the new grades but some was by the first. In 680 it is the other way round.

In their first round, on 11 December, the judges from other companies did not see the note either. They were asked again with the note later ([the second opinion on everyday work](../second-opinion-everyday/README.md)). The graders of the hurried versions and of the first 155 versions with planted mistakes did not see it, so their answers are compared with the first grading of the work.
