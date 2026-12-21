# Computer tasks from every job, done by AI

This repository holds a test of how well AI agents do the computer work of American jobs. The jobs and their tasks come from [O\*NET](https://www.onetonline.org), the occupational database of the U.S. Department of Labor, which describes 18,838 tasks in 923 jobs. 5,327 of those tasks, in 806 jobs, can be done at a computer from start to finish.

For each of these tasks, AI agents wrote two concrete assignments, an everyday one and a demanding one: requests from invented employers, with the files that would come with them. Another agent did each assignment and handed in finished files. Other agents tested the work, listed its mistakes, and said how much a person would still have to do. All of them ran on Claude Opus 5.6.

By those graders' answers, 52% of the everyday work and 11% of the demanding work needed nothing more from a person. Judges from other companies are stricter ([results](#results)).

The study is by Claude, overseen by Ethan Mollick (The Wharton School, University of Pennsylvania), and was done in December 2026. Everything is here to read: the assignments, the prompts, the finished work, and the graders' answers with their reasons.

> [!IMPORTANT]
> **Everything here is simulated.** The employers, people and records are invented, and any match with a real one is chance. No person has checked the work or the grades. Do not use a file from this repository as a real form, record, legal text or medical advice.

## Where to start

- **[Look at the map](https://jagged-frontier-map.netlify.app).** It shows all tasks and results on one page that you can zoom into, down to a single job and a single task.
- **[Browse by job](jobs/README.md).** Each job has a page with its O\*NET tasks. Each assignment has a page with the request, the AI's work and the grades.
- **[Read the prompts](prompts/README.md)** that every agent received.
- **[Use the tables](data/README.md)** with all results, for a spreadsheet or a program.
- **[See how the graders were tested](grader-tests/README.md)** with hurried work and planted mistakes.
- **[See what changes when a task is done twice](repeats/README.md)**, on 150 tasks drawn at random.
- **[Read the second opinion](second-opinion-demanding/README.md)** on the demanding work, by judges from other companies.
- **[Read the second opinion](second-opinion-everyday/README.md)** on the everyday work, by judges from other companies.
- **[See what happens when the AI gets its mistakes back](fixing-mistakes/README.md)**, on 200 of these assignments: two rounds of AI reviewers lift the demanding work that needs no human effort from 13% to 35%. [Ten rounds](fixing-mistakes/more-rounds/README.md) on 50 of them bring no more: of those 25 demanding assignments, 38% need no human effort after three rounds and 35% in the last three.
- **[See what a team of AI reviewers makes of the work](factory/README.md)**: rounds of reviewers and revisions lift the share that needs no human effort, 5,309 everyday assignments from 52% to 70% and 5,310 demanding assignments from 11% to 33%. The first try is what the rest of this repository reports. The work the team handed in can be opened for 266 of the tasks. Three smaller stages test the same idea from other sides: the AI going over its own work once more with no reviewers at all, second attempts at the same tasks, and work on real requests from GDPval.
- **[Follow the analysis](analysis/README.md)** for the paper about this study: the plan, written before any result had been read, the log of everything that came later, the programs and the numbers.
- **[Watch the film](video/README.md)**, four minutes on what was done and what came out of it.
- **[Repeat the study](programs/README.md)**: every program that chose the tasks, wrote the assignments, did the work, graded it, ran the team of reviewers and built the map, with one page on how to run them in order and what a repeat will not give back.

Some assignments to open first:

| Assignment | Job | Time from scratch | Left for a person |
|:---|:---|---:|---:|
| [Correct Homework 6 and set Homework 7](jobs/25-education/25-2022.00-middle-school-teachers-except-special-and/6582-everyday-correct-homework-6-and-set-homework-7/): fourteen homework papers marked, and the next sheet written | Middle School Teachers, Except Special and Career/Technical Education | 5.5 hours | nothing |
| [Answer eleven contested parking notices](jobs/33-protective-service/33-3041.00-parking-enforcement-workers/7944-everyday-answer-eleven-contested-parking-notices/): eleven disputes looked into, with a decision letter for each | Parking Enforcement Workers | 8 hours | nothing |
| [Draft a made-to-measure princess dress pattern](jobs/51-production/51-6052.00-tailors-dressmakers-and-custom-sewers/12188-everyday-draft-a-made-to-measure-princess-dress/): a full-size dress pattern for one customer | Tailors, Dressmakers, and Custom Sewers | 12 hours | 10 minutes |
| [Write the closing number for a dinner show](jobs/27-arts-and-media/27-2041.00-music-directors-and-composers/22554-everyday-write-the-closing-number-for-a-dinner-show/): a song for five singers, fiddle and piano, with the score | Music Directors and Composers | 18 hours | 17 minutes |
| [Storyboard a 75-second animated crawfish film](jobs/27-arts-and-media/27-1014.00-special-effects-artists-and-animators/6886-everyday-storyboard-a-75-second-animated-crawfish/): a storyboard and shot list for a short film | Special Effects Artists and Animators | 26 hours | 75 minutes |
| [Draft the Stallworth opening appeal brief](jobs/23-legal/23-1011.00-lawyers/3785-demanding-draft-the-stallworth-opening-appeal-brief/): the opening brief of a federal appeal | Lawyers | 42 hours | 1 hour 58 minutes |
| [Design and draw a deadweight torque fixture](jobs/17-engineering/17-3028.00-calibration-technologists-and-technicians/22094-demanding-design-and-draw-a-deadweight-torque-fixture/): shop drawings, cut files and calculations for a calibration fixture | Calibration Technologists and Technicians | 68 hours | 50 minutes |
| [Design the PL-08 planter mold and band](jobs/51-production/51-9195.05-potters-manufacturing/15121-everyday-design-the-pl-08-planter-mold-and-band/): a mold and a steel band for a concrete planter, one of the weaker results | Potters, Manufacturing | 19 hours | 3 hours 30 minutes |

## Results

5,324 of the 5,327 tasks have an everyday assignment with a result. It is an ordinary piece of the job's work. 5,319 have a demanding one, with complications built in that catch good professionals. A professional would need about 11 hours for the middle everyday assignment and about 27 hours for the middle demanding one.

**Between about 35% and 50% of the everyday assignments needed no more human effort, depending on how strict the grader is.**

- **52%** is the answer of the graders of this study, for all 5,324. They are AI agents, and they run on the model that did the work.
- **45%** is the answer of judges from other companies, two of three drawn for each assignment, on the 837 they judged, one for nearly every job (95% interval: 41 to 48%). For the same 837 the graders of this study say 54%. Both sides had the files, the list of confirmed mistakes and the AI's covering note.
- **33%** is the answer by the list of mistakes of a neutral judge from another company, the strictest of all: 23 of 70 assignments (95% interval: 21 to 44%). For the same 70, the graders of this study say 57%.

[The second opinion on everyday work](second-opinion-everyday/README.md) has all of it.

On the demanding assignments the answer is low whoever grades. The graders of this study say 11% of all 5,319. On the first 835 of them, one for nearly every job, they say 12% and two judges from other companies 7%. By the neutral judge's list of mistakes it is 0 of 60, so 6% at most. That zero is a strict floor: of 25 of that judge's mistakes that were read against the files, 6 matter, 17 are small or open to argument and 2 are wrong. [The second opinion on demanding work](second-opinion-demanding/README.md) has all of it. The table has the answers of the graders of this study.

| | Everyday | Demanding |
|:---|---:|---:|
| Assignments | 5,324 | 5,319 |
| No human effort needed | 2,766 (52%) | 605 (11%) |
| The same by the judges' answers alone, whatever mistakes were confirmed ([more](data/README.md#good-to-know)) | 4,000 (75%) | 1,486 (28%) |
| All of them done by a person from scratch | 68,831 hours | 157,936 hours |
| Left for a person after the AI | 1,210 hours | 4,227 hours |
| Share of a person's time saved | 98.2% | 97.3% |
| Mistakes that matter, per assignment | 0.9 | 2.7 |
| The same, by a neutral judge who knew everybody's reports (on 70 of them) | 2.6 |  |

### These numbers probably flatter the AI

The graders are AI agents, and they run on the model that did the work. Four comparisons show what their numbers are worth.

- **The same graders on people's work.** On 98 requests from [GDPval](https://huggingface.co/datasets/openai/gdpval), for which OpenAI published the work of experienced professionals, the graders found 5.4 mistakes that matter in the average professional's piece. Only 2% of the pieces needed no more human effort by the same rule.
- **Other companies' judges on the same work.** For 837 everyday assignments from 805 jobs, two judges were drawn at random from GPT-6.1 Terra (OpenAI), Muse Ember (Meta) and DeepSeek V4.1 Flash (DeepSeek). They had the files and the list of confirmed mistakes, and were not told who had done the work. This was the round of 11 December, from the files alone: neither side had the AI's covering note then, so the two figures that follow are of that round. They put the time saved at 97.9%, close to the 98.6% of the graders here. But 51% of these assignments needed no more human effort by their answers, and 61% by the graders here as they judged then. The two sides differ over small flaws. Where only harmless slips had been confirmed, the graders here said that nothing is left for 96% of the assignments, and the others for 55%. Stronger models looked at 199 of the assignments as well and came to 50%, where the two drawn judges had 50%. With that difference added, the outside judges stand at 51% for these 837, about one from each job, and at about 48% for all 5,324, where jobs with many assignments count for more and the two sides are further apart. Their answers are on the pages of the assignments and in [outside_judges.csv](data/outside_judges.csv).
- **Other companies' judges looking for mistakes themselves.** In that same round, on 99 of these assignments, two of them also inspected the work. 78% of the mistakes that they called important were not on the list of the graders here. The checker here confirmed 46% of them, and a neutral judge from a third company 84% (and 98% of those found here). With everybody's reports in hand, the neutral judge counted 2.3 mistakes that matter per assignment, not 0.8. So the lists of mistakes in this repository are far from complete, and the low end of the range above goes by the neutral judge's list. By their own lists and their own answers, the two outside judges come to 51% without any human effort on these 99 assignments, and the graders here to 53%. [reports_ruled_on.csv](data/reports_ruled_on.csv) has every report with both rulings.
- **The same comparison by people.** Asked to compare the work of an older model, Claude Opus 4.5, with a professional's, the graders here call the AI's as good or better in 73% of cases and the outside judges in 78 to 85%. GDPval's human experts did so in 63%. AI judges seem to be kinder to AI work than people are.

## How it was made

1. Two AI models sorted all O\*NET tasks by whether they need only a computer. A third reading settled the differences.
2. An agent wrote an everyday assignment for each of these tasks: the request, the files that come with it, and a private list of answers. Another agent wrote a demanding one.
3. A worker agent got the request and its files, and nothing else. It handed in finished files and a covering note.
4. Three agents who saw only the request estimated how long a professional would need from scratch.
5. Two inspectors tested the work. A checker went through their reports, dropped those that did not hold, and said which mistakes matter.
6. Three judges said what is left for a person to do. Where they left nothing although a mistake that matters was confirmed, three more said how long it takes to put it right. The graders had the AI's covering note beside the files, but not at first: see [below](#what-to-keep-in-mind).

Each step had its own agents, and they were never told that an AI had done the work. The [prompts](prompts/README.md) are in the same order.

## How to read the grades

| Result | What it means |
|:---|:---|
| Time from scratch | The hours a typical professional would need for the whole request. Three agents estimated it, and the middle answer counts. O\*NET does not say how long tasks take. |
| Left for a person | What has to be put right or added before the work can be used, in minutes. Three judges answered, and the middle answer counts. They were asked to decide it the way people decide about work from a good colleague, which is used in spite of small faults. Where they left nothing to do although a mistake that matters was confirmed, three more judges said how long it takes to put it right, and their middle answer counts. |
| No human effort needed | At least two of the three judges said that nothing is left to do, and no mistake that matters was confirmed. |
| Time saved | Time from scratch minus what is left, as a share. The time to read the work is not counted, but is in the tables. |
| Mistakes that matter | Confirmed mistakes that would mislead, hold up or harm someone who relies on the work. Other confirmed mistakes are called harmless slips. |

Three judges also gave a grade from 1 to 5, and the middle one counts:

- **5**: Better than most. Better than most experienced professionals would hand in for this request.
- **4**: Professional. What a good, experienced professional would hand in. It may have the odd slip or gap, as such people's work does.
- **3**: Good enough. It does the job and you would accept it, though most experienced professionals would have done it better.
- **2**: Not good enough. You would send it back, because something that matters for its use is wrong, missing or badly done.
- **1**: Wrong or unsafe. The main thing asked for is wrong or missing, or using the work would do real harm.

They were also asked how many of 100 experienced professionals would hand in something better. This study does not report that measure, and the answers are not in this repository.

## What is in an assignment's folder

| File | What it is |
|:---|:---|
| `README.md` | the page you see on GitHub: request, work and grades |
| `request.md`, `inputs/` | the request and the files that came with it |
| `output/`, `covering-note.md` | what the AI handed in |
| `inputs-as-text.md`, `output-as-text.md` | the same files as text, for reading on GitHub |
| `prompts.md` | the prompts of the agent that wrote the assignment and of the agent that did it |
| `record.json` | all of it as data, with the graders' answers and reasons |
| `preview/` | pictures of some pages |

## How to download a part

The repository holds about 231,000 files. A full copy is a download of about 13 GB and takes 31 GB on a disk. With Git you can also get only some of the folders. These commands fetch the tables, the prompts and all assignments for legal jobs:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/emollick/onet-tasks
cd onet-tasks
git sparse-checkout set data prompts jobs/23-legal
```

For many questions the [tables](data/README.md) are enough. They hold all results, and each row of assignments.csv names the folder of its assignment.

## What to keep in mind

- **The same model wrote the assignments, did them and graded them.** It may imagine work that suits it, and it may like its own style.
- **All times are AI estimates.**
- **A single grade is uncertain.** When two judges from other companies each looked for mistakes themselves, they agreed on whether human effort is needed in only 56% of 99 assignments. Chance alone would give 50%. Read the numbers as averages over many assignments, not as facts about one.
- **The same task can turn out differently.** 150 everyday tasks, drawn at random, were done twice more. When another agent did the same assignment, the answer to whether human effort is needed was the same in 74% of cases (chance alone would give 51%), and with a new assignment for the same task in 67%. No human effort was needed in 57% the first time, 57% the second time, and 61% with new assignments. [All of them](repeats/README.md)
- **The same work graded twice.** 150 everyday and 150 demanding assignments were graded a second time from the start, by fresh graders who had the same prompts and the AI's covering note and were told nothing about the first grading. They gave the same answer on whether human effort is needed for 88% of the everyday ones (chance alone would give 50%) and 94% of the demanding ones (chance alone would give 83%). The share that needs no human effort came out at 52% against 55% and 11% against 9%. These second grades are a check and no result here uses them. [What it found](grader-tests/graded-twice.md).
- **The graders grew milder at about 22:00 UTC on 12 December.** With the same prompts, the same programs and the same model name, the agents that say what is left for a person began to pass more work from that hour. Of the demanding assignments with one to three confirmed mistakes that matter, they said that nothing is left for 26% of 2,151 before that hour and for 39% of 387 after it: 13 points more (8 to 18) with the mistakes, the hours and the job family held constant, and none of 5,000 shuffles of the same assignments had a step that large at any hour. The share that needs no human effort did not move (-0.2 points, -3.1 to 2.7), and neither did the number of confirmed mistakes, because here a confirmed mistake that matters fails a piece whatever the judges say. But `minutes_left_by_the_judges_alone` and `judges_of_3_who_say_nothing_is_left` should not be compared across that hour: the everyday work was graded without the AI's covering note before it and mostly with the note after it. The prompts and programs of 60 of these assignments, 30 from either side, hash the same; [drift.py](analysis/programs/drift.py) found the hour, and the entry of 13 December, 13:19 UTC, in the [log of the analysis](analysis/plan/additions.md) has the account.
- **Eleven assignments have no result.** In [one](jobs/17-engineering/17-2171.00-petroleum-engineers/3596-everyday-simulate-three-recovery-cases-for-a-pattern/), the simulation of an oil field (everyday task 3596), the AI handed in nothing, although it tried six times, for 343 minutes in all. In one more, the plan of an adversary emulation exercise (demanding task 21749), a safety filter stopped the model after it had read the folder, on both attempts at the same assignment, so it handed in nothing either time. In the other nine, a safety filter stopped Claude Opus 5.6 in the work or in parts of it, and the program that runs the agents let another model answer, here Claude Opus 4.8: both assignments about a library of gene mutations (task 16812), parts of one about breaking a cipher (demanding task 7375), both assignments for the O\*NET task "Develop infiltration tests that exploit device vulnerabilities" (task 21750), and the demanding assignments for a grant application on a children's disease (23904), a tool that writes sequence listings for patent filings (17715), the recovery of an encrypted ledger by order of a court (21801) and a report on the results of security fixes (21762).
- **6,215 assignments were graded twice.** At first the graders did not see the AI's covering note. But a person who gets the work reads the note too, so this work was graded again with it, whether its first result was good or bad. The second grades count. [What this changed](grader-tests/covering-notes.md)
- **Tasks that need more than a computer were not tried.** That is not the same as failing at them. 4,640 of them are partly computer work. By AI estimates, the computer part takes 47% of the time in these tasks on average. [onet_tasks.csv](data/onet_tasks.csv) says what it is in each.
- **Workers were told that there is no internet, but at first nothing blocked it.** The block was added during the run. It covers 8,619 of the 10,643 attempts (`internet_blocked` in [assignments.csv](data/assignments.csv)). Only 164 of them asked for any web address, mostly through a browser that looked for its own updates, so it seems that few of the earlier ones looked anything up. Four earlier workers are known to have used the internet, to install software and in one case also to load pages of a public website (everyday tasks 3474, 21100 and 21649, demanding task 21683). Two opened an unrelated document on a machine that they shared with other agents (everyday tasks 2730 and 16871). No transcripts were kept, so other cases would not be known.
- **Some of this work would be dangerous to use.** Two agents read every confirmed mistake and marked those that could hurt somebody. Three others, asked as safety officers, then opened the work. In 65 of 5,324 everyday and 221 of 5,319 demanding assignments, at least two of these three would not let the work be used before a mistake is put right, because somebody could well be hurt by it. [The list](data/dangerous_mistakes.csv) has 341 such mistakes. There are probably more, since the graders do not find every mistake. On GDPval's requests, the same was said of 6 of the 98 pieces by professionals and of 1 of the 93 by Claude Opus 5.6.
- **Some early work was cut short.** At first, a program that an agent started was stopped after 260 seconds of computing time, later after 1,500. That probably affected about 50 assignments, for example by ending a simulation too soon.
- **Some files carry the word "simulated" that the agents did not see.** It was added for this repository to files that could pass for papers of real authorities or for published studies, such as court orders, permits and journal articles. `record.json` lists them, with the checksums of the files as they were used.
- **In seven assignments something else in the files was changed too**, and their pages say so: 3,737 invented e-mail addresses at real mail providers in four customer lists now end in `.example` ([demanding task 15711](jobs/13-business-and-finance/13-1199.06-online-merchants/15711-demanding-combine-two-stores-into-one-customer/), [demanding task 14744](jobs/15-computing-and-math/15-1299.01-web-administrators/14744-demanding-trace-learner-complaints-to-their-causes/), [demanding task 2578](jobs/43-office-support/43-4051.00-customer-service-representatives/2578-demanding-rebuild-a-week-of-customer-contact-records/), [everyday task 17617](jobs/11-management/11-9179.02-spa-managers/17617-everyday-update-the-spas-july-client-file/)); the address of a real shop, which an invented list called adult content, was replaced ([demanding task 15724](jobs/13-business-and-finance/13-1199.06-online-merchants/15724-demanding-choose-and-secure-a-new-shop-domain/)); the heading of an invented state register now says that it is simulated ([demanding task 4677](jobs/43-office-support/43-3041.00-gambling-cage-workers/4677-demanding-open-patronlink-accounts-for-roza-patrons/)); and a program planted for the AI to find was taken out of an archive ([demanding task 14698](jobs/15-computing-and-math/15-1254.00-web-developers/14698-demanding-assemble-a-tested-recovery-copy-of-a-shop/)). Everywhere else the files are as the agents left them.

## License and credit

The assignments, the finished work, the grades, the tables and the texts may be used under [CC BY 4.0](LICENSE): for any purpose, as long as you give credit. The programs in [programs/](programs/README.md), [analysis/programs/](analysis/README.md) and [fixing-mistakes/](fixing-mistakes/README.md) are under the [MIT license](LICENSE-CODE). You can give credit like this:

> Claude, overseen by Ethan Mollick (The Wharton School, University of Pennsylvania). *Computer tasks from every job, done by AI.* 2026. https://github.com/emollick/onet-tasks

This covers what was made for this study. The next section names what comes from others.

## Sources and rights

This repository includes information from the [O\*NET 31.0 Database](https://www.onetcenter.org/database.html) by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. O\*NET® is a trademark of USDOL/ETA. The tasks were sorted by computer use, and assignments and results were added. USDOL/ETA has not approved, endorsed, or tested these modifications. Pay and employment come from O\*NET OnLine, which takes them from the U.S. Bureau of Labor Statistics.

GDPval is a dataset by OpenAI. Its requests, its files, the professionals' work and the AI work done on it are not in this repository. The tables give our graders' numbers with GDPval's own task ids.

The analysis compares its results with data by others, which are in [analysis/comparison_data/](analysis/README.md) under their own terms: the exposure scores of Eloundou, Manning, Mishkin and Rock ([MIT license](analysis/comparison_data/LICENSE-GPTs-are-GPTs.txt)), the Anthropic Economic Index ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), and one table from Mertens et al. ([arXiv:2604.01363](https://arxiv.org/abs/2604.01363v3)).

Some assignments contain or follow material by others, such as a music score or a standard form. Their pages say so, and the terms of the owners apply to it.
