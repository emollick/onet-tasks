# The programs: how all of this was made, and how to run it again

[Front page](../README.md)

Everything in this repository was made by AI agents driven by the programs in these folders. They are the programs as they ran, except
that the name the model had then, our own folders, and the owner's name and account were replaced, and a few remarks between ourselves
taken out; each folder's `CHANGES.md` says what was changed in which file, with counts, and nothing else was touched.

| Folder | What it does |
| --- | --- |
| [`run/`](run/README.md) | Choosing the O*NET tasks, writing each assignment, doing the work, grading it, the second grading with the AI's covering note, and the tests of the graders |
| [`team/`](team/README.md) | The team of AI reviewers that went over every finished task, and the fresh grading of each new version |
| [`outside/`](outside/README.md) | The judges from other companies, through OpenRouter, and the counting of their answers |
| [`map/`](map/README.md) | The map: its data, its texts, its page code, its tests, and a second count of every figure it shows |
| [`publishing/`](publishing/README.md) | The programs that turn the run's own folders into the pages and tables of this repository |

Two more sets of programs are already elsewhere in this repository: the paper's analysis is in
[`analysis/programs/`](../analysis/programs/), and the first test of the reviewers, on 200 assignments, in
[`fixing-mistakes/code/`](../fixing-mistakes/README.md). Every prompt that an agent was given is in [`prompts/`](../prompts/README.md)
as plain text, in the order it was used, and all the results are in [`data/`](../data/README.md).

## Before you start

Linux with root, because every agent works in a mount namespace of its own; the `claude` command line program with an account that may
run as many agents as this takes; and about twenty agents at a time on a machine with four cores and 16 GB. `bash setup.sh` in `run/`
installs the rest and must end with `ready`. Each step leaves a file behind when it is done, so any program can be stopped and started
again.

Our own folders have other names here: `/mnt/shared` is a folder that all the machines see, `/home/study` is one on the machine's own
disk, and `/tmp/scratch` is for passing files. Make them, or links with these names to folders of yours. Keep the first under `/mnt` and
the second under `/home`, because the box in which each agent works hides those two places from it. The machines were called `m1` to `m13`.

**Nobody has run this whole chain afresh on an empty machine**, so take the order below as a description of what was done, not as
a tested installation script.

## From start to finish

**1. Choosing the tasks** — `run/`
1. `prep.py <folder with the O*NET 31.0 workbooks> onet.json`: jobs, task statements, importance, work activities.
2. `classify.py onet.json A 40` and `classify.py onet.json B 40`: two coders, each on its own, say for every statement whether it is
   computer work, partly, or not. Coder A is this study's model; coder B is another Claude model, named in line 6.
3. `agree.py`, then `adjudicate.py` where the two disagree, then `finalize_sort.py`. That gives `final.json`: 5,327 computer tasks.
4. `order.py order.json`: the order of work, one task from every job first, then a second from every job, and so on.
5. `partly.py partly.json`: how the partly-computer tasks split. The map shows this; nothing is attempted.

**2. The run** — `run/`
- `run2.py` does every step of one task: an author writes the assignment and the files that come with it; a worker does the work; two
  inspectors test it, each on its own; a checker rules on every mistake they report; three judges place the work among a hundred
  professionals; three estimate how long a person would need; three say what is left for a person to do; and a record and an archive are
  written. `common.py` starts each agent in its own folder with its own copy of the disk, and no internet for authors and workers.
- Everyday work: `bash go.sh m1`. Demanding work: `bash go3.sh m1`, which is the same program with `ONET_LEVEL=hard`. What a
  machine is to do stands in `run2/plan.json` and `run3/plan.json`, for example `{"m1": {"ranges": [[0, 5327, 1]], "conc": 20}}`.
- The prompts: `everyday.py` (author of everyday work), `prompts.py` (author of demanding work, and the worker for both), `judge3.py`
  (inspectors, checker, judges), `judge4.py` (hours, and what is left). `seeds.py` draws names, places, the size of the organization and
  the tone of the request, so that the assignments do not come out alike.
- `--check-share 40` for everyday work, `30` for demanding: for one task in so many, a hurried and a spoiled version are made and graded
  as well, as a test of the graders.
- A demanding task that ran out of its seventy minutes five times was given six hours: `long_go.py`, and `long_in.py` puts the result in
  place.

**3. The second grading, with the AI's covering note** — `run/`
- At first the graders did not see the message that came back with the files; since 12 December they do, at both levels, and everything
  graded before was graded again: `message.py` (which requests ask for something in the reply), `regrade.py` (the same graders, with the
  message), `merge_fast.py` (puts the second grading in place and keeps the first).
- Starting afresh, this step is not needed: take `HARD and` out of line 17 of `run2.py` and the graders have the message from the start at
  both levels.
- `fixlist.py`, then `fix5.py`: where the judges leave nothing to do although a mistake that matters was confirmed, three more agents
  (`judge5.py`) say how long it takes to put right. `times.py` holds the rule for "no human effort needed", and is the only place where
  that rule stands.

**4. The tests of the graders, and people's work through the same graders** — `run/`
- GDPval: `gdp_pick.py` draws the 98 tasks from the public file, `gdp.py` has the model attempt them, `gdp3.py` puts the professionals'
  work and the AI's through the graders of step 2, `gdp_again.py` does it with the covering note, `hours4.py` and `time4.py --source gdp`
  ask about time. GDPval's own requests and the professionals' files are not in this repository and are not republished.
- Planted mistakes: `planted2.py`, `planted_msg.py`. The same work graded twice: `twice_msg.py`, `twice_sum.py`. The same task done
  twice: `twice.py`. Whether any other model answered, and whether anybody reached the internet: `models.py`, `fmodels.py`, `offline.py`.

**5. The team of AI reviewers** — `team/` (needs steps 2 and 3)
- `stages.txt` and each stage's `settings.json` say which level, how many rounds, and how many first tries are graded again as a control.
  `orders.py` makes the lists and shares them out, `longlist.py` names the tasks that need more time, `extras.py` makes the three small
  stages.
- `factory.py` does the work of one task: unpack the first try, two reviewers, the revision, a fresh grading, the comparison, the record.
  Whether a round counts as having changed nothing is decided by `stays()` in the same file. `loop_prompts.py` holds every prompt of the
  reviewers, the revision and the comparison; `stream.py` talks to the AI that revises; the grading is the run's own, in `team/run/`.
- `bash go.sh` and `bash long.sh` start it; `lead/end.sh` runs every check and table afterwards, and `lead/whole.py`, `lead/sample.py`
  and `lead/late.py` work out the figures.

**6. The judges from other companies** — `outside/`
- `make_demanding.py`, `make_everyday.py` and `make_gdp_pairs.py` write the plans; `outside.py` runs the judges through OpenRouter, each
  in the locked box of `box.py`, with the same files and the same questions our own graders had; `report.py`, `ranges.py`, `two_judges.py`
  and the rest count what came back. The key is read from the environment and is not in these files.

**7. The map** — `map/`
1. Once: `wages.py onet.json wages.jsonl`, `layout.py` (a place for each of the 18,838 task statements), `build_base.py`.
2. `unpack2.py <records>`, `kinds2.py`, `changed_run.py <the team's folder>`, `overlap.py e` and `overlap.py h`.
3. `pagecode.sh`: the page code, which is `site-src/v7` with `site-src/v8/patch8.py` on top (that adds the switch between one try and the
   team of AIs).
4. `local.sh`: all texts and data in the right order. The result is a folder of plain files that any web server will serve.
- `state.py` holds the switches (which levels the map shows for the team, and that the measure about a hundred professionals is hidden),
  `model_name.py` the name the site gives the AI, and `say2.json` and `titles.json` the texts written by hand.

**8. The checks** — `map/checks/` and `publishing/`
- `map/checks/` counts every figure of the map a second time, from the graders' own answers in the archives, with none of the code above;
  `site-src/tests/` tests the pages in a browser. In `publishing/`, `round.sh` builds this repository: it unpacks what is finished, has
  every file read by an agent before it is published, marks files that could pass for real papers, writes the pages and tables, checks
  every page and link, and pushes what is new.

## What a repeat will not give back

- **The same figures.** The model, its graders and the safety filter are not constant over time. The authors write new assignments; only
  their settings and the order of work are fixed.
- **The same name.** When the study ran, Claude Opus 5.6 had no public name. The programs and records of the run used another one, which is not public, and this repository has `claude-opus-5-6` in its place. Other models keep their names.
- **The same stopped tasks.** Which tasks a safety filter stopped is not reproducible. The ones that have no result here are named on the
  pages that report them.
- **One change during the run.** From 02:19 UTC on 14 December a setting (`switchModelsOnFlag: false`) ends a call that the filter stops.
  Before that the program would go on with another Claude model by itself, and such answers were thrown away. So the answers that count
  come from one model throughout, but the mechanics differ either side of that hour.
- **GDPval's own files.** The requests and the professionals' work are not here and may not be republished; only our grades of them are.
- **What the runs cost.** No prices and no token counts are published anywhere in this repository, and the ledgers in which each agent's
  own numbers were kept are not here either.
