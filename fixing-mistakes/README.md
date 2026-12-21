# Does the AI put its own mistakes right?

[Front page](../README.md)

A side experiment on 200 assignments of this repository, 100 everyday and 100 demanding ones, drawn at random. Each piece of work was revised in several ways: the AI got its own work back without any comment, or the list of mistakes that the graders had confirmed, or the comments of two AI reviewers who knew neither grades nor answers, once, twice and three times over. Every version, the first try included, was then graded again from scratch by graders who were not told that there were versions.

**[Read the results](results.md).** In short: told what is wrong, the AI puts nearly every mistake right, and two rounds of reviewers lift the share of demanding work that needs no human effort from 13% to 35%. On everyday work a plain second look does about as well as the reviewers. The limit is not how many mistakes get put right but how many get found, and each round brings in a few new ones.

**[And if the rounds go on?](more-rounds/README.md)** 25 everyday and 25 demanding assignments of these 200 went on to ten rounds. After round two on everyday work and round three on demanding work, nothing more is gained that our graders can see, although judges from other companies still prefer the later version every time.

| | One try | Second look | Told its mistakes | Factory, one round | Two rounds | Three rounds |
|:---|---:|---:|---:|---:|---:|---:|
| Everyday work, no human effort needed | 51% | 63% | 66% | 64% | 67% | |
| Demanding work, no human effort needed | 13% | 18% | 30% | 25% | 35% | 39% |

## The files

| File | What is in it |
|---|---|
| [`results.md`](results.md) | What came out, in words and tables |
| [`plan.md`](plan.md) | The plan, written and frozen before any version was made, with the four things that would have to hold for the factory to count as working |
| [`later-decisions.md`](later-decisions.md) | Everything that was decided after that, with the time and with what had been seen at the time |
| `tables.txt` ([file](tables.txt)) | Every measure for every version, with 95% intervals, everyday and demanding apart |
| [`decision.txt`](decision.txt) | The four points worked through, version by version |
| `pieces.csv` | One row for each piece and version: the measures, the mistakes put right and the new ones |
| `mistakes.csv` | One row for each mistake in a comparison of a version with the first try |
| `votes.csv` | One row for each answer to "which of the two would you rather have received?" |
| `alone.csv` | One row for each answer to "what does a person still have to do?" about a single version |
| more-rounds/ | The same thing carried on to ten rounds, on 50 of the 200 assignments |
| `third/` | The same files for the demanding pieces with the third round added ([`third/tables.txt`](third/tables.txt), [`third/pieces.csv`](third/pieces.csv), [`third/mistakes.csv`](third/mistakes.csv), [`third/votes.csv`](third/votes.csv), [`third/alone.csv`](third/alone.csv)) |
| `code/` | The prompts of the reviewers and of the revising agent, and the programs that drew the sample and worked out the numbers |

The versions are called **O** (one try), **A** (a second look without feedback), **T** (told the mistakes the graders had confirmed), **F1**, **F2** and **F3** (the factory with one, two and three rounds). Where there was nothing to tell, or the AI changed nothing, a version counts as the one before it and keeps its grades; `same_files_as` and `why_same` in `pieces.csv` say so.

The judges from other companies are terra = GPT-6.1 Terra and sol = GPT-6.2 Sol (OpenAI), hydrogen = Gemini 4 Hydrogen (Google) and ember = Muse Ember (Meta). "Our own model" is Claude Opus 5.6, which did the work; it also graded it. No person has graded any of this.

### What the columns mean

- `pieces.csv`: `no_human_effort` is 1 if the judges leave nothing to do and no mistake that matters was confirmed. `mistakes_that_matter` and `harmless_slips` are what the checker confirmed in the fresh grading of that version, `of_these_not_in_first_try` how many of them are not in the first try. `minutes_left` is what a person still has to do, `person_hours_from_scratch` what a professional would need for the whole task. `told_mistakes` and `told_and_gone`: the mistakes the first grading had confirmed, and how many of them are gone (only T was told them). `put_right`, `new` and `still_there` come from the comparison with the first try, without the mistakes that only the first grading knew; one that is only partly put right, or only partly new, counts half. `put_right_strict` and `new_strict` count only mistakes that graders who saw a single version had confirmed. `comments_from_reviewers` and `comments_that_must_be_met` are what the reviewers said about the version before.
- `mistakes.csv`: `in_first_try` and `in_version` are yes, partly or no; `matters` is 1 for a mistake that matters and 0 for a harmless slip. `seen_by` says who had confirmed it, and "only by comparing" that it was noticed when the two versions lay side by side. `first_try_was` and `version_was` say which of the two stood as A and which as B, because the evidence speaks of A and B.
- `votes.csv`: `preference` is for `version` or for `against`; `version_was` says whether it stood as A or B.
- `alone.csv`: `left` is nothing, some work or start again, and `minutes` the judge's estimate. The judge had the list of mistakes that the checker had confirmed in that version, as the study's own judges have.

## What is not here

- **The revised work itself.** This folder has the numbers, not the files. After this experiment the factory ran on all tasks of the repository, with two rounds on demanding work and one on everyday work. [What came of that](../factory/README.md) is in a folder of its own, with the revised files of a sample of the tasks.
- **What the runs cost and how many tokens they took.** Nothing of that is published yet (the study's author decided this on 12 December 2026), so it stands in no table here, and the sums of money are left out of [`plan.md`](plan.md) and [`later-decisions.md`](later-decisions.md). Each of those two files says so at the top.
- **The programs that drove the work**: the one that made the versions on three machines, and the one that bought the votes of the judges from other companies. Those that did the same for all tasks are in [`programs/team/`](../programs/team/README.md) and [`programs/outside/`](../programs/outside/README.md). What is here is the prompts ([`code/loop_prompts.py`](code/loop_prompts.py)), the drawing of the sample ([`code/draw.py`](code/draw.py)), the analysis ([`code/analyse.py`](code/analyse.py)), the four points worked through ([`code/decide.py`](code/decide.py)), the tables ([`code/export_results.py`](code/export_results.py)) and the unplanned count of what the two inspectors both find ([`code/both_find.py`](code/both_find.py)).

When the study ran, Claude Opus 5.6 had no public name. The programs and records of the run used another one, which is not public, and this repository has `claude-opus-5-6` in its place. The folder that all the machines saw is called `/mnt/shared` in these programs, and the other programs take their folder as an argument. The study's author is named by that description instead of by name. Nothing else in these files was changed.
