# The programs that made this repository

[Front page](../../README.md) · [all the programs](../README.md) · [what was changed in them](CHANGES.md)

These are the programs that turn the run's own folders into the pages and tables of this repository: they unpack what is finished, build a folder for each assignment, write the front page and the tables, mark files that could pass for real papers, have every file read by an agent before it is published, check every page and link, and push what is new. `round.sh` runs them in order.

**Not here.** The programs that fetch from our own machines (`refresh.sh`, `prefetch.sh`, `sync_src.sh`, `sync_regrade.sh`, `take_next.sh`, `pre.sh`) are not here: they only copy files between folders of ours. Three small files that the tools read are missing as well: `versions.json`, the checksums that tell the versions of the run's programs apart, because the name that the model had then could be worked out from them, `private_fixes.json`, a few remarks between ourselves that were taken out of the programs, and `left_out.json`, the sentences of the log from which `tools/hide.py` takes the answers that this study does not report.

## The programs

- [`round.sh`](round.sh) — One round: fetch, read, build and check what has been finished since the last time. Nothing is uploaded: read round.txt first, then run python3 tools/new.py /mnt/shared/repo/findings/flags.jsonl scan_repo.jsonl --ok; python3 tools/upload.py /home/study/onet-tasks
- [`ahead.sh`](ahead.sh) — work ahead for the next step: fetch the demanding tasks that have been finished since, have them read, recognize the text in their scans and have that read too. Nothing is built. take_next.sh moves them to their place when a new map has them
- [`screen_all.sh`](screen_all.sh) — read everything that has been unpacked and not been read yet; results also go to the shared folder
- [`tools/build.py`](tools/build.py) — Write the public repository from the finished tasks of the O*NET run. Every finished task becomes one folder that can be read on GitHub.
- [`tools/pages.py`](tools/pages.py) — Write everything in the repository that is not an assignment's own folder: pages for jobs and families, the front page, the prompts, the tables, the checks on the graders.
- [`tools/hide.py`](tools/hide.py) — Takes the answers to one question out of the records and tables: of 100 experienced professionals, how many would hand in something better? The study does not report this measure. The question itself stays in the graders' prompt and in the programs. Run it after build.py and pages.py.
- [`tools/front.py`](tools/front.py) — The front page and the page that explains the tables.
- [`tools/astext.py`](tools/astext.py) — A readable text version of any file of an assignment, in Markdown, so that people can read it on GitHub and an agent can check it. text_of(path) -> (kind, text): kind is 'md' (Markdown as it stands), 'code' (to be put in a fenced block) or 'none' (nothing to read; text says why).
- [`tools/names.py`](tools/names.py) — What the repository calls things. The model's name stands in ID and NAME, and whatever is built or copied takes it from here: after a change, build everything again.
- [`tools/stamp.py`](tools/stamp.py) — Put the word "simulated" on files that imitate papers of real authorities, so that nobody takes a page for a real one when it is passed on alone. Nothing else in the file changes.
- [`tools/studies.py`](tools/studies.py) — Find assignments with studies laid out like published ones, so that they can get a note and a stamp in notes.json.
- [`tools/notes.json`](tools/notes.json)
- [`tools/exceptions.json`](tools/exceptions.json)
- [`tools/titles.json`](tools/titles.json)
- [`tools/no_result.json`](tools/no_result.json)
- [`tools/license-cc-by-4.0.txt`](tools/license-cc-by-4.0.txt)
- [`tools/license-mit.txt`](tools/license-mit.txt)
- [`tools/mit_gpts.txt`](tools/mit_gpts.txt)
- [`tools/screen.py`](tools/screen.py) — An agent reads every assignment and what was handed in, and reports what should not be public or needs a warning.
- [`tools/screen_scans.py`](tools/screen_scans.py) — The reading agents see files as text. Here an agent reads what ocr.py recognized in an assignment's scanned pages and pictures, and what it finds is added to the first reader's findings (with "from": "scan"), so that build.py marks such files too.
- [`tools/ocr.py`](tools/ocr.py) — Text in scanned pages and pictures, read by a program (tesseract), for the agents that read every assignment before it is published: they see files as text, so a court order that was handed over as a scan would pass them unseen. text(path) gives the recognized text of a PDF's pages without text, or …
- [`tools/scan_ocr.py`](tools/scan_ocr.py) — The same search as scan.py, in the text that ocr.py recognized in scanned pages and pictures: names, keys, paths and account details that only a person would see in a picture. Also numbers of prescribers and of people that look real.
- [`tools/classify_text.py`](tools/classify_text.py) — The sorting prompts, taken from classify.py without starting it.
- [`tools/deep.py`](tools/deep.py) — Open a file as far down as it goes and yield (where, bytes or text) pieces: the raw bytes, the members of zip containers (Office files included, nested ones too), PDF text, metadata, attachments and decompressed streams, SQLite text, image metadata.
- [`tools/check.py`](tools/check.py) — Check the repository before it is uploaded: links, sizes, names.
- [`tools/lint.py`](tools/lint.py) — Turn the pages into HTML as GitHub does and look for signs of Markdown that did not work.
- [`tools/scan.py`](tools/scan.py) — usage: scan.py <out.jsonl> <folder> [folder ...]: look into every file for the patterns in PAT and write what is found. What was found in a file is kept by the file's checksum in <out.jsonl>.seen, so a second run only opens files with new content.
- [`tools/new.py`](tools/new.py) — What nobody has looked at yet: new findings of the reading agents and new hits of scan.py.
- [`tools/big.py`](tools/big.py) — Puts a file that GitHub will not take into parts, in what is published.
- [`tools/defang.py`](tools/defang.py) — Makes harmless, in what is published, a program that was planted in an assignment and that would work if somebody installed it.
- [`tools/soften.py`](tools/soften.py) — Takes out of what is published a few invented details that could touch a real person or a real shop: thousands of made-up e-mail addresses at real mail providers (in four assignments that hold whole lists of customers), a real shop's address in a list that calls it something it is not, and the …
- [`tools/late.py`](tools/late.py) — Minutes of attempts that needed more than one go. A go that was cut off by the limit of 70 minutes, or that the service broke off, goes on in the same folder, but run.json holds the last go only. The same rule as code/times.py of the thread that runs the experiment.
- [`tools/others.py`](tools/others.py) — Which finished tasks have a step that another model answered? (The program that runs the agents lets another model answer when the model asked for declines.) guard.py sees that only for the work itself. Reads the run's ledgers and prints what it finds; a task whose assignment or grades are another …
- [`tools/redraw.py`](tools/redraw.py) — Map data in one band (heights, temperatures, classes) has no colors of its own, and its picture came out black. This finds tasks with such pictures and draws the files in gray, from the 2nd to the 98th percentile, white where there is no data, and puts the pictures in the place of the black ones in …
- [`tools/guard.py`](tools/guard.py) — After unpacking: leave out attempts in which another model took part, and have a task read again when its assignment or its work has changed since the reading.
- [`tools/opinion.py`](tools/opinion.py) — Take a second opinion that another thread prepares (judges from other companies) into the repository.
- [`tools/analysis.py`](tools/analysis.py) — Take the paper's plan, log, programs and results into the repository's folder analysis/.
- [`tools/twice.py`](tools/twice.py) — The check in which finished work was graded a second time from the start: 150 everyday and 150 demanding assignments (the main run's folders regrade/twice_e and twice_h).
- [`tools/factory.py`](tools/factory.py) — What the team of AI reviewers made of the work: the factory on all tasks (/mnt/shared/factory/<level>/, one folder for each level).
- [`tools/handed.py`](tools/handed.py) — The work the team of AIs handed in at the end, for a sample of tasks, as files a reader can open.
- [`tools/film.py`](tools/film.py) — The film that explains the study: copies it into the repository and writes its page.
- [`tools/programs.py`](tools/programs.py) — Put the programs that ran the study into the repository, with what must not be published taken out.
- [`tools/named.py`](tools/named.py) — The last step for the folders that other threads prepared (analysis, second opinions, the side experiment, the programs): puts the model's name where their texts say that it has none yet, brings a few sentences up to date, and takes out the checksums of files that hold the name that the model had …
- [`tools/upload.py`](tools/upload.py) — Commit and push what is new or changed in the repository, family by family, in pieces that GitHub takes.
- [`tools/flags.py`](tools/flags.py) — Merge what the reading agents found (screen/<level>/<id>.json) into one list, for this repository and for the website.
- [`tools/marks_check.py`](tools/marks_check.py)
- [`tools/notes_check.py`](tools/notes_check.py)
- [`tools/inmap.py`](tools/inmap.py) — Of a list of new archives, only those whose task is in the map's table, so that this repository and the map show the same tasks (the run goes on while a map is made).
- [`tools/render.py`](tools/render.py) — Show a Markdown page roughly as GitHub does, as a picture.
- [`tools/shot.js`](tools/shot.js)
- [`tools/unfinished.py`](tools/unfinished.py) — Assignments that were given to the agents but have no result: what is said about them, and a page for those whose assignment can be shown. Their files are in <working folder>/failed, laid out like the finished ones, and what is said is in no_result.json.
- [`tools/screen.py`](tools/screen.py) — An agent reads every assignment and what was handed in, and reports what should not be public or needs a warning.
