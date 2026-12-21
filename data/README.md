# The tables

[Front page](../README.md)

All tables are CSV files in UTF-8. `onet_task_id` is the number of the task in O\*NET, and `level` is `everyday` or `demanding`; together they identify an assignment. Everything in the assignments is simulated, and all grades come from AI agents.

| Table | Rows | What it holds |
|:---|---:|:---|
| [assignments.csv](assignments.csv) | 10,643 | One row for each finished assignment, with all its results and the path of its folder. Start here. |
| [jobs.csv](jobs.csv) | 1,016 | One row for each O\*NET job, with averages over its assignments. Pay and employment are from O\*NET OnLine (Bureau of Labor Statistics). |
| [onet_tasks.csv](onet_tasks.csv) | 18,838 | All O\*NET tasks, with the result of the sorting by computer use. For tasks that are partly computer work, the last columns say what the computer part and the other part are, and how much of the time the computer part takes: three AI estimates (`percent_1` to `percent_3`) and the middle one (`computer_part_percent_of_time`). |
| [hours.csv](hours.csv) | 31,929 | The three estimates of a person's hours from scratch. |
| [left_for_a_person.csv](left_for_a_person.csv) | 65,165 | What each of three judges said is left to do, one row for each thing, with minutes. `covering_note_answers_it` marks what the AI's covering note had already said, where the graders did not see it. |
| [putting_mistakes_right.csv](putting_mistakes_right.csv) | 9,564 | Where those three judges left nothing to do although a mistake that matters was confirmed: what three more judges said has to be done to put each such mistake right, with minutes. The middle of their three sums counts as the time left for a person. `number` is the mistake's place among those that matter, and 0 minutes means that the work is counted under another mistake. |
| [mistakes.csv](mistakes.csv) | 35,742 | Every confirmed mistake. `covering_note_answers_it` marks those that the AI's covering note answers entirely, where the graders did not see it. |
| [dangerous_mistakes.csv](dangerous_mistakes.csv) | 341 | The confirmed mistakes that could physically hurt somebody if the work were used as it is, in the opinion of at least two of three agents who were asked as safety officers and had the work open. `how_bad` is minor, serious or grave. `how_likely` is rare (less than one in twenty), possible or likely (at least an even chance). `noticed_in_time` says whether a competent person would see the mistake before anybody is hurt. `number` is the mistake's place in mistakes.csv. |
| [reports.csv](reports.csv) | 49,440 | Every mistake that an inspector reported, and whether the checker confirmed it. One confirmed mistake can come from several reports. |
| [judges.csv](judges.csv) | 31,929 | What each of three judges said in the comparison with professionals. |
| [reports_ruled_on.csv](reports_ruled_on.csv) | 672 | On 99 everyday assignments, two judges from other companies inspected the work themselves. In 87 of them, they or the inspectors here reported a mistake, and each report is a row. The checker here saw all reports on an assignment together, without names, and ruled on each. For 67 of the assignments a neutral judge, a strong model from a third company, did the same (58 of these have a report). |
| [outside_judges.csv](outside_judges.csv) | 8,395 | The same questions answered by models from OpenAI, Google, Moonshot AI, Meta and DeepSeek. Two judges were drawn at random for each of about 840 everyday assignments, one from nearly every job, and a third from a stronger model for about 200 of them. Two judges were also drawn for each of about 200 demanding assignments, and there they saw the covering note that came with the work as well. Other answers come from first tests and from GDPval work (`run` says which). `list_of_mistakes` says whether the judge had looked for mistakes itself or got the confirmed list from the graders here. The study's own model was also asked through the same program, to see whether the program changes the answers. For GDPval there are only numbers. These are their own answers, so `nothing` can stand here although the list had a mistake that matters. |
| [graded_with_covering_note.csv](graded_with_covering_note.csv) | 6,215 | Results of the assignments that were graded first without the AI's covering note and then again with it, side by side. Nobody was asked how long confirmed mistakes take to put right in gradings that do not count, so some minutes are empty there. [More](../grader-tests/covering-notes.md) |
| [repeats.csv](repeats.csv) | 300 | Everyday tasks, drawn at random, that were done a second time: the same assignment by another agent, and another assignment for the same O\*NET task. Each result of the first time is beside that of the second. |
| [grader_tests.csv](grader_tests.csv) | 515 | Results of the checks on the graders: second gradings, hurried versions and planted mistakes, each beside the original. |
| [factory.csv](factory.csv) | 10,619 | What a team of AI reviewers made of the work: one row for each task, with every measure for the first try and after each round of review and revision. The files the team handed in are in factory/work for a sample of the tasks. |
| [factory_points.csv](factory_points.csv) | 141,573 | One row for each point a reviewer made about the work: where it is, what is wrong, whether the AI says it put the point right and what it says it did. |
| [factory_mistakes.csv](factory_mistakes.csv) | 59,246 | The mistakes that the checker confirmed in each version, so that what was still wrong after the last round can be read against what was wrong at the start. |
| [factory_small.csv](factory_small.csv) | 1,290 | Three smaller stages of the same idea, one row for each graded version of each task: the AI going over its own demanding work once more entirely alone, one round of the team on second attempts at everyday tasks, and two rounds on the AI's work for requests from GDPval. `stage` says which, and `this_version_counts` marks the version that counts, because a round that changed nothing was not graded again and has no row. The GDPval rows carry GDPval's own task id and occupation and nothing else of theirs: their requests, their files and the work of the professionals are not in this repository. |
| [graded_twice.csv](graded_twice.csv) | 300 | The check in which 150 finished assignments of each level were graded a second time from the start, by fresh graders who were told nothing about the first grading: what the grading that counts said beside what they said. These second grades are a check only, and no other result in this repository uses them. |
| [planted_mistakes.csv](planted_mistakes.csv) | 465 | Every mistake that was planted on purpose, and whether the graders found it, as judged by another agent. `kind` says whether something was made wrong or taken out. In `why`, "Report 1" is the first confirmed mistake on the page of the check, counted through both lists there. |
| [gdpval_grades.csv](gdpval_grades.csv) | 670 | Our graders' numbers for work on GDPval requests by professionals and by three AI models. The AIs' work was graded first without and then again with the covering note. The professionals' work comes without one. Both gradings are here, and `counts` says which one counts. `hours_1` to `grade_3` are the single answers, and the column after each group has the middle one. `minutes_to_put_mistakes_right_1` to `_3` are filled where the judges left nothing to do although a mistake that matters was confirmed. There they decide what is left for a person. |
| [gdpval_side_by_side.csv](gdpval_side_by_side.csv) | 858 | Votes on an AI's work beside a professional's for the same GDPval request. `preference` runs from 2 (the AI's work is clearly better) over 0 (equal) to -2. The five aspects are 1, 0 or -1. |

## The columns in assignments.csv

| Column | Meaning |
|:---|:---|
| `assignment, summary, employer_invented, deliverable` | The assignment's title, what it asks for, the invented employer, and what is to be handed over |
| `kind_of_work` | The main kind of work, sorted by an AI. Empty for assignments that have not been sorted yet |
| `hours_from_scratch` | Middle of three estimates of the hours a typical professional would need |
| `minutes_left_for_a_person` | Middle answer of three judges to what is left to do. Where they left nothing although a mistake that matters was confirmed: the middle answer of three more judges to how long it takes to put it right |
| `time_saved_percent` | Hours from scratch minus what is left, as a share of the hours from scratch |
| `no_human_effort_needed` | `yes` if at least two of the three judges said that nothing is left to do, and no mistake that matters was confirmed. Then `minutes_left_for_a_person` is 0 |
| `minutes_left_by_the_judges_alone` | Middle answer of the first three judges, whatever mistakes had been confirmed |
| `judges_of_3_who_say_nothing_is_left` | How many of these three said that nothing is left, 0 to 3 |
| `minutes_to_read_the_work` | Middle of three estimates of the time to read the work once. It is not part of what is left |
| `mistakes_that_matter, harmless_slips` | Confirmed mistakes of either kind |
| `grade_1_to_5` | Middle grade of the same three judges. 1: Wrong or unsafe. The main thing asked for is wrong or missing, or using the work would do real harm. 2: Not good enough. You would send it back, because something that matters for its use is wrong, missing or badly done. 3: Good enough. It does the job and you would accept it, though most experienced professionals would have done it better. 4: Professional. What a good, experienced professional would hand in. It may have the odd slip or gap, as such people's work does. 5: Better than most. Better than most experienced professionals would hand in for this request. |
| `ai_minutes` | How long the AI worked. A few attempts were cut off or broken off and then went on: their earlier goes are counted too |
| `internet_blocked` | All workers were told that there is no internet. `yes`: it was also blocked while this one worked. The block was added during the run |
| `something_wanted_in_the_reply` | Whether the request wants something said in the message that comes back with the files, as an AI reader of the requests saw it: `yes`, `maybe` or `no`. Empty where nobody asked, because the graders had the covering note from the start |
| `graders_saw_covering_note` | `yes` if the grades here come from graders who also had the AI's covering note |
| `complaints_answered_by_covering_note` | How many of the graders' complaints the covering note answers entirely, where they did not see it. They are marked in mistakes.csv and left_for_a_person.csv |
| `verdict` | The checker's verdict in one or two sentences |
| `folder` | Where the assignment is in this repository |
| `outside_judges, outside_judges_who_say_nothing_is_left, outside_minutes_left_average` | How many judges from other companies said what is left to do, how many of them said nothing, and the average of their minutes. Empty where none was asked |

## The five aspects in judges.csv

- **accuracy**: facts, figures and quotations are right, and claims go no further than the evidence
- **coverage**: it does everything that was asked and tells the reader what they need to know
- **judgment**: it shows knowledge of the trade: the right priorities, and advice that would work
- **clarity**: its reader can find and follow what matters
- **finish**: layout, drawing, sound or writing is up to the standard of the trade

Each says whether the work is better than, about the same as, or worse than what experienced people in the job normally hand in.

## Good to know

- When the study ran, Claude Opus 5.6 had no public name. The programs and records of the run used another one, which is not public, and this repository has `claude-opus-5-6` in its place.
- Three judges were also asked, for every assignment, how many of 100 experienced professionals would hand in something better. This study does not report that measure, and the answers are not in this repository.
- Near the end of the run, 46 everyday tasks, 11 demanding ones and a few of those done a second time were begun by two to four computers at once, each with an assignment of its own. The version that was finished last is here, whatever its result.
- In everyday task 17717 and demanding task 21168, another model had answered parts of the first version, so the task was done again from the start. The second version is here.
- That a confirmed mistake that matters rules out "no human effort needed" was decided on December 12, 2026, after the first results had been read. By the judges' answers alone, 75% of the everyday and 28% of the demanding assignments would need no human effort. These answers are still in the tables, in `minutes_left_by_the_judges_alone` and `judges_of_3_who_say_nothing_is_left`.
- The 48% on the front page, for the case that judges from other companies are right, is an estimate for all 5,324 everyday assignments. It is the share by the graders here, plus the average difference between the two drawn judges and the graders on the 837 judged assignments, plus the average difference between the stronger judge and the two drawn ones on the 199 that it saw. In the first difference each assignment is weighted by the number of everyday assignments in its job. A confirmed mistake that matters rules out "no human effort needed" for these judges too. The interval comes from drawing the jobs again 4,000 times.
- The 33% of the neutral judge on the front page is the share of 70 assignments where the judges here, with the neutral judge's list of mistakes in hand, left nothing to do and this list has no mistake that matters. For 11 of them nobody had reported any mistake, so there was nothing to rule on and the answer of the graders here stands. On 11 December, from the files alone, it was 31% of 67.

The credit for O\*NET and for pay and employment figures is on the [front page](../README.md#sources-and-rights).
