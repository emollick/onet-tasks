# What a team of AI reviewers made of the work

[Front page](../README.md) · [the tasks as a table](../data/factory.csv) · [what the reviewers asked](../data/factory_points.csv) · [the mistakes after each round](../data/factory_mistakes.csv)

After the run was graded, every task was given back to the AI with a team of AI reviewers: the reviewers read the work against the request and wrote down what they found, the AI answered each point and handed in a new version, and fresh graders then judged that version exactly as they had judged the first try. Demanding assignments went through two such rounds, everyday ones through one. The first try and its grades were never changed, and they are what the rest of this repository reports. A [smaller test of the same idea on 200 assignments](../fixing-mistakes/README.md) came first, and its page has the design, the prompts and ten rounds on 50 of them.

**The revised work itself is here for 266 of the tasks**, in [factory/work](work/README.md): the files as the team handed them in at the end, the covering note, and the same files as text, so that they can be read without downloading anything. Which tasks those are was settled by the checksum of the task number alone, and that page gives the rule, so anyone can repeat the draw. All the revised work together would be about 20 GB, more than everything else in this repository, so for every other task what is here is what the reviewers asked, what the AI said it did, and how the new versions were graded.

## Demanding assignments

5,310 tasks went through two rounds of review and revision. By the rule used throughout this repository, where no human effort is needed only if the judges leave nothing to do and no mistake that matters was confirmed, the share needing no human effort went from **11% to 33%**. Mistakes that matter fell from 2.73 to 1.37 per assignment, as far as our graders can find them, harmless slips from 2.12 to 1.37, and the minutes left for a person from 48 to 36. The work takes longer to read afterwards: 45 minutes against 40.

| | The first try | The version that counts |
|:---|---:|---:|
| Assignments | 5,310 | 5,310 |
| No human effort needed | 11.4% | 33.1% |
| Mistakes that matter, per assignment | 2.73 | 1.37 |
| Harmless slips | 2.12 | 1.37 |
| Minutes left for a person | 48 | 36 |
| Minutes to read the work | 40 | 45 |

The gain is not the same thing as every task becoming good: of the 5,310 tasks, 24.5% needed human effort at the start and none at the end, while 2.8% went the other way. The number of mistakes that matter fell in 68% of the tasks and rose in 9%.

**The version that counts** is the last one that was graded: for 4,993 tasks the second round, for 260 tasks the first round only, for 57 tasks the first try itself, because neither round found anything that had to be put right.

### Round by round, on 1,105 of these tasks

Only the last version of each task was graded, except for one task in 5, drawn by the number of the task, whose middle version was graded as well. The rounds can be compared on those 1,105 tasks alone: every other task that has a grade for the middle round has it because the second round changed nothing there, and those are the tasks that were already good, so a column of all the middle grades together would flatter the first round and make the second look worse than it is.

| | The first try | After one round | After two rounds |
|:---|---:|---:|---:|
| No human effort needed | 12.5% | 26.5% | 33.7% |
| Mistakes that matter, per assignment | 2.68 | 1.70 | 1.39 |
| Harmless slips | 2.14 | 1.58 | 1.43 |
| Minutes left for a person | 45 | 38 | 35 |
| Minutes to read the work | 40 | 43 | 45 |

**How much of this is the graders?** 164 of the first tries were graded a second time with nothing changed about them, as a control. 6.7% of those needed no human effort the first time and 8.5% the second (95% interval for the difference: -1.8 to 6.1 points), and the mistakes that matter hardly moved (2.57 against 2.46). So the graders of the revised versions are if anything a little milder than those of the first tries, which could account for a small part of the gain above but not for most of it.

Nine tasks of this level have no result from the team at all, and are not in the tables. A safety filter stopped a step every time it was tried, so there is nothing to show. The table says which step it was for each of them.

| Task | What it is | Why there is nothing |
|:---|:---|:---|
| 16264 | a report on why a vaccine for hens loses its strength | A safety filter stopped both reviewers of this one, on every try. |
| 16787 | the database of an elm breeding program | A safety filter stopped the last two inspectors of this one, on every try. |
| 16791 | the annotated genome of a virus that kills Salmonella | A safety filter stopped both reviewers of this one, on every try. |
| 16832 | the notebook pages on two crosses of algae | A safety filter stopped both reviewers of this one, on every try. |
| 16960 | the choice of a rapid Salmonella test for a candy maker | A safety filter stopped both reviewers of this one, on every try. |
| 18037 | the review of a safety notice for a potato protein | A safety filter stopped both reviewers of this one, on every try. |
| 18130 | the test plan for a sterilizer of hospital drugs | A safety filter stopped both reviewers of this one, on every try. |
| 18142 | a juice maker’s answer to an FDA inspection | A safety filter stopped both reviewers of this one, on every try. |
| 21858 | the recipe for freeze-drying a cancer drug for animals | A safety filter stopped both reviewers of this one, on every try. |

## Everyday assignments

5,309 tasks went through one round of review and revision. By the rule used throughout this repository, where no human effort is needed only if the judges leave nothing to do and no mistake that matters was confirmed, the share needing no human effort went from **52% to 70%**. Mistakes that matter fell from 0.95 to 0.50 per assignment, as far as our graders can find them, harmless slips from 0.92 to 0.64, and the minutes left for a person from 14 to 10. The work takes longer to read afterwards: 28 minutes against 26.

| | The first try | The version that counts |
|:---|---:|---:|
| Assignments | 5,309 | 5,309 |
| No human effort needed | 52.0% | 69.8% |
| Mistakes that matter, per assignment | 0.95 | 0.50 |
| Harmless slips | 0.92 | 0.64 |
| Minutes left for a person | 14 | 10 |
| Minutes to read the work | 26 | 28 |

The gain is not the same thing as every task becoming good: of the 5,309 tasks, 21.7% needed human effort at the start and none at the end, while 3.9% went the other way. The number of mistakes that matter fell in 34% of the tasks and rose in 7%.

**One round, and how much of it is the reviewers.** In the [earlier test on 200 assignments](../fixing-mistakes/README.md) the same everyday work was also given back to the AI with no reviewers at all, only the request and its own files, and that second look did about as well as the team: 63% of those tasks needed no human effort afterwards against 64% with the team. So for this level the gain should not be put down to the reviewers alone. A second look of any kind is most of it.

**How much of this is the graders?** 577 of the first tries were graded a second time with nothing changed about them, as a control. 54.4% of those needed no human effort the first time and 53.6% the second (95% interval for the difference: -3.5 to 1.9 points), and the mistakes that matter hardly moved (0.94 against 0.98). So the graders of the revised versions were no milder than those of the first tries, and the gain above does not come from them.

15 tasks of this level have no result from the team at all, and are not in the tables. A safety filter stopped a step every time it was tried, so there is nothing to show. The table says which step it was for each of them.

| Task | What it is | Why there is nothing |
|:---|:---|:---|
| 174 | a script for the weekly counts of West Nile mosquitoes | A safety filter stopped both reviewers of this one, on every try. |
| 3747 | a report on toxicity tests of treated wastewater | A safety filter kept stopping the AIs at work on this one, at one step or another. |
| 15858 | the health risks at a former rail yard | A safety filter stopped both reviewers of this one, on every try. |
| 16257 | a program for the results of water toxicity tests | A safety filter stopped both reviewers of this one, on every try. |
| 16791 | the gene table of a virus that infects bacteria | A safety filter stopped both reviewers of this one, on every try. |
| 16814 | the analysis of a pilot study with gut cells | A safety filter stopped both reviewers of this one, on every try. |
| 16832 | a lab notebook entry on new strains of beer yeast | A safety filter stopped both reviewers of this one, on every try. |
| 16834 | the search for a rust resistance gene in beans | A safety filter stopped both reviewers of this one, on every try. |
| 17071 | a treatment plan with allergy shots | A safety filter stopped both reviewers of this one, on every try. |
| 17706 | a search page for Listeria found in food plants | A safety filter stopped both reviewers of this one, on every try. |
| 18612 | a review of six new papers on high-pressure food processing | A safety filter kept stopping the AIs at work on this one, at one step or another. |
| 19670 | a new way to purify gold nanoparticles with less water | A safety filter stopped both reviewers of this one, on every try. |
| 20064 | a peer review of a paper on salt tolerance in water fleas | A safety filter stopped both reviewers of this one, on every try. |
| 21842 | the answers to a builder’s questions about a fermenter | A safety filter stopped both reviewers of this one, on every try. |
| 21858 | the recipe for freeze-drying a probiotic | A safety filter stopped both reviewers of this one, on every try. |

## Three smaller stages

Three further runs test the same idea from other sides. They are not in the figures above or in `factory.csv`: their numbers are in [factory_small.csv](../data/factory_small.csv), one row for each graded version of each task. As above, a round that changed nothing was not graded again: there the grading of the round before it stands, which is how the factory counts, and the table has no row for that round.

### Another look by the AI alone, on 394 demanding tasks

How much of the gain is the reviewers, and how much is simply looking again? The same AI was given its own demanding work back, with the request and its own files, no reviewers and nothing pointing at a mistake, and asked to go over it once more. The share needing no human effort went from 11.7% at the first try to 18.5% after that second look, against 33.8% after the two rounds with the team on the same tasks.

| | The first try | After another look by the AI alone | After the team's rounds |
|:---|---:|---:|---:|
| No human effort needed | 11.7% | 18.5% | 33.8% |
| Mistakes that matter, per assignment | 2.59 | 2.09 | 1.40 |
| Harmless slips | 2.14 | 1.49 | 1.28 |
| Minutes left for a person | 48 | 43 | 35 |

The team is 15.2 points ahead of the AI alone (10.7 to 20.3, from 4,000 draws of the same tasks). But the AI alone had one look and the team two rounds, so the comparison on the same footing is the one below.

#### One round each, on 84 of these tasks

For one task in 5 of the demanding level, drawn by the number of the task, the first round was graded as well (the rule is above), so on those tasks one round of the team can be held against one look by the AI alone. One round is 9.5 points of no human effort ahead of the AI alone, which could be chance (-1.2 to 20.2), and 0.48 mistakes that matter fewer, which is clear of it (-0.75 to -0.20).

| | The first try | A look by the AI alone | The team, one round | The team, two rounds |
|:---|---:|---:|---:|---:|
| No human effort needed | 14.3% | 23.8% | 33.3% | 40.5% |
| Mistakes that matter, per assignment | 2.30 | 1.80 | 1.32 | 1.15 |
| Harmless slips | 1.98 | 1.39 | 1.64 | 1.20 |
| Minutes left for a person | 41 | 37 | 31 | 27 |

On everyday work the [earlier test on 200 assignments](../fixing-mistakes/README.md) found a second look by the AI alone doing about as well as the team (63% against 64%). On demanding work it does not: a look alone closes part of the distance, and after the same single round the team leaves fewer mistakes that matter than the AI does on its own.

Six tasks of this stage have no result from this second look: a safety filter stopped a step every time it was tried (3747, 5429, 17071, 18322, 18612, 22069).

### One round on second attempts at everyday tasks, 149 tasks

The 150 everyday tasks that were [done a second time](../repeats/README.md) by another agent, with the same assignment, went through one round with the team as well, so the gain can be read on work that is not a first attempt. No human effort was needed for 50.3% of them before the round and 72.5% after it, mistakes that matter fell from 0.92 to 0.48, and the minutes left for a person from 14 to 10. That is the everyday level itself again (52.0% to 69.8%), so the gain does not depend on which attempt is revised.

| | The first try of the second attempt | After one round |
|:---|---:|---:|
| No human effort needed | 50.3% | 72.5% |
| Mistakes that matter, per assignment | 0.92 | 0.48 |
| Harmless slips | 0.92 | 0.61 |
| Minutes left for a person | 14 | 10 |

One task of this stage has no result from the round: a safety filter stopped a step every time it was tried (17706).

### Two rounds on the AI's work for 93 GDPval requests

[GDPval](https://huggingface.co/datasets/openai/gdpval) is OpenAI's set of real requests from experienced professionals, with the professionals' own work beside them. The AI's work on these requests was graded here by the same rule as everything else ([the numbers](../data/gdpval_grades.csv)), and it went through two rounds with the team as well. Every request went through both rounds, so the three columns are the same pieces of work.

| | The first try | After one round | After two rounds |
|:---|---:|---:|---:|
| No human effort needed | 34.4% | 51.6% | 62.4% |
| Mistakes that matter, per assignment | 1.55 | 0.76 | 0.60 |
| Harmless slips | 1.03 | 0.85 | 0.59 |
| Minutes left for a person | 22 | 18 | 16 |

**The version that counts** is the last one that was graded: for 68 requests the second round, for 12 requests the first round only, for 13 requests the first try itself, because neither round found anything that had to be put right.

Only our graders' numbers are here, under GDPval's own task id and occupation. GDPval's requests, the files that come with them and the work of the professionals are not in this repository: the request files carry no licence that would let us republish them.

## What the tables hold

`factory.csv` has one row for each task, with every measure for the first try and after each round. `factory_points.csv` has one row for each point a reviewer made, with the place in the work, what was wrong, whether the AI says it put it right and what it says it did. `factory_mistakes.csv` has the confirmed mistakes of each version, so what was still wrong after the last round can be read against what was wrong at the start. `factory_small.csv` has the three smaller stages, one row for each graded version of each task; the reviewers' points and the mistakes themselves are not in the tables for those stages.

The graders of the new versions had the same prompts and the same rule as the graders of the first tries, and did not know that a version came from a revision. What the runs cost, how many tokens they took, the names of the models and of the machines are not in the tables, as everywhere in this repository.
