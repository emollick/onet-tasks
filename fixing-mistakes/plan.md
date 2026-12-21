# Does the AI put its own mistakes right, and does an "agentic factory" beat one try?

Plan of a side experiment to the O*NET run. Written on 12 December 2026, before any version of the 200 sampled pieces was made. What was known then is listed at the end.

> In this copy the sums of money are left out, because nothing about what the runs cost is published yet
> (the study's author decided this on 12 December 2026). The study's author is named by that description
> instead of by name, as everywhere in this repository. Nothing else is changed, so the hash that the log gives is that of
> the original, not of this copy.

## The question

At 05:37 UTC the study's author asked for the mistakes to be given back to the AI, to see whether it puts them right: the run draws a "one shot" frontier, but teams of agents that make the work, check it and revise it (an "agentic factory") might do better, or might bring in new mistakes. Both directions are open, so mistakes put right and new mistakes are counted apart. At 05:39 UTC: if the factory works, it is to be extended to all tasks in a line of work of its own. So this experiment also decides that.

## The pieces

100 everyday and 100 demanding assignments of the run, drawn at random (draw.py; the order hangs on a hash of the task number). They are not chosen for their mistakes: some have none, which shows whether revising breaks good work. Everyday: 94 of the 150 random pieces that were graded with the AI's message, and 6 of the 312 whose request wants something said in the reply, which is their share in the whole. Demanding: from positions 838 to 1,599 of the run's order, where 756 of 762 were finished. 710 of them had been graded with the message and made and graded by our model alone, and the 100 were drawn from these.

## The versions of each piece

| | What happens |
|---|---|
| O | One try, as it is on the map |
| A, another look | The AI gets its own work back and goes over it once more. No feedback |
| T, told | The AI gets the mistakes that our graders had confirmed in the first grading, as they stand on the map. This is the study's author's own question |
| F1, factory, one round | Two separate AI reviewers go through the work, one for whether it is right, one for whether it does its job. They know no grades, no earlier check and no answer key. The AI gets their comments and revises. It may reject a comment |
| F2, factory, two rounds | Two new reviewers on F1, and another revision |

If there is nothing to tell (no confirmed mistake), or neither reviewer has anything that must be put right, the work stays as it is and keeps the grades of the version before. The person who revises is asked to hand over the work as if for the first time.

The list for T was made by a checker who had the worked answers. The factory's reviewers had nothing of the kind. So T shows what good feedback can do at best, and F what a factory can do by itself.

## Grading, blind

Every version, the original too, is graded afresh with the run's own graders, unchanged: two inspectors, a checker, three judges of the place among 100 professionals, three judges of what a person still has to do, and the question about minutes where the judges leave nothing to do although a mistake that matters was confirmed. Nobody is told that there are versions. The first grading is used only for drawing up the list for T.

Why the originals again: grades are noisy (82% of 150 tasks gave the same answer when done again), and a piece that was picked or described by its first grading would look better the second time without any change.

## Comparing, blind

One agent gets each new version beside O, as A and B in random places, with the mistakes that were confirmed in either, shuffled. It says which version has which mistake and adds mistakes that nobody reported, by comparing the two. It is not told that one was made from the other.

- **Put right:** a mistake that matters is in O and not in the new version. **New:** it is in the new version and not in O. "Partly" is reported apart and counts as half in the sums.
- The main count leaves out mistakes that only the first grading knew, because O would otherwise have been searched twice and the new version once. The full count is reported beside it.
- **Of the mistakes it was told,** which share is gone in T, and which share is gone in A, F1 and F2, which were not told.

A second agent compares O with T, and O with F2, without any list, and says which it would rather have received.

## Judges from other companies

The same question as in the last line, word for word, goes to AI judges from other companies, who do not know which version is which either. Reason: our graders are the same model as the one that did the work, and are more lenient than others. A loop could learn to please only them. At most a fixed sum of OpenRouter money, part of it kept for the final form of the loop. Which judges and how many pieces is written into additions.md before the first of these votes on the 200 pieces, once the trial has shown what a vote costs.

## What is measured

For each version, everyday and demanding apart, with 95% intervals from drawing whole pieces again (10,000 times), always as the difference from O on the same pieces:

1. Share of pieces that need no human effort (the judges leave nothing to do and no mistake that matters was confirmed).
2. Mistakes that matter, per piece.
3. Minutes left for a person, and share of a person's time saved.
4. Of 100 professionals, how many would do better.

And: mistakes put right and new ones per piece; the same on pieces that had no mistake that matters in the first grading; how many comments the AI rejected; tokens and minutes as multiples of the first try.

## What counts as "it works"

At a level (everyday, demanding), the factory works if all four hold for F2, or else for F1:

1. **Fewer mistakes.** At least a fifth fewer mistakes that matter per piece than O, and the 95% interval of the difference lies below zero.
2. **It shows in the headline.** The share that needs no human effort is at least 5 points higher than for O.
3. **It mends more than it breaks.** At least two mistakes that matter put right for each new one (main count).
4. **Others see it too.** Judges from other companies prefer the new version more often than O, and the 95% interval of the difference lies above zero.

If 1 to 3 hold and 4 does not, the gain is only visible to our own model. Then it is not extended, and the study's author hears why. If it works at one level only, it is extended at that level.

**Which form to extend.** The cheapest one that works. Two rounds instead of one only if F2 has fewer mistakes that matter than F1, or a higher share without human effort, with a 95% interval that leaves out zero. In that case a third round is tried on the same pieces. If another look without feedback (A) does as well as the factory, that is, the intervals of F1 minus A include zero on both measures, then the reviewers add nothing that this experiment can show, and this is said first.

All versions and all measures are reported, whatever comes out.

## What was known when this was written

- The first grading of the sample: 50% of the everyday and 14% of the demanding pieces need no human effort, 1.14 and 2.66 mistakes that matter.
- From the main run: our checker confirms 46% of the mistakes that judges from other companies report, a neutral judge 84%. A second search finds 42% of the AI's mistakes again.
- Six other pieces (positions 100 to 102 of each order) were used to try out the programs. They do not count. When this plan was frozen, the first 63 steps of that trial had been seen: in the first two pieces all nine mistakes it was told were put right, and the comparing agent clearly preferred both.
- A piece that cannot be finished for a technical reason, or in which another model answered, is left out and counted in the report. It is not replaced.
