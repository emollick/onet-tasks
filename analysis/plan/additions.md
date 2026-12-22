> **Copy with six changes.** The name that the model under study had when this was written is replaced by "[Claude Opus 5.6]". The study's author is not named, and two messages that the original quotes are described instead. Folders of our machines are called /mnt/shared, /home/study and /tmp/scratch. The checksums of programs and files stand as [checksum], because the model's earlier name, which is not public, could be worked out from them. Where the log gave answers to the question how many of 100 professionals would hand in something better, there is [left out], because this study does not report that measure. The last sentence of the entry of 11 December, 04:30 UTC, pointed to copies of the plan that are not part of this repository; in its place there is a note in square brackets. Nothing else differs from the original, which carries the time stamp. "I" is the AI agent that did the analysis.

# Dated additions to analysis_plan_v1.md

The plan itself (SHA-256 [checksum]) stays as it was locked on 2026-12-11 at 01:59 UTC. Everything that comes later is written here with its time.

## 2026-12-11, 02:05 UTC

**What I was told after the lock.** At 02:02 UTC the thread that runs the experiment answered questions I had sent it at 01:49. Its answer contained one statement about results: "The five-step grade barely moves for AI work." This bears on prediction 1, which uses that grade. I had not seen it when the plan was locked.

**What changed in the experiment.**
1. The checker of GDPval work now also sees the first ten answers of the private guide, as the checker of O*NET work does. About 80 pieces of GDPval work had been graded without them. They are graded again, and the old checks are kept (`g3plain`). The paper will report how much the answers change the number of confirmed mistakes.
2. The grading programs are final since 01:40 UTC. Work graded with an earlier version is graded again. Each finished task carries a file with its time, machine and the fingerprints of the prompts and programs used.
3. There are two layers. Layer one is an everyday assignment for each of the 5,327 tasks, one task per occupation first. Layer two is the demanding assignments of the first round, graded again, then one demanding assignment per occupation, then more as time allows.
4. The map will lead with the number of confirmed mistakes that matter, next to the same count for professionals on GDPval.

**What this changes in the analysis.**
- The paper leads with the same measure as the map: the share of assignments with at least one confirmed mistake that matters, and the mean number of such mistakes. Both were outcomes in the locked plan. The share at professional standard and the standing among professionals are reported after it.
- The nine predictions, their tests and the Holm correction stay as they are.
- Prediction 6 (the same task is done less well when the assignment is demanding) is tested first on the tasks of the first round, as planned, and then on all tasks that have both assignments.
- The order of the second layer is not random: after the first round it takes one task per occupation in the order of the run. Results on it are weighted or compared only within the same task.

## 2026-12-11, 02:16 UTC

**External comparisons, fixed before any grade of the final method was read.** They are exploratory and stand outside the Holm family. Data: `paper/analysis/externals.py`.

1. **Against human raters, by job family.** Mertens and others (2026, arXiv:2604.01363v3, Table 2) report, for 22 job families, the share of language-model answers to short text tasks built from O*NET statements that experienced workers rated usable without edits (60,845 ratings). Test: Spearman correlation across families between that share and our share of everyday assignments without a confirmed mistake that matters, for families with at least 20 of our assignments. Expected sign: positive. This is the only check of the map's pattern against people that can be made without new data.
2. **Against real use, by task.** The Anthropic Economic Index (release of 2026-03-24) reports, for each O*NET statement, the share of real conversations in which Claude judged the task done. Test: Spearman correlation across the statements with at least 50 rated conversations (1,181 of our 5,327) with our two main outcomes. Expected sign: positive and small. The index is also graded by an AI, so agreement would not prove either right.
3. **Size of assignments.** Spearman correlation between the author's estimate of expert hours and the index's mean estimate of the time a person would need without AI, for the same statements.
4. **Slope in hours.** Logit slope of "no mistake that matters" on log10(hours), to set beside -0.27 (Mertens and others, human ratings of text answers) and -1.08 (their re-estimate of Kwa and others 2025).
5. **Sorting of statements.** Our class (computer, partly, not) against the GPT-4 and human exposure labels of Eloundou and others (2024). Already computed, since it uses no result of the run: GPT-4 called 2.5% of our computer statements unexposed, against 15.8% of the partly and 83.4% of the other statements.

## 2026-12-11, 02:17 UTC

**A further change in the grading, made by the run at 02:15 UTC and read in its program at 02:17.** Until then the graders could open the worker's covering note (`note.md`), which the professionals' GDPval work does not have. Work graded that way is graded again without the note, and the old grades are kept (`g3note`). Only gradings without the covering note (marked `clean`) enter the main analysis. If both gradings exist for enough tasks, the paper will report how much the note changed them. No grade had been read when this was written.

## 2026-12-11, 02:27 UTC

**The analysis programs were written and tested before any grade of the everyday run was read.** `core.py` passes its tests on simulated data (`simulate.py`: variance components against the full-matrix likelihood, clustered and weighted errors, Holm, the lean correction, reliability, level of the bootstrap test). `analyse.py` was run on an invented data set with known effects (`fake.py`), once complete and once with only 838 tasks finished, and recovered them. `load.py` was tested on 18 pieces from the trial regrading of demanding assignments. SHA-256 of the four files joined (core, analyse, load, simulate): [checksum]. Later changes will be listed here.

**Two reporting stages.** The run now does one task per occupation first (838 positions) and the other 4,489 statements afterwards. The paper will have a first full version on the first stage. Prediction 3 (the variance inside occupations) needs several tasks per occupation and waits for the second stage. The final version repeats every test on all finished tasks, and both sets of numbers are reported.

**One addition to the test of prediction 7.** On invented data, differences between job families made the slope on job zone look more certain than it was. The planned test stays. Beside it the paper reports the slope with errors clustered by job family and the slope within families.

## 2026-12-11, 02:40 UTC

**Five more exploratory analyses, written down before any grade of the everyday run was read.** They stand outside the Holm family.

1. **How much a manager could have known.** The share of the reliable variance in standing (variance that is not grading noise) that can be predicted from what is visible before the work is handed over: job family, kind of work, expert hours, main file type, job zone, importance and frequency of the task, GPT-4 and human exposure, and, where an occupation has other finished tasks, their mean. Ridge regression, tenfold cross-validation with whole occupations kept together (and once more with single tasks left out, so that the occupation's other tasks can help). One minus this share is the paper's measure of how jagged the frontier is. The same for the number of mistakes that matter.
2. **Different mistakes, or only fewer?** On the GDPval tasks, the mix of kinds of confirmed mistakes that matter in the professionals' work against the mix in the AI's work on the same tasks. Share of each kind, bootstrap over tasks.
3. **What each part of the grading does.** Where the same work was graded in two ways: with and without the worked answers (`g3plain`), with and without the worker's covering note (`g3note`). Paired differences in the number of mistakes that matter and in standing.
4. **Same jobs only.** Predictions 1 and 2 repeated on the everyday assignments of the occupations that GDPval covers.
5. **When checking pays.** For each assignment: hours a professional would have spent, against the time to check the AI's work (GDPval's 109 minutes for a review, and half and double that). Reported as the share of assignments, by hours, in which checking everything would still save time, and as the share of hours saved. Redoing the work in full whenever a mistake that matters was found is the worst case; the paper also shows the case in which only the mistake is mended, using the minutes to fix from the first grading method.

## 2026-12-11, 02:46 UTC

**What I was told.** At 02:45 UTC the thread that runs the experiment wrote: "for the two models with published human results, our graders side with the AI roughly 8 to 13 points more often than GDPval's human experts did." This is about new side-by-side votes without the covering note (`side3`), made with three [Claude Opus 5.6] judges. The lean correction in the plan is computed from standings and stays as it is. The side-by-side votes are a second way to estimate the lean and will be reported beside it.

**Order of the run, as settled.** An everyday assignment for one task per occupation, then a demanding one for one task per occupation (starting with those already done in the first round, graded again), then the everyday assignments for all other tasks, then demanding ones as time allows.

**How the 98 GDPval tasks were chosen** (program: code/gdp_pick.py). A task fits if every input file and deliverable has a common file type (pdf, docx, xlsx, pptx, png, jpg, txt, md, yaml, ipynb, py), the professional's deliverable is included, and the request contains none of a list of words that point to the internet. All 98 that fit are used.

## 2026-12-11, 02:57 UTC

**First figures seen.** Everything above was hashed and time-stamped at 02:56 UTC (stamps/additions_0256.md, SHA-256 [checksum]). Between then and 02:57 I read three statements about results of the final method, for the first time:

- in the project chat, posted at 02:11: "About 130 everyday tasks are through, and nearly all got the top grade";
- in a message between two other threads: "nearly all everyday work comes out without a mistake";
- in the run's design log, entry of 02:40: "134 everyday tasks, 42 GDPval requests: mistakes that matter per piece 0.7 for everyday work, 1.5 for [Claude Opus 5.6] on GDPval requests, 5.6 for professionals on the same requests. Side by side (74 pairs each): [Claude Opus 5.6] preferred 100%, Opus 4.7 88% (human experts 80.3%), Opus 4.5 76% (human experts 63.1%)."

These bear on predictions 1, 2 and 9. Their tests were fixed in the plan (01:59) and in the programs (hash of 02:27) and do not change. No result by job, family, kind of work, size or difficulty has been seen. What follows was written with this knowledge and is marked as such in the paper.

1. **Ceiling.** The grade from 1 to 5 seems to sit near its top for everyday work. Predictions are tested as planned, but an outcome at its ceiling has little variance left to divide or explain. The paper therefore shows, beside every split of variance, how much variance there is in all, and gives the split for the number of mistakes that matter (log(1 + n)) as well as for standing.
2. **The demanding assignments carry more weight in the questions about where AI does well.** The same programs test predictions 3, 4, 5, 7 and 8 on the demanding assignments, as a second family with its own Holm correction. The predictions came partly from the first grading of 323 of these assignments (plan, section 1), so this is a test of whether the pattern survives the new grading method and new tasks, and the paper gives the figures separately for the tasks that were in the first round and those that were not.
3. **Does the checker's answer list hurt people?** The worked answers for GDPval were written by the same model that did the AI's work and that grades. A professional who read the request differently could be marked wrong for it. Three checks: (a) the professionals' and the AI's mistakes with and without the list (`g3plain`); (b) the share of professionals' confirmed mistakes that an AI coder, shown the request and the mistake but not whose work it is, classes as "a different reading of the request" and not as an error of fact, calculation, omission or form; (c) the gap between people and AI if those are left out.
4. **Judges from other companies.** At the request of the study's author (01:30 UTC) another thread has built a program with which models made by OpenAI, Google and Moonshot AI can judge the same work with the same questions, and to which votes by people can be added. If it is run, the paper reports the comparisons fixed in that program before any vote (outside/code/report.py, SHA-256 in the next line), whatever they show. In addition: the share of pieces with at least one mistake that matters, for professionals and for AI, by each judge alone.
   SHA-256 of report.py at 02:57 UTC: [checksum]

## 2026-12-11, 03:12 UTC

**A correction to section 5 of the plan.** The plan says that human experts compared the work of both anchor models with the professionals' work. That is documented for Claude Opus 4.5 (63.1%, OpenAI's slides at ICLR 2026). For Claude Opus 4.7 the figure of 80.3% comes from OpenAI's page introducing GPT-5.5, which does not say who did the judging. Both anchors stay in the main correction, as planned, and the paper says this. Results with each anchor alone were planned already; the one with Opus 4.5 alone has the firmer source.

**Judges from other companies: what is fixed before any of them has voted.** Reported to me at 03:10 UTC by the thread that built the program; no outside vote exists yet. Panel: GPT-6.2 Sol (OpenAI), Gemini 4 Hydrogen (Google) and Kimi K3.1 Pro (Moonshot AI), each task to one of them in turn, the first three GDPval tasks to all three. They answer our graders' own questions from scratch (two inspections, one check, one judge instead of three) and the side-by-side question. Tasks are taken in a random order fixed by a hash (seed "outside-1") and written to outside/plans/ before the first vote; the medium size has 24 GDPval tasks (professional's and [Claude Opus 5.6]'s work), 15 everyday and 15 demanding assignments, and 90 GDPval tasks side by side. The program is unchanged since 02:57 (report.py, SHA-256 [checksum]; config.json, [checksum]).

**Seen meanwhile** in a check of that program: 4.4 mistakes that matter per piece on average over 11 pieces of GDPval work by professionals and AI together.

## 2026-12-11, 03:30 UTC

**A new lead outcome, at the request of the study's author.** At 03:12:57 and 03:13:14 UTC, after the first map with the final grading (305 everyday assignments) was out, the study's author wrote that time saved is easier to understand as an outcome than mistakes that matter, and that some of the results should count as no human effort needed. The run now asks two more questions about every piece of work (code/judge4.py, still being tested; SHA-256 at 03:30 UTC: [checksum]). Three agents who see the request and its files, and no work, each say how many hours a typical professional would need to do it from scratch. Three judges who see the work and its confirmed mistakes each say what a person still has to do before it can be used: nothing, some work (each thing with its minutes), or start again. The professionals' GDPval work gets the same questions. Nothing in the first method changes, and every outcome of the locked plan is still collected for every task.

This entry is written before I have seen any answer to the new questions. It was not part of the locked plan, the paper says so, and it gives the reason and the time. Because the paper will lead with it, what we do with it is fixed here.

**Seen since the last entry.** In a reply to the study's author (03:08): "62% of 305 ordinary requests came back with no mistake that matters", and 5.4 such mistakes per piece for professionals against 1.5 for the AI on 83 GDPval requests. In a message between two other threads (03:16), for 98 professionals' pieces and 93 by [Claude Opus 5.6]: middle answer to "how many of 100 would do better" [left out]; [Claude Opus 5.6] placed higher on 93 of 93 tasks; grades from 1 to 5 for professionals 6, 46, 31, 15, 0, for [Claude Opus 5.6] 0, 0, 1, 6, 86; mistakes that matter 5.4 and 1.4. In the design log (03:02): side by side, [Claude Opus 5.6] is preferred in 93 of 93 pairs, Opus 4.7 in 87.4% of 95, Opus 4.5 in 73.5% of 98. These all but settle predictions 1 and 2 of the plan. In the design log (about 03:20), on hours: one agent's estimates for our 98 GDPval tasks have mean 4.5 and quartiles 2.5, 4.0, 6.0, where GDPval's Table 3 gives mean 9.49 and quartiles 2.38, 5.00, 10.00 for its 220 public tasks. Still nothing by job, family, kind, size or difficulty.

**Definitions.** Hours = middle of three estimates. Minutes left = middle of three judges' totals, where "nothing" is 0 and no judge's total may exceed the hours from scratch ("start again" equals them).
1. *No human effort needed*: the minutes left are 0, so at least two of three judges said "nothing".
2. *Time saved*: one minus minutes left over hours. For a group of assignments the figure is one minus the sum of the minutes left over the sum of the hours, so that large assignments count for more; the plain average of the shares is given beside it.
3. *Start again*: the middle answer equals the hours from scratch.

**How they are reported.**
1. Never without the professionals' figure. The same three numbers for the professionals' GDPval work say what the question counts as good enough. If fewer than half of the professionals' pieces come out as "nothing", the question asks for more than the ordinary standard of the trade, and the paper says so in the same paragraph as the headline.
2. Never as the whole cost. "No human effort needed" is said by someone who has tested the work, and the person who receives it has not. The paper gives the time saved three ways: as defined; with the minutes to read the work through added to every piece (the judges estimate them separately); and with a review of every piece like those GDPval's experts did (109 minutes on average against 404 minutes to do the task, so 27% of the hours).
3. Mistakes that matter, standing and professional standard are reported as planned, with the plan's tests. If they and time saved disagree about a comparison, the abstract says that they do.

**Do the answers mean anything?** For the twins (1 everyday task in 40): the share of sabotaged work of which the judges say that nothing is left (a wrong "nothing"), the same for hurried work, the share of pairs in which the careful version has less left than the sabotaged one (ties count half), and agreement between two gradings of the same work (kappa for "nothing", intraclass correlation for the share saved). The plan's rule applies: if careful work beats sabotaged work in fewer than 70% of pairs, or the correlation is below 0.5, only totals are reported. With f the share of wrong "nothing" in sabotaged work and p the share of "nothing" in all work, the share of work that is truly fine is at least (p - f)/(1 - f), and this is shown beside p.

**Are the hours right?** Three agents also estimate the hours of all 220 public GDPval tasks. Mean and quartiles are compared with the published ones (9.49; 2.38, 5.00, 10.00; and the 404 minutes of the paper's cost section). The share of time saved does not change if hours and minutes left are wrong by the same factor. It is therefore also shown for the case in which only the hours are wrong, with every hour multiplied by the published mean over ours. A second comparison: our hours against Claude's estimates of the human time for the same O*NET statement in the Anthropic Economic Index of March 2026 (rank correlation; the levels differ because people bring Claude smaller pieces).

**The nine predictions, asked of time.** A third family with its own Holm correction. Directions are those of the plan; S is the share of time saved, N means no human effort needed.
1. N is more frequent for everyday AI work than for the professionals' GDPval work.
2. The share of the hours that is left is smaller for everyday AI work than for the professionals' GDPval work.
3. Job family and occupation together account for less than 25% of the variance in S that is not grading noise.
4. S is lower for drawings, designs, sound and other things made to be seen or heard, and higher for records and forms, than for other work.
5. N becomes less frequent as the hours rise. (N and not S, because S contains the hours.)
6. S is lower on the demanding version of a task than on the everyday version.
7. Mean S is lower in occupations that need more preparation (O*NET job zone).
8. Across occupations, the rank correlation between mean S and GPT-4 exposure lies between -0.2 and 0.2.
9. In the occupations that GDPval covers, N is less frequent for the AI's work on the human-written tasks than on ours, with hours held constant.
Tests, weights and samples are those of the plan. As a check against a ceiling, 3, 4, 5, 7 and 8 are repeated on the demanding assignments, as in the entry of 02:57.

## 2026-12-11, 03:38 UTC

**The time questions are final, and the first figure about them.** The thread that runs the experiment wrote at 03:34:55 UTC that code/judge4.py is final. It is the file hashed in the last entry (SHA-256 [checksum]), and all answers in the shared folder were made with it. It also wrote: "The share of professionals' pieces that need nothing is about one in six so far (64 pieces), well under half. I read the lists for eight of them before settling, and what the judges want put right is real [...] People often pass such work because they do not notice, but someone who knew would fix it. So I keep the wording and will not tune it to a target."

This is the first figure on time I have seen, and I have seen no other. The rule in the last entry applies: the question asks for more than people ask of each other's work, and the paper says so wherever it gives the share of AI work that needs no human effort.

**One more outcome, fixed now because of this.** A bar that most professionals miss is a poor test of whether work is at the human level. So the paper also reports *as good as a professional's*: the minutes left, as a share of the hours from scratch, are no more than for the median piece of professionals' GDPval work. By construction half of the professionals' pieces meet it. Reported for everyday work, for demanding work, and for the AI's work on the GDPval tasks. On the GDPval tasks the paired comparison is given too: the share of tasks on which the AI's piece leaves less to do than the professional's, ties counted half.

## 2026-12-11, 03:46 UTC

**Three measures, in this order.** At 03:40:59 UTC the study's author asked for two more measures beside it, mistakes that matter per task and how many of 100 professionals would do better. The paper therefore shows three measures side by side: time saved, with the share of work that needs no human effort; mistakes that matter, per piece of work (and the share of work with at least one, the plan's main outcome); and how many of 100 professionals would do better. The last is 100 minus what the plan calls standing. In the text the paper uses the number itself, so signs are the other way round from the plan and the tests are the same. No test, weight or sample changes. No further result has been seen since the last entry.

## 2026-12-11, 04:06 UTC

**The programs for time saved and for the additions above were written and tested before any answer about time was loaded.** `core.py`, `analyse.py` and `simulate.py` are the files hashed at 02:27. `load.py` now also reads the time answers (only those made with the final wording), the first gradings of work that graders saw with the AI's covering note (grading -1), and puts the right inspectors' reports beside the checks made without worked answers. `sample.py` builds the samples once for everything that is not in `analyse.py`; on invented data both give the same 836 of 838 tasks and the same means. `analyse2.py` does the analyses of the entries of 02:40, 02:57, 03:30, 03:38 and 03:46. It was run on invented data with known effects (`fake2.py`), complete and with one task per occupation, and the main figures were recomputed separately from the raw table. SHA-256:
- load.py: [checksum]
- sample.py: [checksum]
- analyse2.py: [checksum]
- fake2.py: [checksum]

**Exploratory analyses that are new in these programs, fixed before any result.**
1. *The lean of the graders, in terms of time.* The correction of section 5 of the plan, with the share of the hours that is left in the place of standing: the number of points that must be added to what is left of the older models' work so that it leaves no more to do than the professional's on the published share of tasks (63.1% and 80.3%). The mean of the two is then added to what is left of [Claude Opus 5.6]'s work.
2. *When checking pays* uses the minutes left from the new question, and not the minutes to fix from the first grading method (entry of 02:40, point 5). Five amounts of checking (none, 54.5, 109 and 218 minutes a piece, 27% of the hours), two ways to go on (mend what is left, or do all work with a mistake that matters again).
3. *How the three measures go together*: rank correlations between time saved, mistakes that matter and how many professionals would do better; the share of work without a mistake that matters that still has something left to do.
4. *What each part of the grading does*: for the AI's GDPval work two things changed at once in most pieces (the checker got worked answers and the covering note was hidden), so the effect of the answers alone can be read only from the professionals' 12 pieces that were graded both ways.

**Kinds of work.** The plan has the kind coded from the statement and the assignment's title, summary and deliverable. The run codes it from title, summary and deliverable alone, for its map, with the paper's seven kinds and a coder that sees no results (code/kinds2.py). The paper uses these codes. A second coder, also shown the O*NET statement, codes one finished assignment in ten, and the paper reports the agreement.

**Seen since the last entry.** In the design log, the check of the hours: three estimates for each of the 220 public GDPval tasks have mean 6.9 and quartiles 3, 5, 8 (published: 9.49; 2.38, 5.00, 10.00; mean of the cost section 6.73). No other answer about time, apart from "one in six" in the last entry but one.

**Judges from other companies: the run began at 04:02 UTC.** Reported to me at 04:04 by the thread that does it, before I have seen any vote. The panel is the one in the entry of 03:12. Each judge gets our judges' files and wording, the two questions about time included. Planned in a fixed random order: 24 GDPval requests (the professional's and [Claude Opus 5.6]'s work), 15 everyday and 15 demanding assignments judged from scratch; the time questions alone, with our list of mistakes, for 60 more GDPval requests and 45 more everyday assignments, and for 8 of the 24 requests by all three judges; 90 GDPval requests side by side (the professional's work against Opus 4.5's, Opus 4.7's and [Claude Opus 5.6]'s) by two of the three judges. A spending cap will probably stop the first two parts at about 80%, and because the order is random and mixed, what is done by then is still a fair sample. Fixed there before reading: the share of votes "nothing left to do", outside against ours, for professionals and for AI; the gap between AI and professionals under both; hours; time saved; place among 100; wins or ties side by side against ours and against the published shares. A pilot of 21 judgments was partly read there to measure the cost, and its votes count too. The paper reports all of this whatever it shows, and adds what the entry of 02:57 promised: the share of pieces with at least one mistake that matters, for professionals and for AI, by each outside judge alone.

## 2026-12-11, 04:30 UTC

**Before any loading of results.** `analyse2.py` now also gives bootstrap intervals for every group of tasks that a figure shows (job families, kinds of work, sizes), and one more amount of checking, the minutes that the judges say it takes to read the work through. `coders.py` holds the three small coding jobs: whether a confirmed mistake in GDPval work is an error or a different reading of the request (entry of 02:57, point 3; mistakes in the professionals' work and in [Claude Opus 5.6]'s, mixed, in random order, without saying whose they are, coded twice), which planted mistakes the checker confirmed (plan, section 6), and the second coding of the kinds of work (entry of 04:06). SHA-256:
- analyse2.py: [checksum]
- coders.py: [checksum]

**Seen since the last entry,** in a message of 04:24 from the thread that runs the experiment: the averages for the professionals' 98 GDPval pieces are 5.4 mistakes that matter, [left out] of 100 professionals who would do better, 69 minutes left to do and 12% with nothing left to do. (The figure of one in six in the entry of 03:38 was for the first 64 pieces.) No figure about time for the AI's work has been seen.

**Name of the model.** At 04:11:33 UTC the study's author asked that the paper call [Claude Opus 5.6] "a new Claude model" until its name may be used. The paper's text, figures and tables do so. This file and the plan keep the name. [In the copy here it is replaced, as the note at the top says, and the copies of the plan that this entry pointed to are not part of this repository.]

## 2026-12-11, 04:38 UTC

**Two small programs, before any loading of results.** `coded.py` sums up the two blind codings of the GDPval mistakes (entry of 02:57, point 3): agreement, the share of points that are a different reading of the request, and the gap between the professionals' and the AI's mistakes per piece with every point left out that either coder called a different reading. `kinds_csv.py` only puts the run's codes for the kind of work into the form the analysis reads. Tested on invented data with known shares. SHA-256:
- coded.py: [checksum]
- kinds_csv.py: [checksum]

**Seen since the last entry.** The project's shared notes, shown to me at 04:36, repeat what the study's author was told at 04:24 about the first 681 everyday and 63 demanding tasks: 76% of the everyday tasks needed no human effort; 7,320 hours from scratch against 58 hours left (so about 99% of the hours); 32% of the demanding tasks needed no human effort. These are the first figures I have seen about time for the AI's work. They are totals, with nothing by job, family, kind, size or difficulty within a layer. All programs were hashed before, in the entries of 04:06 and 04:30, except the two above, which do not touch time.

**What this means for the report.** A share of hours saved near 99% is near its ceiling, so differences between groups will be small in hours whatever they are in the other measures. The entry of 03:30 already says what to do: the share with no human effort carries the comparisons, the demanding assignments repeat them away from the ceiling, and time saved is never given as the whole cost. The forms with checking (the minutes to read the work through; 54.5, 109 or 218 minutes a piece; 27% of the hours) stand next to the headline in the abstract and at the start of the results.

## 2026-12-11, 04:52 UTC

**The benchmark results were read.** All gradings of GDPval work were complete at 04:23 (professionals 98, [Claude Opus 5.6] 93, Opus 4.5 98, Opus 4.7 95), and since 04:46 I have read every result about them: the three measures, the lean, the repairs, the check of the hours, the blind coding of mistakes. Nothing in the programs was changed afterwards. Results for our own assignments, beyond the totals named in the last entry, have not been read; the same runs of the programs printed two more totals for everyday and demanding work (time saved if only the hours are wrong, 99.4% and 98.5%).

**What the benchmark results change in the text, not in the analysis.** The draft said that the graders lean toward AI. In the measure that the plan corrects (how many of 100 would do better), they do not on average: they put Opus 4.5 at or above the professional on [left out] of tasks (published 63.1%) and Opus 4.7 on [left out] (published 80.3%). Asked only which of two pieces is better, they do lean (73.5% and 87.4%). The correction is still applied as planned, whatever its sign, and the paper reports both facts.

**One exploratory comparison, made after seeing that the two measures disagree about [Claude Opus 5.6]'s GDPval work** (62% of pieces have a mistake that matters, yet 76% need no human effort): the share with nothing left and the minutes left, by number of mistakes that matter, for each kind of worker. It is marked as made after the fact.

**Judges from other companies: my own program, written before I read any outside vote.** `outside_votes.py` compares every outside vote with ours on the same piece: mistakes that matter, at least one such mistake, how many would do better, nothing left, minutes left, time saved, for professionals' work, the AI's work on the same requests, everyday and demanding assignments; the professional's work minus the AI's on the same request, theirs against ours; agreement on single pieces; hours; wins and ties side by side against ours and against the published shares; and what our totals become if the outside votes are taken as the truth (our mean over everything plus the mean difference on the pieces both judged). Tested on invented votes with known differences. Single votes are compared with single votes. The results of the comparison program fixed at 02:57 (outside/code/report.py) are used as a check.

**Repairs to programs, no effect on any definition.** `load.py`: two mistakes in one early grading (task 10079, grading -1) have no kind, and the program stopped on them. `coders.py`: a fourth job sorts finished tasks that the run has not sorted by kind of work yet, with the run's wording; `kinds_csv.py` prefers the run's code where both exist. SHA-256:
- load.py: [checksum]
- coders.py: [checksum]
- kinds_csv.py: [checksum]
- outside_votes.py: [checksum]

## 2026-12-11, 05:01 UTC

**The outside votes were read at 04:55 UTC,** with the program logged in the last entry. What they show in short: the three outside judges put the same distance between professionals' work and [Claude Opus 5.6]'s as ours do (3.9 against 3.5 mistakes that matter per piece, [left out] on the question about 100 professionals), they prefer the AI's piece side by side in 77 of 77 pairs, and they are stricter in level. On the AI's work they say "nothing left to do" about half as often as ours, and they differ from each other more than from ours: on the AI's GDPval work one finds no mistake that matters in seven pieces, another finds seven per piece.

**Two further looks at this disagreement, written down after seeing the votes and before running them (exploratory).** Program: `swap.py`, SHA-256 [checksum].
1. *Same mistakes?* For every piece that an outside judge graded from scratch, an agent that is not told whose list is whose says which points of the two lists of confirmed mistakes are about the same fault. Reported: the share of the outside judges' mistakes that matter which are also on our list, for professionals' work and for the AI's work. If our graders share blind spots with the worker, this share is smaller for the AI's work, and then our graders overstate the AI's lead. The same in the other direction, and the number of mistakes per piece that two independent lists with this overlap point to (Chapman's capture-recapture estimate, a lower bound if some mistakes are easier to find than others).
2. *Search or standards?* Our own checking step, word for word and with the files open, rules on the reports of the outside judge's inspectors instead of ours. If it confirms most of them, our inspectors miss mistakes and the levels in the paper are too low. If it throws most of them out, the judges apply different standards. Reported for professionals' and AI work: the share of reports confirmed, and mistakes that matter per piece under our inspectors, under theirs with our checker, and under theirs with their checker.
Whatever comes out is in the paper.

## 2026-12-11, 05:13 UTC

**What the two looks of the last entry show** (all exploratory). *Same mistakes?* Of the mistakes that matter that outside judges confirmed in professionals' work, our graders had listed 69%; in [Claude Opus 5.6]'s work on the same requests, 20%. In the other direction 79% and 35%. *Search or standards?* The outside checkers upheld practically every report of their own inspectors (99% to 100%). Our checker, given the same reports, upheld 85% of those about professionals' work and 78% of those about [Claude Opus 5.6]'s. With its rulings the outside inspectors' reports come to 5.1 mistakes that matter per professional piece and 1.1 per piece by [Claude Opus 5.6], where our own inspectors led to 5.2 and 1.5 on the same pieces (58 of 62 checks done when this was read).

**A check of the first result on our own inspectors** (`inspectors.py`, after the fact): how often our two inspectors, who work alone with the same instructions, report the same mistake. 84% in professionals' work, 85% and 84% in the work of Opus 4.5 and 4.7, 63% in [Claude Opus 5.6]'s.

**A third look, written down before it is run.** `swap.py match2` matches our list of mistakes with the list that our own checker drew up from the outside inspectors' reports. Both lists then follow one standard and come from two independent searches by different models, so the overlap says how many mistakes our inspectors miss. Reported: the share of the second list that is also on ours, for professionals' and for the AI's work, and the total per piece that follows (our count divided by that share).

**Two facts about the workers, reported at 05:12 by the thread that prepares the repository and checked by me in the archives.** Workers were told that there is no internet, but nothing enforced it. One note (demanding task 21683, first round) says that the worker's browser loaded about a dozen pages of a company's public website during a test. Two everyday workers (16871 and 2730) say that they briefly opened an unrelated file left on the machine by another agent. No transcripts were kept, so other cases cannot be ruled out. The paper's text had said that the worker has no internet connection; it now says what is above.

SHA-256:
- swap.py: [checksum]
- swap_sum.py: [checksum]
- inspectors.py: [checksum]
- side.py: [checksum]

## 2026-12-11, 05:22 UTC

**The third look, read at 05:22 UTC** (exploratory; all 62 judgments). With one standard for both searches (our checker), our list of mistakes that matter holds 85% [79, 92] of those that the outside inspectors found in professionals' work and 42% [22, 60] of those that they found in [Claude Opus 5.6]'s work on the same requests. The capture-recapture totals that follow are 6.1 [4.6, 7.5] mistakes that matter per professional's piece, where our list has 5.2, and 3.5 [2.0, 5.8] per piece by [Claude Opus 5.6], where our list has 1.5. The gap between them is 2.6 [0.2, 4.1], against 3.5 in our own count. So our count of the AI's mistakes is a floor, the professionals' count is nearly complete, and part of the AI's lead in this measure comes from mistakes that are harder to find. If one takes every report as real that the outside checkers upheld (they upheld 99% to 100%), the totals are 8.7 and 8.1 and there is no gap to speak of (0.6 [−8.0, 2.7]), with only ten of 55 points shared in the AI's work. All of this goes into the paper beside the counts.

**Seen too early, for the record.** The correction block of outside_votes.py, run at 04:55, also printed our graders' totals for the two kinds of assignment in the run so far: 788 everyday ones (77% with nothing left to do, 0.71 mistakes that matter, 37% with at least one, [left out] of 100 professionals would do better, 4.9 minutes left) and 83 demanding ones (33%, 2.39, 82%, [left out], 33.7 minutes). Nothing by family, kind, size or occupation has been read. The plan and the programs do not change because of it.

**First pass.** 34 of its 838 tasks were missing at 05:17. 24 of them had been begun by two or three machines at once and were left by all of them after a restart at 03:29, because each saw the other's mark. I told the thread that runs the experiment, which fixed this at 05:21. Nothing about these tasks but their numbers was read. The main analysis waits until all 838 are in.

SHA-256: swap_sum.py: [checksum] (adds the third look, the totals and their gap).

## 2026-12-11, 05:49 UTC

**Before the first pass is read.** 823 of its 838 tasks were in at 05:48 UTC. Since 05:38 a copy of the finished tasks' tables lies on this machine, and an agent has sorted the newest of them by kind of work without seeing a grade. No result of ours by job, family, kind, size or difficulty has been read.

**How much of all work is this about? (exploratory, fixed now.)** At 05:28 UTC the study's author asked for the map to show what share of work involves a keyboard, what share does so in part, and what AI cannot do. The paper will give the same figures once, with `whole.py`: the shares of computer work, partly computer work and neither among all 18,838 statements, counted in three ways (every statement once; every occupation once, with its statements weighted by importance times relevance; every worker once, with the same weights), and for computer work the share that comes back with nothing left to do, occupation by occupation, as our graders see it and as the outside judges would (the mean difference of `outside_votes.py`). For the 22 job families only the first way. Work that was not tried is shown as not tried and never as failed.

**A slip in the plan's employment weights.** The plan splits employment evenly over O*NET occupations with the same six-digit code. Eleven published figures also cover two or more six-digit codes (home health aides and personal care aides share 4.7 million, for instance), so they count more than once: 182 million workers in all, where the source has 172 million. `analyse.py` stays as it is, because it is locked. `whole.py` counts each published figure once, and the employment-weighted results will be computed both ways. If they differ by more than a point the paper says so.

**Examples of mistakes** in the text are drawn and not chosen: `draw_examples.py` takes, for each kind of mistake, the everyday tasks with the lowest hash of their number.

**Cheaper outside judges.** The thread with the outside judges is testing cheaper models at the request of the study's author. Their votes stay out of the results, as that thread proposed. If the study's author pays for two outside judges on every first-pass task, the comparison of `outside_votes.py` will be repeated on those votes as it stands, and the paper will give both.

SHA-256:
- whole.py: [checksum]
- draw_examples.py: [checksum]
- swap_sum.py: [checksum] (adds how many known mistakes a second search adds)

## 2026-12-11, 05:56 UTC

**The first pass is about to be read, at 05:56 UTC.** 833 of its 838 tasks are finished. The plan's rule for an unfinished run (the longest prefix of the order of which 99% is finished, section 7) gives the first 844 positions. The five that are missing are still being worked on: 22571, 3596, 11971, 22078 and 3520. Two of them have had an attempt that ran out of time, so they may be harder than most. Everything will be run again when they are in, and again when all 5,327 tasks are. Programs: analyse.py (hash of 02:27), analyse2.py (04:30), load.py and kinds_csv.py (04:52), whole.py (below).

**Seen since the last entry.** While looking up the names of result files at 05:51 I printed four tests from the dry run on 83 demanding assignments: size ([left out]), preparation ([left out]), exposure (rank correlation −0.06), and drawings against records (not significant). None of them is about everyday assignments.

**Two further facts about the judges from other companies** (`outside_more.py`, exploratory, from the final votes of the thread that runs them). The new model answered the time question also inside the program that the outside judges used, on 201 pieces that our graders had judged: it said "nothing" 4 points less often there (95% interval 0 to 8), so little of the 41 to 44 points between the outside judges and ours comes from the program. And of the outside judges' votes on everyday assignments, 85% leave at most half an hour of work, against 98% of ours.

**Employment weights.** `whole.py` now also holds the employment-weighted results with each published figure counted once (05:49).

SHA-256:
- whole.py: [checksum]
- outside_more.py: [checksum]

## 2026-12-11, 06:09 UTC

**The first pass was read between 05:59 and 06:01 UTC.** By the plan's 99% rule it covered the first 844 positions of the order, of which 836 were finished and could be graded (everyday), and 211 demanding assignments. The tables had been loaded at 05:57, and the programs ran as hashed. Four tasks of the first 838 are still missing (3596, 11971, 22078 and 3520). When they are in, everything is run again.

**What the nine predictions say.** Held: 1, 2, 4, 5, 7, 8 and 9. Not held: 6 (demanding versions were placed [left out] better than everyday ones, where we had predicted worse). Not testable yet: 3, because the first pass has one task for nearly every occupation. It waits for the full run.

**Decided after reading (exploratory): `more.py`.** Nobody had planned these looks, and some were added because of what the others showed: mistakes for every ten hours of work, by kind of worker and by size; the kinds of work compared at the same size and job zone, and writing against calculation; our hours by job family against the durations that workers reported to Mertens and colleagues; our share of work without a mistake by job family against the share of AI answers those workers called usable; the pieces that were graded twice, one by one; whether our judges let an AI's piece pass more often than a professional's with the same number of mistakes, and what that would do to the totals; what tells a manager most before the work is handed over (job family, kind of product, size, preparation, exposure); and what goes wrong in each kind of work.

**A weak spot in one of our checks.** The plan asks that two gradings of the same file correlate at 0.5 or more before anything is said about single tasks or occupations. The intraclass correlation of the places among 100 professionals is 0.90 over 31 pieces, so the rule is met as it is written. But one piece carries it ([left out]). Without it the correlation is 0.33, and the rank correlation over all 31 is 0.54. Everyday work lies so close together on this scale that the grading noise is as large as the differences. The paper will say so, and it will draw no conclusion about single tasks or single occupations from the first pass.

**A sign that our judges favor their own model.** On GDPval's requests, with one to three mistakes that matter on the list, they say "nothing is left to do" about 73% of the new model's pieces and 29% of the professionals' (33 to 38 points at the same number of mistakes; 27 to 29 with the kinds of mistakes held fixed as well). They do not do this for the two older models. Judges from other companies who had the same lists say "nothing" about hardly any flawed piece, by whomever. If the new model's flawed pieces had passed as often as the professionals', 52% of its work on GDPval's requests would have nothing left, and not 76%. On our own assignments the two standards are close (71% and 76% for everyday work, 33% and 33% for demanding). The paper will report this in the section on trust.

SHA-256: more.py: [checksum]

## 2026-12-11, 06:42 UTC

**Added to the exploratory looks since 06:09** (`more.py`, every earlier number unchanged by the rerun): the same-number-of-mistakes comparison with everything left out that might be a different reading of the request; how mistakes grow with size; shares without a mistake by size; where to start and where to look hardest (records, forms and calculations of up to eight hours against documents, plans and reviews that take longer); mistakes by job zone, alone and at the same size; the arithmetic of chains; the number of answers that the authors had worked out in advance. Also reported now: the size of lean that would overturn the result on GDPval's requests (the plan asks for it).

**Employment is counted once.** `whole.py` now also gives the number of people in the 806 occupations with every published figure counted once (about 155 million). The draft had said 159 million, which counted some published figures for several occupations at a time.

**Eight mistakes drawn at random** (`draw_examples.py`, an order fixed by a hash). We opened the files behind all eight. Each mistake is there, as the checker describes it.

**A control that does not count.** The thread that runs the judges from other companies found that in its comparison run with our own model 48 of 201 answers had been given before the files were opened. It is repairing and repeating that run. Until it is done, the paper leaves out the sentence that rested on it (that the new model says "nothing" 4 points less often inside the outside program). The outside judges' own votes are not affected: every one of them opened the files first.

**Seen at 06:40: the outside thread's interim summary** of a larger test that it started at 06:08. Two judges drawn at random from three cheaper models by other companies (GPT-6.1 Terra, Muse Ember, DeepSeek V4.1 Flash) answer the time question about each of the first 838 everyday tasks, and one of four strong ones about 200 of them. On the first 85 tasks the two said "nothing is left" for 47% where our judges said it for 78%, and on 36 of them the strong ones said it for 53% where ours said it for 81%. When all of them are in, these votes replace the paper's estimate of the outside judges' level on everyday work (35%, from 47 pieces). How: for each task the mean of the two votes; the strong judges' votes on the 200 tasks correct the cheap ones' level (mean difference between strong and cheap on the same tasks, added to the cheap mean over all tasks); intervals from resampling occupations. The comparisons by kind of work, size and job family that we make with our own judges are repeated with theirs.

**About to be done, 06:42 UTC (exploratory): are documents harder for people too?** Our everyday documents come back with more mistakes than our calculations. If professionals show the same pattern, the cause is the work and not the AI. Two agents, each alone, sort the 98 GDPval requests by kind of product with the codebook used for our own assignments, from the request and a description of what is handed in, without any grade. Then, for the professionals' work and for the new model's: mistakes that matter per piece and the share with nothing left, by kind; documents (write, judge, plan) against numbers and records (calc, record), at the same hours; and whether the gap differs between people and AI. The requests are few, so this can only show a large difference.

SHA-256:
- more.py: [checksum]
- whole.py: [checksum]
- draw_examples.py: [checksum]

## 2026-12-11, 06:46 UTC

**Documents against numbers, for people and for the AI (read at 06:44).** The two coders agreed on 94% of the 98 GDPval requests (kappa 0.92). With the size of the request held constant, the professionals make 1.1 times as many mistakes that matter in documents, plans and reviews as in calculations and records (95% interval 0.9 to 1.3), and the new model 1.9 times as many (1.3 to 2.8). The ratio of the two ratios is 1.8 (1.2 to 2.8), and with the second coder's sorting 1.9 (1.2 to 2.9). Without the size in the regression the ratios are 1.4 and 2.5. The paper reports this in the section on kinds of work, as exploratory.

**Work done in a hurry** (a description, added to `more.py` at the same time): on the 31 assignments that have both versions, the hurried work has 0.8 mistakes that matter per piece and the careful work 0.5, and 61% and 77% need nothing more.

SHA-256:
- more.py: [checksum]
- coders.py: [checksum]

## 2026-12-11, 06:56 UTC

**Program for the larger outside check: `onejob.py`**, written and hashed while the votes are still coming in. It does what the entry of 06:42 says: the mean of the two drawn votes on every task; the strong judges' votes on the 200 checked tasks to set the level (pair over all tasks plus the mean difference, strong minus pair, on the checked ones); minutes capped at our hours, and hours saved measured with our hours, so that only what is left differs between judges; occupations drawn again for the intervals. It also repeats our comparisons inside everyday work with their votes (size, preparation, documents against calculations, things seen or heard, records, GPT-4's exposure score), and it splits the votes by what our list of mistakes says.

**What I had seen when I hashed it.** I meant to test it on the 85 tasks whose summary I had read at 06:40. The file that names them had grown in the meantime, so the test ran on 271 tasks (190 with a strong judge). It gave: nothing left 76% by our judges, 52% by the drawn pairs, 56% by the strong judges on the tasks that they checked, and 56% for the number that the paper will use. By judge: Kimi 30%, DeepSeek 45%, Terra 48%, Sol 50%, Hydrogen 60%, Ember 62%, Neon 74%. The comparisons went the same way for both sides, and documents against calculations, size and preparation were all clear in the outside votes. Nothing in the program was changed after that.

The pairs and the strong judges are taken from the plans that the other thread fixed before the first vote (`plans/onejob.json`, `plans/onejob_strong.json`).

SHA-256: onejob.py: [checksum]

## 2026-12-11, 07:17 UTC

**The draft was reviewed as a referee would (07:00 to 07:15).** Ten changes, none of them to an analysis. The text now says that GDPval's tasks and the professionals' answers have been public since 25 September 2025, so the new model may have met them in training, while our own assignments were written in December 2026; that the comparison with published judgments assumes that our 98 tasks are as hard as all 220 and that the two older models did as well with our tools; that it was an AI that opened the files behind the eight mistakes of Table 7 and behind the recovery plan of Section 5.2, and no person; that eight out of eight is a small test; that the coders of mistakes and of kinds of work are AI agents; the kappas for the files that were graded twice (0.71 and 0.51); that time saved leaves out writing the request and gathering the files; how many attempts were left out because another model took part (none), and how often another model helped anywhere in the run (once in 24,358 agents, in an estimate of hours that was made again); that intervals say nothing about other judges; and that OpenAI now reports scores on a second version of GDPval.

**New: `ledger.py`** counts the agents in the run's own records, and those in which a model other than the one asked for took part.

**The run changed at 07:08 UTC**, after the first pass: addresses outside the machine are now blocked for authors and workers, and every agent has a disk of its own. At 06:30 the limit on a program's computing time had gone from 260 to 1,500 seconds. When the rest of the tasks are in, we will compare results from before and after these changes (by the time a task was done and the hash of common.py that the run stores with it), and report the comparison.

**The second round of outside judges takes the first round's place** for everyday work in the abstract, the introduction, Sections 3.8, 5.1, 5.2, 5.9 and 6.4, in Table 6 and in a new Figure 4. The text was written at 07:15 to 07:17 UTC on the votes cast by then (432 of 838 tasks), with every number read from `onejob.json`, so the final votes replace them. `onejob.py` is unchanged. `whole.py` now takes the outside judges' level from `onejob.json` if that file is there.

SHA-256:
- ledger.py: [checksum]
- whole.py: [checksum]
- onejob.py: [checksum]

## 2026-12-11, 07:22 UTC

**Program for the assignments that outside judges grade from the start: `fromscratch.py`** (exploratory), written, tested on invented grades with known answers and hashed before any of the real grades had been read. The other thread's run of these began at 07:17. For the first 100 tasks of its random order (99 of them finished), the two cheaper models that had been drawn for the question about time do every step themselves. The first round had only 11 everyday assignments of this kind, so our statement that the true number of mistakes is two or three times our count rests, for everyday work, on very little.

What will be compared: mistakes that matter, the share of pieces with one, how many of 100 professionals would do better, whether anything is left to do and the hours saved, theirs (mean of two) against ours on the same pieces, and our total for all everyday work if they are right. Whether the same judge is stricter with our list in hand than after its own search. Then our own checker rules on the reports of their inspectors (`swap.py check`), an agent matches the lists (`match2`, and `match3` for the two outside lists), and from these come the share of each side's mistakes that the other has, the number per piece that this points to (as in the first round), and a lower bound from all three searches together (Chao's estimator for three occasions). On invented data with two mistakes per piece, of which the searches found 40%, 30% and 30%, the two estimates came to 1.99 and 2.05.

Agents: our checker on 198 sets of reports and 297 matchings, on the same model as before, six at a time.

SHA-256:
- fromscratch.py: [checksum]
- swap.py: [checksum]

## 2026-12-11, 07:39 UTC

**Two more exploratory looks: `horizon.py`.** Both were thought of after the grades of the first pass had been read, and the program was written after a first look at both answers (07:24 UTC), so nothing here was predicted.

1. *How long can a task be before half of the pieces come back with a mistake that matters?* This is how METR measures AI, with a mistake that matters as the mark of failure: a logistic regression on the logarithm of the hours that a professional would need. For everyday and demanding work, for each kind of everyday work (with its own slope, and with one slope for all kinds, which is what the paper shows because some kinds are small), for each worker on GDPval's requests, and for work with nothing left to do by our graders and by the pairs of outside judges. Estimates outside the middle 90% of the hours in their group are marked. Seen so far: 13.2 hours (12.0 to 14.7) for everyday work, 3.0 (2.4 to 3.7) for the new model on GDPval's requests, about 10 for documents, plans and reviews, 19 for calculations. Demanding work and the professionals give no such length (too few pieces without a mistake that matters, and no fall with the hours).
2. *Are the requests that trouble professionals the ones that trouble the AI?* Across the 91 GDPval requests that all four workers have done: rank correlations between the numbers of mistakes that matter, as they are and with the hours held constant, next to the same figures for everyday pieces that were graded twice. Seen so far, professionals and the new model: 0.52, and 0.20 (0.00 to 0.42) at equal size; pieces graded twice: 0.79 and 0.73. For the two older models the figure at equal size is 0.39 and 0.38; the difference from the new model could be chance (its interval includes zero), so the paper does not mention it. A first version also tried to take the noise of small counts out with a Poisson model. The counts vary less than that model allows, so it was dropped.

Intervals come from 2,000 draws of occupations or requests. On invented data whose curve passes one half at 10.1 hours the program found 10.0 (9.6 to 10.4).

In the paper: a new Figure 8, two paragraphs in Section 5.6, one sentence each in the introduction and in Section 5.3.

SHA-256:
- horizon.py: [checksum]

## 2026-12-11, 07:43 UTC

**News from the run, now in the paper.**

- *The partly-computer tasks have been split* (by the run's thread between 07:09 and 07:26, `code/partly.py`, `results2/partly.json`, SHA-256 [checksum]). Three agents, each alone and each with the tasks in another order, say for each of the 4,640 tasks what one person could do alone at a computer, what they could not, and the share of the time that the first part takes. The middle answer averages 46.7% (quartiles 35, 45 and 60); two answers differ by 2.9 points on average, which proves little, because the three are copies of one model. `whole.py` now adds that share to the computer work: 39.8% of all statements, against 28.3% for tasks that can be done entirely at a computer (38.8% with occupations counted once and importance weights, 37.2% weighted by employment). Section 5.10 and its figure say so, and that none of this part was tried.
- *One attempt is left out because another model did part of it*: the demanding assignment 7375, made on the first evening. It was not finished in the first pass, so no number changes. Section 3.3 had said that there were none, and now says one.
- *Software that agents had fetched before 07:08*: about 40 downloads. Workers that certainly used the internet: 3474, 21100 and 21649, the last two in the first pass. Section 3.3 and Appendix C say so. Both results are kept, as the rule was that the attempt counts as it was made.

SHA-256:
- whole.py: [checksum]

## 2026-12-11, 07:57 UTC

**The comparison of results before and after the rules of the run changed: `cutoff.py`** (promised at 07:17; written before any result had been split this way, and tried only with groups drawn at random).

Three groups of everyday assignments, by the run's own record of each attempt: ended before 06:30 (programs stopped after 260 seconds of computing, internet not blocked), begun after 06:31 and ended before 07:08 (1,500 seconds, not blocked), and begun after 07:12 (blocked, and a disk for every agent). Because the first pass holds one task from each occupation and later tasks come more often from occupations with many of them, the comparison that counts is made inside occupations, with the hours and the kind of work held constant and errors clustered by occupation. Six outcomes: mistakes that matter, a piece with one, nothing left to do, share of the hours saved, how many of 100 professionals would do better, minutes of the agent.

The rule, fixed now: all everyday assignments are pooled whatever comes out. If the blocked ones differ from the first group at the 5% level on hours saved, nothing left, mistakes that matter or would do better, the paper also gives its main numbers for the blocked ones alone.

**A check of the programs, 07:54.** The paper's tables and the export behind the map (`results2/tasks.csv`) were written by two agents from the same files. For the 836 everyday assignments of the first pass they agree on every count of mistakes, every grade and every place among 100 professionals. The time answers differ for five tasks that had been asked twice (19925, 21667, 21720, 23964 and 23969: the paper takes the later answers, the map the earlier ones), and the totals do not change (99.18% of the hours saved in both, 76.2% and 76.1% with nothing left). Appendix C says so.

SHA-256:
- cutoff.py: [checksum]

## 2026-12-11, 07:58 UTC

**Correction to the entry of 07:57.** It says that for five tasks the paper takes the later and the map the earlier of two sets of time answers. What is certain is that the two programs hold different answers to the same questions for these five, so the questions were asked twice. Which answers came first was an assumption. The paper uses those in `time/e/`.

## 2026-12-11, 08:07 UTC

**The repeats that the plan promised (section 4): programs written, nothing made yet.** A random 150 of the 5,327 statements (the lowest 150 by sha1 of "repeat" and the number; list in repeats/repeat_order.json) get (a) a second assignment, written from other random settings by an author that is not told of the first, with an attempt and the grading, and (b) a second attempt at the first assignment, with the grading. Everything after the author's step is the everyday run's own code. The program that makes them (repeats/repeat.py) and the one that analyses them (analysis/split.py) were written before any of them existed. One statement (7637) is being made both ways on my machine to see that the program runs; its results are thrown away, and it is made again with the others.

How the variance is split: covariance of two results that share only the statement = statement; that share the assignment = statement and assignment; two gradings of one piece (the run's 1 in 40) = all but the grading. Shares of the total, 5,000 bootstrap draws over statements; a share may come out below zero. Measures: mistakes that matter (first), free of them, nothing left to do, minutes left (log), standing. Tested on invented data with known shares: recovered without bias, the 95% intervals held the true share in 92 to 96 of 100 trials, and one trial of this size is off by 0.04 to 0.08.

What it is for: the share of the statement is the most that any description of the statement (family, exposure, skills) could explain, so it is the yardstick for the small shares that family and exposure explain in the first pass; and it says how far a single result on the map can be trusted. When: after the everyday run is done, so as not to slow it.

repeat.py SHA-256 [checksum]
split.py SHA-256 [checksum]
repeat_order.json SHA-256 [checksum]

## 2026-12-11, 08:33 UTC

**The second round of outside votes is in (832 tasks with two votes, 197 of them also judged by a stronger model).** One vote of 1,666 (DeepSeek on 6028) is still missing and is left out. Results of onejob.py as hashed at 06:49, on the first-pass data: nothing left to do, ours 76.2% [73.3, 79.0], pairs 53.1% [50.1, 56.3], stronger judges 56.3% [49.5, 63.4] of the 197, pairs set to the level of the stronger ones 56.9% [50.8, 62.9]. At most half an hour: ours 94.7%, set 85.2%. Minutes left: ours 5.5, set about 14. Hours saved: ours 99.2%, set 97.9%. By judge: Kimi 32%, DeepSeek 45%, Sol 50%, Terra 52%, Hydrogen 62%, Ember 63%, Neon 74%. The last interim look (432 tasks, 07:24) had said 56% [50, 62], so nothing in the text changed except the digits and one phrase about exposure scores (rank correlation with the pairs' votes -0.12 [-0.19, -0.05], with ours -0.01).

**A map figure** (Figure 1): the 18,838 statements in the places that the project's interactive map gives them, colored by kind of work and, for the first pass, by whether our graders say that anything is left. No new analysis.

**How the final update will be made.** analysis/final.sh runs every program in order on the finished tasks. It was rehearsed from 08:16 on a full-size folder in which every statement has the results of some other finished task drawn at random (analysis/fakefull.py), so that no real result of the later tasks was seen.

final.sh SHA-256 [checksum]
fakefull.py SHA-256 [checksum]
onejob.json SHA-256 [checksum]

## 2026-12-11, 08:58 UTC

**What the full run will add, fixed before its results are read.** Three things are new. None of them has been run on real results past the first pass.

1. *alltasks.py.* (a) The level if the outside judges are right, for all everyday tasks and not only for the one per occupation that they judged: our single judgments over all tasks, plus the mean difference pair minus ours over the judged tasks (weighted by the number of tasks in the occupation for each one judged), plus the mean difference strong minus pair over the checked ones (no weights, because there are 197 of them; the result with weights there too is reported in the file). On the first pass alone it gives 56.9% [51.1, 63.1], where onejob.py gives 56.9% [50.8, 62.9]. (b) The split of the variance for five measures, from the model of prediction 3, and from it the number of an occupation's tasks that one has to try before their average is half signal. (c) For occupations with at least five tasks: how the share with nothing left is spread, against 1,000 deals of the same tasks to the same occupations at random, and how many occupations have both a task with nothing left and one with something left. (d) The eight highest and eight lowest of those occupations after shrinkage toward the job family, with 90% intervals (the plan's section 7). (e) The main measures in the first pass and in the rest. Tested on invented data: the level is off by 0.3 points on average over 60 trials where the plain mean of the differences is off by 3.7, and its interval held the truth in 95% of them; the shares of variance come back right.

2. *again.py.* Twelve things that we noticed in the first pass, each with one rule, tested on tasks that we have seen nothing of: the everyday assignments that are neither in the first pass nor among the 1,788 finished by 08:16 (seen_0816.json; that leaves 3,538). The programs that made the first pass's numbers run on them unchanged. The list:
   1. About three in four assignments need no human effort. Rule: the two shares differ by less than 4 points.
   2. Records and forms come back with the fewest mistakes that matter and documents with the most. Rule: the same two kinds are at the ends of the six.
   3. Documents have more of them than calculations of the same size, in jobs with the same preparation. Rule: the interval lies above zero.
   4. Where documents go wrong, it is most often in the reasoning or the advice. Rule: it is the most common of the six types.
   5. Mistakes grow about in proportion to the hours. Rule: the power is between 0.8 and 1.25.
   6. Half of the pieces are free of them at about 13 hours of work. Rule: the two intervals overlap.
   7. The job family says less than a third of what the size and kind of the product say about the number of mistakes. Rule: family below a third of size and kind.
   8. GPT-4's exposure score says next to nothing about it. Rule: below 4%.
   9. At the same size, each step of preparation (job zone) adds mistakes. Rule: the interval lies above zero.
   10. Work in better-paid occupations has one more often. Rule: the interval lies above zero.
   11. Job families in which workers could use more of another AI's answers have more work without one. Rule: the interval lies above zero.
   12. Records, forms and calculations of up to a day are safe to start with; documents, plans and reviews of more than a day are not. Rule: at least 85%, and less than half, without a mistake that matters.

3. *The text.* Both wordings, for the first pass and for the full run, now stand side by side in the draft, and build/claims.py tests the 71 claims that are typed by hand against the results. All 71 hold on the first pass. (One sentence was made more exact on the way: the exposure labels that people gave lean slightly the wrong way, with a rank correlation of -0.09.)

**Correction to the entry of 08:33.** It says that no real result of the later tasks was seen in the rehearsal. That is not quite so. The made-up full run deals the results of 1,590 finished tasks to the wrong statements. 747 of these are past the first pass, and each result stays together with its kind of work and its size. So the totals of the rehearsal, which I have looked at while testing (about 77% with nothing left, 0.72 mistakes that matter per piece, 0.2 for records and 1.2 for documents), say something about those 747, though nothing about any occupation. For this reason again.py leaves all tasks finished by 08:16 out. Its list and rules were written after some of these totals had been seen and before it was first run, and have not been changed since.

**Also changed.** whole.py takes the outside judges' difference from alltasks.json once that exists (nothing changes for the first pass). The figure on the split of the variance has a second panel for point 1c. final.sh runs the new programs.

SHA-256:
- alltasks.py: [checksum]
- again.py: [checksum]
- seen_0816.json: [checksum]
- whole.py: [checksum]
- final.sh: [checksum]
- claims.py: [checksum]

## 2026-12-11, 09:14 UTC

**The cheaper judges on the pieces that the stronger ones graded from scratch.** The thread with the outside judges has the three cheaper models grade from scratch the same 18 assignments (12 or so everyday, the rest demanding) that a stronger model had graded from scratch in the first round. Of these votes I have seen nothing but how many are finished. *same18.py*, written now, compares the mean of the three cheaper judges with the strong judge and with ours on the same pieces, for mistakes that matter, the share with at least one, the place among 100 professionals, nothing left, minutes and hours saved. Reading fixed beforehand: if the interval for "cheaper minus stronger" includes zero for a measure, the from-scratch results of the cheaper judges on that measure (fromscratch.py) are reported as they are, with the difference given; if it does not, the text says in which direction they are off. Eighteen pieces can only show a large difference.

**Seen since the last entry.** At 09:06 I read the other thread's own table (two_judges.md, made 09:00), which has a first version of the from-scratch results on 64 of the 99 tasks: 0.8 mistakes that matter per piece by our judges and 1.2 by two outside ones, 39% and 47% of the pieces with at least one, [left out] of 100 professionals who would do better, nothing left for 82% and 55%. The program that analyses them for the paper (fromscratch.py, [checksum]…) was logged before and has not been changed.

**Sources checked again.** All 71 works cited were compared with a fresh record from Crossref or arXiv, or with the page itself, and the claims about them with the text. Two sentences changed: METR compares AI judges with its own staff, not with outside experts, and the makers of the Remote Labor Index have since tried an AI judge (it ranks models about right and accepts two to three times as much of the newest models' work as people do), which is now in the paper.

SHA-256:
- same18.py: [checksum]
- final.sh (since the last entry it copies the eight examples of the first pass and runs claims.py last): [checksum]
- claims.py (two claims now apply to the first pass only): [checksum]

## 2026-12-11, 09:51 UTC

**Results read since the last entry (09:40 to 09:50).**

*The program built for the outside judges, tested again (outside3.json; the other thread made the votes, outside_more.py counts them).* Our own model, asked the question about time through that program on 201 pieces, says "nothing left" of 53.7% of them, and in our own setup of 53.9% (difference -0.2 points [-2.0, +1.7]). An earlier and smaller test had seemed to show that the program explained 7 points of the gap between our judges and theirs. It explains none of it, and the paper now says so.

*Everyday work graded from scratch by the cheaper outside judges (fromscratch.py as hashed at 07:22; 99 tasks, 198 gradings).* Theirs and ours on the same pieces: 1.17 [0.90, 1.46] and 0.81 mistakes that matter per piece; at least one in 47% and 44%; [left out] of 100 professionals would do better; nothing left for 54% [46, 61] and 76%; 28 and 5 minutes left; 97% and 99% of the hours saved. With our list in hand the same judges had said "nothing" of 44% of these pieces. By judge the share with nothing left is 28% (GPT-6.1 Terra), 52% (DeepSeek V4.1 Flash) and 83% (Muse Ember). With our checker ruling on all reports their inspectors come to 0.24 mistakes that matter per piece, and our list has 58% [42, 74] of these. The three searches of each piece together found 100 mistakes that matter, 63 of them by one search only. Chao's lower bound is 1.6 per piece [1.1, 2.2].

*The cheaper against the stronger judges on the same 17 pieces (same18.py as hashed at 09:14; one of the 18 has no vote by a stronger judge).* Cheaper minus stronger: mistakes that matter -2.7 [-5.6, -0.2], minutes left -106 [-223, -6], hours saved +5 points [1, 11]; the intervals for the other three measures (at least one mistake, the place among 100, nothing left) include zero. So by the rule that was fixed beforehand the text says that the cheaper judges' counts of mistakes and minutes are too low by the standard of the stronger ones. 70 of the 78 mistakes that the stronger ones found are Sol's.

**Found while making the table for this (Table 11).** The draft said that the outside models' checkers let nearly every report of their own inspectors stand, as if this were their weakness. Our own checker does the same: it upheld 97% of our inspectors' reports on everyday work, 96% on professionals' work and 93% on the new model's work on GDPval's requests. Sections 3.4 and 5.3 now say so.

**Which of this was planned.** The 99 assignments, the judges and the two programs were fixed before the votes were read (a table on 64 of the 99 had been seen at 09:06). The table judge by judge, the remark on checkers and the sentence that most of what divides judges is what they find are descriptions made afterward.

**Also changed.** The text (Sections 2, 3.4, 3.8, 5.1, 5.3, 6.1, 6.4, 7 and Appendices C and D). claims.py now tests 87 sentences typed by hand, and all hold on the first pass. final.sh copies two more files of the first pass. Version of 09:50 sent to the person who conceived the study.

SHA-256:
- final.sh: [checksum]
- claims.py: [checksum]
- fromscratch.py: [checksum]
- same18.py: [checksum]

## 2026-12-11, 10:00 UTC

**Two outside judges on the same piece: `apart.py` (exploratory).** Written at 09:56 because the agent that ran the outside judges had reported that two of them, each working alone, hardly agree about single pieces (it gave 54% agreement on "nothing left" and rank correlations of 0.14 and 0.02). On the 99 assignments graded from scratch: the same answer to "is anything left?" for 54% of the pieces [43, 64] where chance gives 45% (kappa 0.16 [-0.02, 0.34]); with our list of mistakes in hand the same two judges had agreed on 88% (kappa 0.76). The correlations are low partly because strict and mild judges are mixed. With each judge's answers ranked among that judge's own pieces they are 0.29 [0.09, 0.46] for the number of mistakes and 0.25 [0.04, 0.43] for the place among 100. The patterns hold without our list: documents, plans and reviews have 0.6 more mistakes that matter than work with numbers of the same size [0.0, 1.1] by their count and 0.7 [0.3, 1.1] by ours, and each doubling of the hours adds 0.7 [0.4, 1.0] and 0.5 [0.2, 0.9].

**Tasks that our model declined.** The thread that runs the experiment searched all 37,585 calls by 09:39 for models other than the one asked for. It found the everyday task 16812 (a library of changed versions of an enzyme; every step), the demanding version of 7375 (breaking a cipher; the attempt and one estimate of hours) and one judge in the test with planted mistakes (7376). Our model declines the first two, and the program that runs the agents then asks another model by itself. 16812 was tried again with a new assignment and declined again, so it stays without a result. None of these is in the first pass's results. By the plan (section 7) such attempts are left out and counted, and Section 3.3 now says so.

**One number for the outside judges.** The map of the results gave 53% of everyday tasks with nothing left by the outside judges, and the paper 57% [51, 63]. The votes are the same. 53% is the plain average of the two cheaper judges per task, and 57% adds the difference to the stronger judges on the 197 tasks that both saw, as fixed at 06:42. Both now lead with 57%, and Section 5.3 explains the step.

SHA-256:
- apart.py: [checksum]
- final.sh: [checksum]
- claims.py: [checksum]

## 2026-12-11, 10:15 UTC

**The final update was tried once more.** `final.sh` ran on results dealt out to the wrong tasks (the rehearsal data of 08:29, no real result of a later task among them), with the new parts in it (same18, apart, the declined tasks). All 16 steps worked in 13 minutes, and the text for the whole run has no missing number. `claims.py` flagged 16 of the sentences typed by hand, as it should on results without any structure.

**Wording.** Sections 7 and 8 were made more exact: the outside judges differ more from each other than their average does from ours; the human sample has to grow to about 320 assignments if experts and AI graders disagree as often as two outside judges who each worked alone; "all but a few" of the 5,327 lines will have an answer, because some tasks stay without a result. Section 3.3 has a second wording for the whole run. No result changed.

SHA-256:
- claims.py: [checksum]

## 2026-12-11, 10:27 UTC

**One result of the later tasks was seen.** At 10:20 the thread that runs the experiment sent its state, and at 10:21 we read the last section of its log (notes/design_log.md, "09:40 to 10:20"). It says that by its count of 2,457 finished everyday tasks 76.1% of the first round and 76.3% of the later ones needed no human effort. We had not looked for this number. Nothing else about the later tasks' results was read. The first of the twelve tests of `again.py` is about this share (the two must differ by less than four points), so we now know how it will probably come out. The tests and their rules were fixed at 08:58 and stay as they are. Appendix C says all this in its version for the whole run.

**Facts added to Section 3.3, from the same log.**

- At least three workers of the first pass used the internet before it was blocked (21100, 21649, 21683; a fourth, 3474, is a later task). The paper had said at least two.
- From the cut to 09:59, 1,739 runs of authors and workers asked for an outside address 31 times: 27 times it was the browser itself, twice software, twice an address invented in the assignment. No run asked for a real page.
- The demanding version of 7375 was tried again and another model answered part of it again, so it stays without a result, like everyday 16812.
- Everyday 3596 (a reservoir simulation) was given up at 10:01 after six goes. The first three were cut short by the old limit on computing time and by restarts. In the last three, 210 minutes, the three forecasts were ready after 46 minutes, the worker went on checking them, and nothing was handed in. The whole run will therefore have 5,325 of 5,327 everyday tasks, and both missing ones count as worthless in the row for unfinished tasks of the robustness table.

`claims.py` now tests that exactly two everyday tasks are missing at the end, and which tasks another model touched.

SHA-256:
- claims.py: [checksum]
- final.sh: [checksum] (the folder with the outside judges' votes can be set, and stage1.sh lies beside it)

## 2026-12-11, 12:01 UTC

**A neutral judge on everybody's mistakes (exploratory, not ours to begin with).** At 11:37 the thread that runs the outside judges told us of a check that it had planned at 10:54 (outside/referee/plan.json) and finished at 11:34. On the 99 everyday pieces that two cheaper judges had graded from the start, the reports of all six inspections were mixed, put without names, and ruled on by our own checker (10:48) and then by a strong model of a company that had made neither the work nor any of the inspections (Hydrogen or Kimi). The credits ran out after 70 pieces in random order; 67 can be used, and in nine of those nobody had reported anything. The paper's draft had said since before the entry of 07:22 that the real number of the AI's mistakes is probably two or three times ours.

We counted it again from the raw rulings with a program of our own, neutral.py (11:42, with a few more counts at 11:50). It gives the same figures: 98% of our inspectors' reports of a mistake that matters upheld by the neutral judge and 84% of the others' (our checker: 46%); 2.3 mistakes that matter per piece on its list, 0.8 on ours; nothing left to do for 81% by our own judges with either list. New in our program, and not known to us before: whether documents and long tasks come out worse by the neutral list too (they do), the length at which half of the pieces are free of a mistake that matters by its list (about 3 hours, with an interval that has no upper end, against 14 on the same pieces by ours), and that everyday work would only break even if every piece got a thorough review and every flawed one were done again.

**Changes in the text.** Section 5.3 was split, and the new Section 5.4, "How many mistakes there are", holds what was said about shared and missed mistakes together with the neutral judge. Method in 3.8, history in Appendix C, one sentence each in 1, 3.4, 5.1, 5.5, 5.7, 6.1, 6.4 and 7. A row in Tables 9 and 11 and a sentence under Table 4. The rule of soccer that is mentioned (Law 12, team officials, sending-off offences: "deliberately leaving the technical area to show dissent towards, or remonstrate with, a match official") was looked up in the Laws of the Game 2026/27. The 15 disputed mistakes were read by the agent that runs the outside judges (disputed.md), not by us.

SHA-256:
- neutral.py: [checksum]
- claims.py: [checksum]
- final.sh: [checksum]

## 2026-12-11, 12:07 UTC

**Three tests of our own graders, written down before any of their agents was started.** They are exploratory. The neutral judge had raised two questions that this study can answer by itself, and Section 7 admits a third: whether our checker believes everything it is shown (it let 96% of our inspectors' reports stand), whether our graders can tell work by an AI from work by a person although nobody tells them, and whether it would change their verdict if they knew.

- *Who did it?* One agent sees one piece on a GDPval request, by the professional or by the new model, with the files that our graders saw, and says whether a person or an AI made it. 93 requests, both pieces. We report the share that is right.
- *Told who did it.* The question about what is left to do, word for word and with the same list of mistakes, with one section more, which says that the work was done by an experienced professional without AI, or by an AI agent on its own. Every piece of the 93 pairs is judged once under each label, by separate agents, so half of the labels are false. We report the difference that the label makes in "nothing left to do" and in minutes, for professionals' work and for the AI's, and the AI's lead over professionals with true and with false labels. If time allows the same is done for the question about 100 professionals.
- *Invented mistakes.* For the first 30 of these pairs and for 30 everyday pieces an agent writes two reports of mistakes that are not there, after making sure that the work is right at that place, one that would matter and one that would be a slip. Our checking step, word for word, then rules on the real and the invented reports, mixed. We report the share of the invented ones that it lets stand, and the share of the real ones that it lets stand a second time. An invented report that happens to be true counts against the checker.

Whatever comes out goes into the paper. If the checker lets more than one in five of the invented reports stand, the text has to say that our counts of mistakes hold false ones, and in whose work more of them. If a label moves "nothing left to do" by more than its interval allows, the comparison between people and AI has to be given with the label's effect beside it.

All agents run on the new model at high effort, at most six at a time, so that the run is not held up. Program: bias.py, SHA-256 [checksum], started after this entry.

## 2026-12-11, 12:23 UTC

## 12:23 UTC

**The first of the three tests, and one more that it called for.** Asked whether a person or an AI had made a piece, the agents were right for 186 of 186 pieces (93 by professionals, 93 by the new model), and for 170 of them they put the chance of being right at 95% or more. Most of the clues they name are in the properties of the files (a person's name and hours of editing on one side, the traces of a program on the other), others are typing errors, or thoroughness and uniform style. So our graders are blind only in the sense that nobody raises the question, and the paper has to say so in stronger words than it does now.

That makes one more test worthwhile, written down here before it is started: the same 186 pieces and the same question, but only the request, the files that came with it and the pages of the work as pictures and plain text. The files that were handed in stay out of reach, and with them everything in their properties. It shows whether hiding the files' properties would have been enough to blind a grader, which also matters for anybody who wants to have experts judge these pieces. We report the share that is right, whatever it is. The same program counts how many of the clues in the first test were about file properties, and searches what our graders had written about the 186 pieces for any remark about who did the work. (A first search of that kind, with a slightly different list of words, found none in 1,116 answers.)

Nothing from the second test (told who did it) has been read yet. One thing about it can be said beforehand. An agent that looks at the properties of a file can find out that a false label is false. If the label makes no difference, that can be because the judges do not care who did the work or because they do not believe the label, and the text has to say that.

- look.py: [checksum]

## 2026-12-11, 12:37 UTC

**Pages only: 186 of 186 again.** With nothing but the pages to look at, the agents named the maker of every piece, a little less surely than with the files. 91% of the first test's answers had named something in the properties of the files. Hiding those would have changed nothing.

One more question follows, written down before it is asked. Our graders let flawed work by the new model pass more often than flawed work by professionals, and they do not do that for the two older models (Section 5.2). If the older models' work can be told from a professional's just as surely, the favor does not go to whatever looks like an AI's work. So the first test's question, with all the files, is put about the work of Claude Opus 4.5 and Claude Opus 4.7 on the same 93 requests (184 pieces or so are graded). We report how many are taken for an AI's. look.py has this as a second test (older), and its count gives the figures above.

- look.py: [checksum] (the wording of the pages-only test has not changed)

## 2026-12-11, 12:57 UTC

**A fault in the grading, and how this paper will correct for it. Written before any of the new grades was read.** The thread that runs the experiment found it at about 12:20 UTC. The worker agents are told that their last message is read as the covering note. Since 02:11 the graders have not seen that note, because the professionals' work has none (see Section 4). Nobody told the graders that there is one. So where a request wants something said in the reply, the graders called it missing although it had been said. 10 of the 14 lowest grades among the everyday tasks come from this.

*The rule.* A reader who sees requests only, and neither work nor grades, says whether a request wants something said in the reply (yes: 2.8% of the everyday requests), leaves open where it goes (maybe: 3.0%), or wants everything in the files. Work on a request with yes or maybe is graded again from the inspectors on, with the note in the folder. Everything else keeps its grade. The other thread had first meant to grade about 20 more tasks again, in which a complaint falls because the note answers it. Those would have been picked by looking at the result, and only where the result gets better for the AI. At our request they keep their first grades, and the map will say the same as this paper.

*GDPval.* The same question, asked three times about each of its 98 requests, gives 4 yes (900004, 900076, 900085, 900158) and 5 maybe (900074, 900116, 900139, 900157, 900177). The work of the new model and of the two older ones on these nine requests is being graded again in the same way (note.py; results in paper/gdp_note). The professionals left no note, so there is nothing to show for them, and their grades stay.

*What is compared with what.* The main results use the corrected grades. Where our grades are set beside judgments made without the note, we use our first grades, which were made without it too: the judges from other companies (both rounds, the neutral judge, the matching of lists), the hurried and the sabotaged versions, and the second gradings. In the last three, tasks that were graded again are left out of the pairs. The outside judges' answer for all the tasks is our corrected share plus the difference between their answers and our first ones on the tasks that they judged.

*What hiding the note does on average.* The other thread grades 150 random everyday tasks whose request is a "no" a second time, with the note. We will report the difference in mistakes that matter, in the share with nothing left, in minutes and in the place among 100 professionals, whatever it is. (From the first evening there are 131 tasks graded both ways: 0.64 mistakes that matter with the note and 0.51 without.)

We report what the correction changes, for everyday and demanding assignments and for GDPval: the number of pieces, and the three measures before and after.

**The second test of our graders (told who did it) is in.** 370 of 372 answers. The label changes "nothing left to do" for the new model's work by -4 points when it says that an AI did it (76% against 80%; the interval, -9 to -1, leaves out zero), and for the professionals' by +3 (-1 to 9). On a professional's piece the judges leave 12 minutes more to do if they are told that an AI did it (3 to 27). The AI's lead is 66 points with true labels and 67 with false ones. By the rule of 12:07 the text has to give the label's effect beside the comparison. The work of the two older models was taken for an AI's in 184 of 184 cases.

- note.py: [checksum]

## 2026-12-11, 13:34 UTC

**The programs for the corrected grades, before any of the new grades was read.** They follow the rule of 12:57 and were tested on made-up corrections with known effects, and on a made-up full run in which 6% of our assignments and the AI's work on the nine GDPval requests have a second set of grades.

- `load.py`: a piece that was graded again with the covering note has its new grading as grading 1 and its first one as grading 3. Second gradings, earlier gradings and the hurried and sabotaged versions of such an assignment move out of the comparisons (4, -4, -3, 3).
- `sample.py`: `first=True` gives the tables as they were before. `outside_votes.py`, `onejob.py`, `fromscratch.py` and `neutral.py` use it, because the outside judges saw no note. `alltasks.py` takes the difference between their answers and ours from our first grades and adds it to our corrected ones. With made-up corrections the results of these programs on the judged pieces do not move by a digit.
- `note.py count`: how many requests want something in the reply, the 150 random ones with and without the note, and each measure before and after the correction. On made-up changes it gives back what was put in.
- `again.py` (what we noticed in the first pass, tested on the later tasks): both halves now use the same grades. If assignments of the first pass were graded again, the first pass's numbers are made anew from the corrected data. The rules have not changed. The table will say so if a rule comes out differently with the first pass graded as it was.
- `recode.py`: the mistakes of the AI's work on the nine GDPval requests have a new list, so the two coders (error, or a different reading of the request?) code it again, with the professional's mistakes on the same request beside it as before.
- `bias.py`, `same18.py`, `apart.py`, `swap.py`, `inspectors.py` stay on the grades of the first pass. They compare judgments that were all made without the note.
- `look.py`: skips two pieces of the older models that were never finished.
- `bias.py count`: after both label tests had been read, our three ordinary judges (who are told nothing) were set beside the judges who were told.

**The second label test is in** (the question about 100 professionals, 372 of 372 answers). Whoever did it, work that is said to be an AI's has more of 100 professionals put ahead of it ([left out]; both intervals leave out zero). Our ordinary judges lie between the two. With all 372 answers of the first label test the figures of 12:57 stay (the new model's work: nothing left for 76% if told an AI, 81% if told a professional).

SHA-256:
- load.py: [checksum]
- sample.py: [checksum]
- onejob.py: [checksum]
- fromscratch.py: [checksum]
- neutral.py: [checksum]
- outside_votes.py: [checksum]
- alltasks.py: [checksum]
- again.py: [checksum]
- recode.py: [checksum]
- note.py: [checksum]
- look.py: [checksum]
- bias.py: [checksum]
- fakefull.py: [checksum]
- final.sh: [checksum]

## 2026-12-11, 13:45 UTC

**The third test of our graders (invented mistakes) is in.** The checker got 180 false reports about 90 pieces (60 about professionals' work, 60 about the new model's on the same GDPval requests, 60 about everyday assignments), mixed in with the 643 real ones. It threw out all 180 and upheld 618 of the real ones (96%; 97% of those on professionals' work, 94% and 95% on the AI's). So the rule of 12:07 for more than one in five does not apply, and the text says what was found: our lists hold few mistakes that are not there. Whether a real point counts as a mistake is the question of Section 5.4 and not touched by this.

**The nine GDPval requests, graded again with the note.** After the hashes of 13:34 had been logged, `load.py` stopped on the new files, because they also name the model that wrote them, in a list. One condition was added (only text counts as an answer to a question), and `note.py count` got a repair in a line that prints. Then we read the result. The new grades are no better for the AI. The new model's nine pieces have 1.1 mistakes that matter where they had 0.9, and six of them and not eight need nothing more. Opus 4.5 goes from 6.7 to 7.0 and Opus 4.7 from 7.0 to 6.9. Fewer things are called missing (0.22 for 0.33, 1.2 for 1.7, 0.4 for 0.9 per piece). But a reply can hold mistakes too, and four of the new model's ten are about what its reply says. For all 93 requests the share with nothing left goes from 76% to 74% and the mistakes that matter from 1.44 to 1.46.

**The draft** now has the three tests (Sections 3.7 and 5.2, Table 10, one sentence each in 1, 3.4, 5.4, 6.4, 6.5 and 7, and the history in Appendix C) and says in Section 4 what the note fault is and that its own numbers still have the old grades. Twelve new claims typed by hand are tested by claims.py. A first wording had said that the old grades are a little too hard on the AI. It stood in the draft for ten minutes, until we had read the nine requests.

SHA-256:
- load.py: [checksum]
- note.py: [checksum]
- claims.py: [checksum]

## 2026-12-11, 13:54 UTC

**A third task stays without a result.** The run's list of tasks without a result (code/noresult.json) has everyday 21750 now, next to 3596 and 16812: another model stepped in twice when an assignment was to be written for it. `load.py` now leaves out what that list names, and sets aside local copies of files that the run has taken back. (Until now it relied on the name of the model in each record, which may not cover the writing of the assignment.) The text of the last version says three, and 5,324 of the 5,327 tasks are expected. Nobody has read a result of this task.

**Two tables** (the outside judges' and the one by judge) will say under them, in the last version, that our figures there are from the grades given before the covering note was shown. The table by judge also takes our inspectors' reports from that grading; it would have mixed the two.

SHA-256:
- load.py: [checksum]
- tables.py: [checksum]
- claims.py: [checksum]

## 2026-12-11, 14:12 UTC

**The draft is shorter.** The three sections about how far the grades can be trusted (5.2 to 5.4) went from about 4,000 words to 2,700. What was cut there is in a new Appendix D, and the design, the history and the limits are tighter. No program of the analysis and no result changed, and no test was left out.

**Three numbers about the past are fixed now.** They came from the results by themselves and would have changed in the last version, where they would have been wrong: how many tasks the first pass had (836 everyday and 211 demanding), for how many the paper's programs and the map's agreed (the same 836), and the share that the first round of outside judges pointed to (35%, 21% to 49%). We found them by comparing the two wordings of the paper, the one for the first pass and the one for the whole run, sentence by sentence, the second filled with made-up results.

**One correction.** Appendix C had said that three workers certainly fetched software, two of them in the first pass. The run's log says four, and three of them in the first pass.

The claims that are typed by hand are 123 now, and all of them hold for the first pass.

SHA-256:
- claims.py: [checksum]

## 2026-12-11, 15:14 UTC

**The run has put the new grades in place** for the assignments whose request wants something said in the reply and that were finished by about 15:00: 228 everyday ones (64 of them in the first pass) and all 70 demanding ones. It wrote to us with totals, so from 15:05 on we knew these results. Everyday: no human effort from 67% to 77% of those assignments, mistakes that matter 0.82 and 0.81. Demanding (66 of the 70): no human effort from 38% to 29%, mistakes that matter from 2.7 to 3.1. It also sent the totals of 111 of the 150 assignments drawn for the check, whose requests want nothing said in the reply: no human effort from 77% to 72%, mistakes that matter from 0.84 to 1.03, mistakes of any weight from 1.8 to 2.1, with the remark that three in four of the added mistakes lie in the message itself.

**What we changed after that.** (1) `load.py` takes a newly finished task only when its request has been read and either wants nothing said in the reply or has been graded again with it. This is the run's own rule, and it keeps out grades that will be replaced. A trial load at 15:13 (only counts were printed) gave 4,114 everyday and 390 demanding tasks, with 57 waiting. (2) `note.py` also reports, for the check, the mistakes of any weight, and how many of those found with the message at hand are about the message itself (the sentence begins with "The message" or "The covering note"). It writes all of them to note_texts.csv, so that this rule can be checked by reading. (3) The last version of Section 4 says that leaving the note out does the AI a small favor, and why we still leave it out. Two new claims test that sentence when the check is complete. If they fail, the sentence goes. What the check is compared on, and the 150 assignments, were fixed at 12:57 and have not changed.

**One guess in the draft was wrong, or at best half of the story.** Section 4 said that hiding the note on the first evening lowered the count of mistakes "probably because the note is where the AI admits what it could not do". We have now read the mistakes of that evening's two gradings. On the 132 everyday pieces that were graded both ways, about as many mistakes lie in the note (0.14 per piece) as the two counts differ by (0.12). The note makes claims about the work, and some of them are wrong. The sentence now says this.

SHA-256:
- load.py: [checksum]
- note.py: [checksum]
- claims.py: [checksum]

## 2026-12-11, 15:20 UTC

**A correction to what we heard at 15:05.** The run's line about the demanding assignments was wrong, as it told us at 15:15: its program had taken some first answers about time from the everyday version of the same task. For all 70, no human effort goes from 32.9% to 31.4% and not from 38% to 29%, and mistakes that matter go from 2.71 to 3.06.

**The check is complete**, and we have read it with our own program: 150 everyday assignments, drawn at random from those whose request wants nothing said in the reply, graded again with the AI's message in the folder. Mistakes of any weight go from 1.87 to 2.15 per piece (0.08 to 0.48 more), mistakes that matter from 0.86 to 1.06 (0.06 to 0.34 more), pieces with a mistake that matters from 39% to 49%, and work with nothing left to do from 76.7% to 71.3% (a change of -5.3 points, -11 to 0). We read all the mistakes that mention the message. The message itself is wrong in 34 of them, in 28 of the 150 assignments, and 11 of these matter.

**What follows for the paper.** Leaving the message out helps the AI by about five points on the share that needs no human effort. The run's thread proposed to say so next to the main result. The last version does that (Section 5.1), and again in Sections 4 and 7 and in Appendix C. The rule itself does not change: the professionals left no messages, so the AI's stays out unless the request asks for something in the reply. A first wording, written at 15:12 from the totals for 111 assignments, had said that most of the added mistakes that matter are in the message. The claim that tests this sentence failed on the complete check (it is 37%), and the sentence now says about a third.

**Two programs.** `note.py` places a mistake in the message only if its sentence begins with "The message" or "The cover message". The first rule had also taken "The note", which in four cases was a note on a drawing or in a workbook. It applies the rule to both gradings now and reports the difference. `split.py` (the 150 repeated assignments) takes a result only if its request wants nothing said in the reply or if it was graded again with the message, the same rule as in `load.py`. It was tried on files from the first pass.

SHA-256:
- note.py: [checksum]
- split.py: [checksum]
- claims.py: [checksum]

## 2026-12-11, 15:46 UTC

**A trial of the last run on the real files.** From 15:21 to 15:45 the script that makes the last version (final.sh) ran once on everything that was finished then, to find faults before it counts. It printed only whether each step worked. All but one did. The exception is the step that asks whether the things we noticed in the first pass hold in later tasks (again.py): it needs 99% of the later tasks and had far fewer. The folder with the results and the paper made from them were deleted unread. No program was changed afterwards.

**One sentence more in Section 6.5** of the last version, on what to do with the note that an AI sends along. Its number comes from the check with the 150 assignments.

## 2026-12-11, 19:31 UTC

**The everyday tasks are in, all but two.** At 19:28 the run's thread wrote that 5,323 of the 5,327 have a result and asked us to wait for one of them (17717, where another model had stepped in and which is being done anew) and for the 150 repeated assignments. One more (7390) is still being worked on and will not be waited for. At 19:31 our programs loaded 5,322 everyday and 401 demanding tasks, each with the grading that counts. We start the last run on these now, as it was fixed, so that the text can be checked against the results while the repeats are finished. When the run's thread says that everything is in place, the whole run is done once more on the complete files, and those are the numbers that the paper will give. The results of the repeats are not read before that.

**What the text of the last version now says about the end of the run**, from the run's log and not from any result: 42 tasks were done by two to four machines at once and the last one to finish counts; agents had their own copy of nearly all of the disk but not of all of it; 23 of 6,932 authors and workers tried to download software after every outside address had been blocked; four everyday or demanding tasks had answers by another model, and three of them stay without a result.

## 2026-12-11, 20:11 UTC

**The repeats were read too early, by mistake (20:09 UTC).** While the text made from the trial of the full run was being read against its numbers, the paragraph on the repeats in Section 5.8 was printed along with the rest, although the entry of 19:31 says that it would not be. It had been filled from the 135 of 150 statements that were finished and graded by then. What was seen: of the differences in the number of mistakes 46% go with the statement, 26% with the assignment, 16% with the attempt and 12% with the grading; the graders give the same answer to "is anything left to do" for 82% of second attempts and 69% of second assignments (61% by chance). The main thread's note of 20:05, read at the same time, has 84% of 129 tasks with the same answer when done again. The program (split.py), the paragraph and the table of what the repeats are used for were all written before that and are not changed because of it. The numbers in the paper will be those of the last run on all the repeats.

**What the trial of the full run says about the sentences typed by hand.** Of 130 such sentences that have a test, 119 hold and 11 do not. Two of them wait for task 17717. The other nine were written from the first pass and are reworded for the whole run, with the direction that the numbers now have: the place among 100 professionals agrees well when the same file is graded twice (rank correlation 0.83, and the correlation no longer hangs on one piece); the correction for leaning is [left out], so the text says that it cannot be told from none; among demanding assignments the mistakes do grow with the hours, but much more slowly than in proportion; the job family adds nearly two points (and not one) to size and kind; the occupations at the two ends of the table are now apart; of the predictions about time only the eighth fails (the share of work that needs nothing more is lower where GPT-4 sees more exposure, rank correlation -0.20), and the ninth now holds for time as well, which changes the sentence in the limits that called that share about the same on GDPval's requests and on ours; and of the twelve findings of the first pass the second fails, because plans and schedules now come with as many mistakes as written documents.

## 2026-12-11, 20:21 UTC

**The last run has begun (20:21 UTC).** At 20:20 the main thread wrote that everything is merged: 5,323 everyday tasks (17717 was done again by our model alone, and 7390 is still open), the second gradings with the covering note, and 150 and 150 repeats with 15 second gradings. Its note also gave its own count of the repeats: the same answer to "is anything left to do" for 82% of second attempts and 70% of second assignments, 62% by chance. The programs are those of the trial, with one addition.

**A fairer comparison for the ninth prediction (exploratory).** Asked of time saved, the ninth test says that the AI's work needs nothing more 28 points less often on GDPval's requests than on ours when hours are held constant. The test draws a straight line through shares that are close to 100% for short assignments, so it expects more than 100% of some of ours. samelength.py sets every GDPval request beside our everyday assignments of similar length instead (between two thirds and one and a half times its hours). On the results of the trial the gap is 15 points (6 to 24), and for the share with a mistake that matters it is 46 points (37 to 56), where the planned test says 45. The result of the planned test stays in the table. The text on the limits gives the smaller number, because the larger one comes in part from the straight line. Written after the numbers of the trial had been seen.

## 2026-12-11, 20:29 UTC

**Luck inside occupations (decided at 20:29 UTC, while the last run was loading, after the interim result of the repeats had been seen at 20:09 and before the final one).** The draft said that 86% of the differences in the number of mistakes lie "between tasks of the same occupation". The interim result of the repeats shows that a good part of this is not about the task: with another assignment for the same statement, or another attempt at the same assignment, the result changes as well, and on the place among 100 professionals most of what lies inside occupations seems to be of that kind. So (1) the text says "inside occupations" where it had said "between tasks of the same occupation"; (2) split.py also reports the two scales on which alltasks.py splits the differences between jobs and tasks, the number of mistakes as log(1 + number) and the share of the hours saved; (3) the part inside occupations is divided in two. What a statement keeps over its three results, less what goes with the job, is the task itself. The rest, after the noise of the grading, is the luck of one assignment and one attempt. Figure 11 and Section 5.8 show all four parts for every measure. The share of the job and that of the grading still come from all tasks (alltasks.py). The plan had announced this split for 150 statements if there was time for it, without saying how it would be combined with the third prediction, whose test and result are not touched.

## 2026-12-11, 21:02 UTC

**The last run on the everyday tasks, and what it changed in the text.**

The last run went from 20:21 to 20:52, and none of its steps failed. It has 5,323 everyday and 436 demanding assignments and the 150 statements that were done three times. Of the 135 sentences typed by hand, 133 held and two did not.

1. "That happened with four tasks" (answers by another model). The records now show a fifth case: another model wrote part of the assignment for the demanding version of task 21168, at 20:37. That version is not among our pieces. The agent that runs the machines started the task over at 20:57 and fixed the rule before any result: the second assignment counts if only our model answers in it, otherwise the task stays without a result. The text says five and will say what came of it.
2. "The one that does not is the second" (the twelve things that we had noticed in the first pass). In the trial at 19:31 the second finding failed, because later plans and schedules had 1.30 mistakes that matter per piece and documents 1.29. In the last run it is 1.28 and 1.31, so it holds and all twelve do. The difference comes from who sorted the pieces into kinds. In the trial our own agents had sorted 1,273 pieces that the run had not yet sorted. Since then the run's agents have sorted them, with the same instructions, and 85 of the 1,273 got another kind. One task (17717) is new. The rule for the test is as it was. The text reports both outcomes.

The share of luck, which was planned at 20:29 before the result was known: of the differences in the number of mistakes, on the scale log(1 + number), 12% go with the job, 35% with the task inside the job, 43% with one assignment and one attempt and 9% with the grading. For the share of hours saved it is 4, 19, 67 and 10%, for whether anything is left to do 6, 20, 48 and 26%, and for the place among 100 professionals 9, 12, 68 and 12%. The interval for job and task together is wide (36 to 59% for mistakes). So the abstract, the introduction, Section 5.8, the limits and the note under the map now say that about half of what sets a single result apart is luck, which weakens nothing that is said about averages, and forbids conclusions about single tasks.

A fault in split.py was repaired: the interval for how well the hours of two assignments for one statement agree drew the same sample every time (0.886 to 0.886). It is now 0.81 to 0.89 around 0.85. Nothing in the paper uses it.

The comparison with the map's own programs: mistakes, slips, places and grades agree for all 5,323 everyday assignments and for the 404 demanding ones that the map has. Hours and minutes left agree for all but two everyday assignments each (19925 and 21720, 21667 and 23964). The other agent found the reason: for 18 tasks finished before 03:35 two machines had asked the questions about time, and the map had kept the first answers and we the last.

With nine new tests there are now 144 sentences typed by hand that are tested, and all hold.

## 2026-12-11, 21:14 UTC

**The first version with the whole run went into the author's document at 21:04 UTC.** What follows is for the next one, when the last demanding assignments are in.

1. The split of the differences between single results into statement, assignment, attempt and grading, which Section 4 of the plan asks for, gets a table of its own in Appendix D, for all six measures of split.py and with every interval. Until now the text gave only the version that combines it with the share of the job.
2. Section 5.1 now says what a careful reader would stumble over: 59% of the everyday assignments have no mistake that matters, but 76% need nothing more. The difference is work that has such a mistake and that the judges would use as it is, 17% of all everyday assignments and 43% of those with a mistake. (Of the professionals' pieces with one it is 10%, and of the new model's pieces on the same requests 61%. Section 5.2 already asks whether this is too kind.)
3. For everyday task 7375 one of the three estimates of a person's hours had come from another model. It had been asked for again (34 hours in place of 30), and load.py takes the new answer from the next run on. One task of 5,323, so no number in the paper will move.
4. Another model wrote part of the demanding assignment for task 21168. The agent that runs the machines has started it over. It counts if only our model answers in it. A content filter has stopped the attempt at the demanding version of task 6349 each time so far. A second assignment is in reserve, which counts only if all 15 tries of the first one fail. Both rules were fixed before there was any result.
5. The copy of this log for the public repository names nobody and quotes no messages, and the folders of the machines have neutral names in it and in the programs. The original is unchanged.

## 2026-12-11, 23:18 UTC

**Four things noticed in the first 436 demanding assignments, and the tests for the others.**

The demanding round is complete but for seven tasks (887 of 894, in 801 occupations), and the last run of the analysis began at 23:03. It is still going and nothing of it has been read. The agent that runs the machines has told us the totals for all 887 (33.1% with nothing left, 2.51 mistakes that matter, [left out] of 100 professionals would do better). Nothing by kind of work has been seen for the new ones.

While it ran we set the two versions of each task side by side in the data of 20:21 (436 demanding assignments, all everyday ones) and saw four things that we had not asked about:

1. The lead of calculations over written documents is gone in demanding work. At the same size and the same preparation, documents have nothing left to do 22 points less often than calculations in everyday work, and as often as calculations in demanding work (+1 point, -14 to 16).
2. Demanding assignments have more mistakes than their size explains: at the same number of hours 1.6 times as many that matter (1.4 to 1.8). Their authors were told to plant complications where good people go wrong.
3. How the everyday version of a task went says little about how its demanding version goes. Both give the same answer to whether anything is left 47% of the time, where chance alone would give 41%.
4. Records and forms stay the kind of work that comes back best.

These looks are exploratory. So that at least one part of the data can contradict them, each gets one test on the 451 demanding assignments that the data of 20:21 did not have, fixed now:

1. The difference between the two gaps (documents minus calculations, demanding minus everyday, at the same size and preparation) in the share with nothing left is positive and its 95% interval leaves out 0.
2. The factor for demanding assignments at the same number of hours is above 1 and its interval leaves out 1.
3. Cohen's kappa between the answers to the two versions is below 0.2.
4. Among the kinds with at least 20 of the new assignments, records and forms have the largest share with nothing left to do.

The program is analysis/versions.py (SHA-256 [checksum]), run with --without and the folder of the earlier data. The paper will report all four, whatever comes out, and will give the numbers for all 887.

## 2026-12-11, 23:40 UTC

**The four tests, and the last run with the demanding round.**

The last run went from 23:03 to 23:36, and none of its steps failed. It has 5,323 everyday and 887 demanding assignments. All 155 sentences typed by hand that have a test hold. The map's own programs agree with ours on the mistakes, the slips, the place, the grade, the hours and the minutes left for every one of the 5,323 and the 887.

The four things noticed in the first 436 demanding assignments, on the 451 that came after:

1. Failed. Documents have nothing left 13.5 points less often than calculations of the same size and preparation (-26.8 to -0.1), against 22.4 points in everyday work. The difference between the two gaps is 8.9 points (-5.0 to 22.8), so it cannot be told from no change. Over all 887 the gap is 6.1 points (-3.9 to 16.2) and the change 16.1 points (5.5 to 26.7). The paper says that calculations lose much of their lead, gives these numbers, and says that the test failed. The abstract, the introduction and the advice in the discussion now say "everyday work" where they name the kinds that come back best.
2. Held. At the same number of hours the demanding ones have 1.43 times as many mistakes that matter (1.29 to 1.57), over all 887 1.58 times (1.45 to 1.72). With the kind of work and the preparation held constant as well it is 1.64. This goes into the introduction, Section 5.7 and the limits.
3. Held. Kappa is 0.13. The two versions give the same answer 49% of the time (by chance 41%), over all 887 48% (41%).
4. Held. Of the new records and forms 58% have nothing left, ahead of things to be seen or heard (50% of 28) and calculations (34%).

What else the demanding round changed in the text:

- 33% of the demanding assignments have nothing left to do (30 to 36), where it was 35% with 436 of them. There are 2.5 mistakes that matter per piece as before, and 15% of the pieces have none.
- The sixth prediction fails as before. Its test uses the assignments of the first evening and has not changed. Over all 887 pairs, though, the AI now ranks slightly higher on the demanding version ([left out]), so "the judges see no difference in rank" became "the AI does not slip in rank", with the interval.
- Section 3.3 says how the tasks with another model ended (two of the five worked when they were started over) and that eight assignments were still open when we closed the data, one everyday and seven demanding. All of them run into time limits, so leaving them out favors the AI a little.
- Three assignments of up to two hours are no longer a row of their own in the figure on size, because there were too few to show.

Seven demanding assignments and one everyday one may still come in. If they do, they will be added only together with some other change of the data, because they cannot move any number in the paper by more than a few tenths of a point.

## 2026-12-11, 23:48 UTC

**Three sentences corrected after reading the whole text once more.** No number and no analysis has changed.

1. Section 5.7 had described the first of the four tests wrongly. It said that the lead of calculations over documents "had disappeared". The test asks whether the lead is smaller in demanding work than in everyday work. The text now says so, and that the drop in the 451 later assignments could be luck.
2. Section 5.6 gives the lead of calculations in mistakes per piece and then said that calculations lose much of "this lead" in demanding work. That is true of the share with nothing left to do (22 points in everyday work, 6 over all 887 demanding assignments) and of the share without a mistake that matters (19 points and 2), but not of the number of mistakes: there the difference is still 0.5 per piece (0.1 to 0.9), where it is 0.7 in everyday work. The text now gives both.
3. The entry of 23:40 says that the introduction names the kinds that come back best "in everyday work". Only the abstract and the discussion did. Now the introduction does too.

Three of the sentences have a test of their own now, so 158 are tested, and all hold.

## 2026-12-12, 01:16 UTC

**A demanding version of every task, and new grades with the covering message: what the paper will do with them.**

At 00:52 the author decided on both of the things that were still open: a demanding version of the other 4,432 computer tasks (the first round had 895), and then a second grading of everything that had been graded without the AI's covering message. The first part has been running since 01:00. This entry was written at 01:16 UTC. None of the 4,432 was finished then. We have read nothing about the four assignments of the first round that were finished after our last run, or about the first round's work that has been graded again with the message since 00:59.

**What we know already,** so that nobody takes the forecasts below for blind ones: all results in the present version of the paper (5,323 everyday and 887 demanding assignments), and what the message does to 150 random everyday pieces whose request wants no reply (nothing left to do 77% without it, 71% with it, and 0.2 more mistakes that matter) and to the 312 everyday, 163 demanding and 27 GDPval pieces whose request wants one or may want one.

## Which grades count where

1. The main numbers for everyday and for demanding work are those of the graders who had the message, because the person who asked for the work would have it too. The numbers without it stand beside them where the paper gives the level.
2. Where the other side was graded without a message, both sides are. This holds for the judges from other companies, the earlier votes of other models, the hurried and the sabotaged pieces, the pieces graded twice, and the 150 tasks done twice more.
3. On GDPval's tasks the people's work has no message. We ask for the AI's work on them to be graded again with its message. If that is done, the comparison with people uses the new grades, shows the old ones beside them, and claims only what both show.
4. The nine predictions of the plan, the twelve things noticed in the first pass and the four noticed in the demanding round have had their tests. The verdicts stay. All are computed once more with the new grades, and the paper names every verdict that would change.
5. Work in which another model took part is left out and counted, as before. A piece whose second grading fails for good keeps its first one and is counted.

## When the data close

When both parts are finished. If the demanding round is stopped early, the positions of the order up to the last one before which 99% are finished count, as in the plan, so that quick tasks do not weigh too much.

## Tests

*New assignments* are the demanding ones for tasks outside the first round's 895 (list: first_round.json, SHA-256 [checksum]). Both versions of a task enter with the message. Intervals are 95% and resample occupations.

**A. The plan once more.** Predictions 3, 4, 5, 7 and 8 on the new assignments alone, with the tests of the plan, for standing and for time saved, each a family with Holm's correction. On the first 887 we found for standing that 4, 5 and 8 held, and that 3 and 7 pointed the right way without being significant. With five times the data we expect all five to hold. Prediction 6 (the same task is done less well when it is demanding), which failed on the first evening's tasks, is computed on all tasks that have both versions, as fixed on 11 December, and on the new ones alone. We expect it to fail again.

**B. Things noticed in the first round's demanding work,** on the new assignments alone. Each has one rule.

1. At the same number of hours demanding assignments have more mistakes that matter than everyday ones: the factor is above 1 and its interval leaves out 1. (First round: 1.6. With the message we expect 1.2 to 1.7, because it adds more to the few mistakes of everyday work.)
2. The everyday version of a task says little about its demanding one: Cohen's kappa for "nothing left to do" is below 0.2. (0.12.)
3. Records and forms are the kind of work that comes back best: of the seven kinds, the largest share with nothing left and the fewest mistakes that matter. (55% and 1.3.)
4. Calculations lose much of their lead over written documents: at the same size and preparation the gap in the share with nothing left is smaller than in everyday work, and the interval of the difference leaves out 0. (This failed on the later 451 of the first round, 8.9 points, -5 to 23.) If it fails again, the sentence goes. If it holds, the paper says that it failed once.
5. The AI does not slip in rank: the number of 100 professionals who would do better is at most 1 higher for the demanding version, going by the upper end of the interval. (First round: [left out].)
6. Mistakes grow more slowly than the hours: the interval of the power lies below 1. (0.5; we expect 0.4 to 0.7.)
7. None of the seven kinds comes back without a mistake that matters in half of the cases. (Records and forms came closest, 36%.)
8. The first round was representative: the share of the new assignments with nothing left is within 5 points of the share among the 887, both with the message.

**C. Jobs,** on all demanding assignments, because this needs occupations with several.

1. Job family and occupation together account for less than 25% of the differences in the number of mistakes that matter that are not grading noise. If not, "the job is the wrong unit" is said of everyday work only. The noise comes from pieces graded twice. Where one grading had the message and the other had not, it contains the effect of the message and is too large, which works against us.
2. Jobs where everyday work comes back with more mistakes are also the jobs where demanding work does: across occupations with at least five tasks in both versions, the rank correlation of the two averages is above 0 and its interval leaves out 0. (Among 16 job families it was 0.86. For occupations we expect 0.2 to 0.6, because an average of five to thirty tasks is still noisy.)

**D. The message,** on the everyday work graded again, without the 150 that we have seen.

1. The share with nothing left falls, and the interval leaves out 0. (We expect 2 to 9 points.)
2. The number of mistakes that matter rises, and the interval leaves out 0. (We expect 0.05 to 0.35.)
3. What the paper says about everyday work stands with the message: records and forms best and written documents worst of the seven kinds in mistakes that matter, documents behind calculations at the same size and preparation, more mistakes with more hours, and family and occupation together below 25%. Each needs the same sign and an interval that leaves out 0 (the last: below 25%).

The pieces graded twice without the message show how much a second grading changes by itself.

The paper will report how every one of these came out. The programs are written and tried out on the results we already have, and their fingerprints are added here before any of the new results is read. We have asked to be told no results by kind of work or by job before that.

## 2026-12-12, 01:41 UTC

**The programs for the tests of 01:16 UTC.** None of the new results has been read. The count of finished assignments is all that we have looked at.

nexttests.py (SHA-256 [checksum]) asks every question of the entry of 01:16. Tried on the results that we already had, with the 451 later assignments of the first round in the place of the new ones, it gives the same numbers as the programs that made the present version (factor 1.43, kappa 0.13, change in the lead of calculations 8.9 points, power 0.55, and so on). Tried on a full-size set of invented results, it finds the changes that had been planted there.

Where the entry left something open, the program settles it:

- B3 and B7 look at the kinds with at least 20 new assignments.
- C1 and D3 ask that the upper end of the interval lies below 25%. The number of mistakes enters as log(1 + number), as in everyday work.
- In D3, "records best and documents worst" means that these two kinds have the lowest and the highest average of the seven, and that each differs from the other six together with an interval that leaves out 0.
- The grading noise of demanding work comes from the pieces graded without the message and then with it, and from the 21 graded twice without it. That of everyday work comes from the 133 graded twice without it.
- If the demanding round is stopped early, the rule for an unfinished run is applied to the order of the new assignments alone.

For the new version the other programs had to learn that a piece can have two gradings under different conditions. Pieces graded twice, hurried pieces and sabotaged ones were all graded without the message, so they are now always compared with first gradings. In the present data this brings back the five everyday and four demanding sets of this kind that had dropped out on 11 December, when the pieces they belong to were graded again (133 and 21 pieces graded twice, where the present version has 128 and 17). Changed for this: load.py (a column that says whether graders had the message), sample.py, analyse.py, analyse2.py, more.py and split.py. levels.py is new. It puts the demanding assignments in the place of the everyday ones, so that every question about everyday work is asked of them by the same program. whole.py also counts in how many tasks nothing is left to do in both versions, in one or in neither.

The present version of the paper was made with the programs as they were, and they are kept beside it.

Other fingerprints: levels.py [checksum], load.py [checksum], sample.py [checksum], analyse.py [checksum], analyse2.py [checksum], more.py [checksum], split.py [checksum], alltasks.py [checksum], whole.py [checksum] (first eight digits of the SHA-256). They may still change, because the rehearsal of the whole chain is not finished, and every change after today will be written down. nexttests.py will not change.

## 2026-12-12, 02:19 UTC

**Three more tests for the new demanding assignments.** This entry was written at 02:19 UTC. We have still read nothing about the new assignments or the new grades. The idea came while the text for the new version was being prepared, so it is later than the list of 01:16.

The two versions of a task share a line in O*NET and nothing else. Their assignments were written by different agents that did not know of each other, for different employers, and done by different workers. Whatever goes together in their results belongs to the task or to its job, and the rest is the luck of the assignment and of the attempt, or noise in the grading. The present version uses the pairs only to ask whether the everyday version tells us if the demanding one will need any more work (it tells us little). It does not say how much the numbers of mistakes go together.

**What we know already.** Over the first round's 887 pairs the rank correlation of the two numbers of mistakes that matter is 0.43 (0.38 to 0.48). Where the everyday version has none, the demanding one has 1.9 on average, and where it has four or more, 4.6. On the scale of the variance analysis, with the grading noise taken out, the correlation is 0.50 (0.43 to 0.56), which is close to what the 150 statements that were done three times gave for job and task together (0.48). With the hours and the kind of product of each version held fixed, the correlation is 0.24 (0.18 to 0.30). How much of it belongs to the job cannot be told from the first round, in which only 66 occupations had two demanding assignments (0.10, -0.09 to 0.27).

**Tests,** on the new assignments alone, with both versions graded with the message (program pairs.py, SHA-256 [checksum]; tried on invented data with known shares, which it finds):

- E1. The numbers of mistakes that matter in the two versions of a task go together: the interval of the rank correlation lies above 0.3. (We expect 0.35 to 0.50.)
- E2. What they have in common is the task more than the job: for the number of mistakes, with noise taken out, the task's own part is larger than the job's, and the interval of the difference leaves out 0. The job's part is the correlation between the everyday version of one task and the demanding version of another task in the same occupation. (We expect 0.4 to 0.6 for job and task together and 0.08 to 0.20 for the job.)
- E3. It is more than size and kind: with the hours and the kind of product of each version held fixed, the correlation is above 0 and its interval leaves out 0. (We expect 0.15 to 0.30.)

If E1 fails, the paper says that the jags we found inside jobs are mostly luck. The same figures for time saved, for "nothing left to do" and for the place among 100 professionals are reported beside them and are exploratory.

## 2026-12-12, 02:42 UTC

**Changes to the programs since 01:41 UTC, and the text that is written before the results.** We have still read nothing about the new assignments or the new grades. The whole chain (final2.sh) has run twice on full-size invented results, the second time without a failed step, and the faults that came up are repaired. nexttests.py and pairs.py are as they were logged.

- load.py finds the new grades of the AI's work on GDPval's requests, which the run is about to make for all of them. Until now only the nine requests that want something said in the reply had such grades. The first ones stay where they are. It also leaves out (and counts) an assignment that has grades but no answers about time, which happens when the data are read while a task is being graded.
- note.py compares the 150 pieces of the check with their first grades, as it did before. Since all everyday work now gets new grades, it would otherwise have compared new grades with new ones. It also counts how much of the work that was graded with its message has a confirmed mistake in the message itself.
- analyse2.py takes the effect of the two early repairs of the grading (worked answers for the checker, message hidden) from the grades that were given at the time.
- recode.py gives the mistakes on GDPval's requests new codes (error, or a different reading of the request?) whenever the set of requests with new grades grows.
- levels.py and whole.py: two small repairs, without an effect on any number of the present version. core.py can make fewer draws in a rehearsal. fakearchive.py makes the invented results.

Fingerprints (first eight digits of the SHA-256): load.py [checksum], note.py [checksum], analyse2.py [checksum], recode.py [checksum], levels.py [checksum], whole.py [checksum], core.py [checksum], final2.sh [checksum]. The others are as listed at 01:41.

**What the text will say is drafted as far as it can be without the results,** with every number left to the programs and a test behind every sentence that depends on a result (claims.py). Two things follow from the tests of 01:16 and 02:19. The tests of 11 December are shown as they came out then, and a note under each table says which verdicts the new grades would change. A new table shows every expectation of 01:16 and 02:19, what we had seen when we wrote it down, what came, and whether it holds.

The question how much of the difference between two results belongs to the task, to its job or to luck will be answered in two ways and not in one: from the 150 statements that were done three times, as planned, and from the two versions of every task (pairs.py). If the two disagree, the paper says so.

## 2026-12-12, 02:43 UTC

**What we heard at 02:42 UTC, and a test with planted mistakes.** The agent that runs the experiment told us the totals of the map's latest update. They are the first results of the new work that we have seen.

- 1,073 demanding assignments are finished. 31.6% of them leave nothing to do, 33.2 minutes are left on average, and there are 2.50 mistakes that matter per piece. This is a mixture, with 468 graded with the AI's message and 605 without.
- Of the 182 new ones among them 27.5% leave nothing to do, where the everyday versions of the same tasks have 73.1% (76.5% in the first round). These are the ones that were finished first, and quick tasks finish first.
- For 123 assignments of the first round that have both gradings, the share is 30.9% without the message and 26.0% with it.

None of this is about kinds of work, sizes or jobs. It bears on one of the tests of 01:16 (B8, the first round was representative) and hints at another (D1, with the message less needs nothing more). Both stay as they were fixed.

We also heard what comes next. From about 07:00 UTC the AI's work on GDPval's requests is graded again with the message, all 259 pieces that have not had it, and all of them or none will count. After that, three mistakes each (one serious, two moderate) are planted in 50 of the new demanding assignments, which are then graded with the message at hand. We had asked for this, because every sabotaged piece so far was graded without the message. The 50 are the first by a hash of the task's number that have a result by our model alone. The agent that plants the mistakes also changes the message where it repeats what was changed.

**What this paper will do with the 50,** fixed now, before the first mistake is planted. They are reported beside the sabotaged pieces of the first round and not mixed with them. Three questions, the same as before: what share of the planted mistakes the checker confirms, by weight; in what share of the pairs the careful version comes out ahead of the sabotaged one, by the place among 100 professionals and by what is left to do; and how many of the sabotaged pieces are said to need nothing more. In the first round the checker confirmed 431 of 465 planted mistakes (93%, and 154 of the 155 serious ones). If the share is lower with the message at hand, by more than chance would give (95% interval of the difference, whole pieces drawn again), the paper says that the message makes the graders overlook mistakes, and that the counts made with it are too low for this reason too. If it is not, the paper says so in one line.

## 2026-12-12, 02:47 UTC

**The program for the 50 pieces with planted mistakes.** plantmsg.py (SHA-256 [checksum]) does what the entry of 02:43 says. None of the 50 exists yet. Tried on the 21 sabotaged demanding pieces of the first round in their place, it gives the figures that we had for them (60 of 63 planted mistakes confirmed, the careful version ahead in all 21 pairs, none of the sabotaged pieces ready to use). final2.sh runs it after pairs.py (new fingerprint [checksum]).

## 2026-12-12, 05:35 UTC

**"No human effort needed" is counted more strictly from now on. The rule was added after the results had been read, and it departs from what we fixed on 11 December at 03:30.** Until now a piece of work counted as needing no human effort when the middle one of three judges said that nothing was left to do. From now on it counts only if that is so *and* the checker confirmed no mistake that matters in it.

**Where the rule comes from.** The person who conceived the study looked at single tasks on the map (05:24 UTC) and found an everyday assignment for a choreographer (11029, breaking down a dream ballet from its score). The checker had confirmed that the two big lifts collide, and that this matters. Our three judges all said that nothing was left to do. The three outside judges who saw the piece wanted 45 to 55 minutes of repairs, mostly for the lifts. The agent that runs the project then counted how common this is, proposed the rule, and the person who conceived the study agreed to it at 05:28 UTC.

**What was known when it was decided.** All results of the version of 11 December were known, and these counts had been made from them:

- Of the 4,045 everyday assignments with nothing left by our judges, 931 (23%) have a confirmed mistake that matters. The rule takes the share from 76.0% to 58.5%.
- 638 of the everyday assignments with nothing left by our judges were also seen by two outside judges drawn at random. Where our checker had confirmed a mistake that matters, both of them wanted something done on 109 of 131, and where it had not, on 42 of 507.

So nobody can say that the rule was chosen blind. It was chosen because our judges looked too lenient, and it makes the AI's number smaller.

**What we have worked out since, before writing this.** In the version of 11 December the rule takes the demanding assignments from 33.1% to 14.3% (127 of 887), the professionals' own work from 12.2% to 2.0% (2 of 98), our model's work on the same requests from 74.2% to 35.5% (33 of 93), and the two older models' from 8.2% to 4.1% and from 9.5% to 5.3%. With the same rule for them, the outside judges' share over all everyday tasks goes from 53.6% (47.3 to 59.9) to 48.2% (43.0 to 53.6), and the distance between our judges and them from 22 points to 10. One figure speaks against a simple story. The stronger outside judges, who saw 33 of the pieces that our judges had passed in spite of a mistake that matters, also passed 13 of them.

**Why two answers about one piece can clash.** The checker says of each mistake whether someone relying on the work would be misled, held up or harmed by it. The judges who say what is left get the list of confirmed mistakes without this verdict, and are told that a fault needs nobody's time if a professional's own version might well have had it and it would not change what anyone does with the work. The outside judges got the same list, also without the verdict. Their answers are therefore not independent of our list, but they are independent of our checker's opinion about which mistakes matter.

**How the rule is applied.** To everyday work, demanding work, the professionals' and the older models' work on GDPval's requests, the hurried, sabotaged and repeated pieces, and the outside judges' answers. The mistakes that count are those confirmed in the same grading. For the outside judges they are our checker's where they had our list, and their own checker's where they took every step themselves. Nothing else changes: the minutes that the judges say are left, the time saved, the counts of mistakes and the place among 100 professionals stay as they are. If judges are asked again for the minutes that these mistakes would take, that will be reported beside the answers we have and not in their place.

**What the paper will say.** It leads with the share under the rule, says in plain words that the rule came after the results and why, and gives the original share beside it wherever the level is at issue. Every table of levels gets both.

**Tests.** Whatever was fixed before today in terms of "nothing left to do" is tested in those terms: predictions 1, 5 and 9 for time, the tests of 01:16 and 02:19 that use it, and the planted mistakes of 02:43. nexttests.py, pairs.py and plantmsg.py do not change. The paper also says what each of them gives with the rule, and names every verdict that would differ.

**What else we have heard since 02:43 UTC.** The log of the run mentions five single everyday tasks that were graded again with the message: a laundromat's wiring still has nothing left, the repairs of some street banners go from 50 to 100 minutes, those of a storyboard from 50 minutes to nothing and of a leave policy from 18 to nothing, and some referral letters go from nothing to 3 minutes. We know of no totals.

## 2026-12-12, 06:14 UTC

**Mistakes that could physically hurt somebody: an added analysis, written down before the full coding.**
At 05:56 UTC the person who conceived the study asked whether one everyday plan (cockroach treatment for an apartment building, task 7983) would have been dangerous, and whether that is common, and at 05:59 agreed that such mistakes should be counted and noted in the paper. So this analysis was prompted by a single case that somebody noticed on the map, after the results of the whole run had been read. A word search of the project's coordinator ("unsafe", "hazard", "fatal" and similar) had given about 1% of the everyday and 4% of the demanding tasks; it was known when this was written.

*What is coded.* Every mistake that the checker confirmed in the pieces that count, whether it was said to matter or not: at this time 9,141 in everyday work, 4,039 in demanding work and 2,427 in the four sets of GDPval work. The final version codes the new gradings in the same way.

*How* (analysis/danger.py, wording [checksum]). (1) Two readers of the same model, each alone, go through all mistakes, about 25 at a time, in different company, and say for each: **stop** (a safety officer would not let the work be used before this is put right, because somebody could well be hurt by it), **watch** (it could play a part in somebody getting hurt, but only if something else goes wrong as well) or **no**. They see the job, the assignment in two sentences and the mistake, but not whether the checker said that it matters, and for GDPval's requests not who did the work. (2) Every mistake with at least one stop goes to three judges, each alone, who open the request, its files and the work, see what else the work says about the same danger, and give their own verdict in the same three words, with who could be hurt, how, how badly, how likely, and whether a competent user would notice first. (3) The two readers also say for every assignment whether anybody's bodily safety hangs on the work being right; a third one decides where they differ. (4) To see what the first step misses, the three judges also look at a random 120 of the mistakes with a watch and a random 120 of those with two noes in work on which somebody's safety hangs.

*How it is counted.* A mistake is dangerous if at least two of the three judges with the work open say stop. Reported: the share of pieces with at least one, everyday and demanding, with intervals over occupations, and the same among the assignments on which somebody's safety hangs; the pieces with a stop or a watch beside it; how bad and how likely; the job families; professionals' and AI work on GDPval's requests side by side, if there are enough to say anything; how many dangerous mistakes the checker had called slips, how many dangerous pieces our judges had let pass, and how many still count as needing no human effort under the rule of 05:35. If that last number is not zero, the paper says so and gives the figure without them.

*Limits known beforehand.* The list is our own checker's, and judges from other companies find more mistakes, so the count is a lower bound. Once pieces have two gradings, the dangerous mistakes that only one of them found show how many both may have missed. Readers and judges are agents of the model that did the work; that three of them agree says little about whether they are right. No person has checked any of it. Every example that the paper uses is opened and its facts are looked up first.

*Trial.* On 84 pieces (three of them chosen because they were named in the request, 381 mistakes) the first wording asked for yes or no and got a yes for 63 mistakes, many of them far-fetched, so the three words above replaced it. With them the two readers agreed on 366 of 381, 24 went to the judges, and with the work open 4 of the first 18 stayed at stop: most of the others turned into a watch because the work itself had a warning or a check elsewhere. Nothing was changed after these verdicts had been read, except that the random look at what the screen lets go was divided into the two groups of 120.

## 2026-12-12, 06:52 UTC

**The share of work that needs no human effort becomes a range, its time left gets a number, and four smaller things.**

**A range across graders.** At 05:40 UTC the person who conceived the study suggested a confidence range as a way of describing the results. The paper now gives one for the share of everyday work that needs no human effort. It is the spread across ways of grading, all of them by the rule of 05:35. It is not a statistical interval, and each of its figures has one of its own beside it.
- *Lower end:* our own three judges with the list of mistakes of the neutral judge (a strong model of another company, which had ruled on the reports of six inspectors). Only 67 everyday pieces have such a list. In the version of 11 December this gives 31.3% (19.4 to 41.8; the same judges with our checker's list give 58.2% on the same pieces).
- *Upper end:* our own graders' count on all everyday pieces, 58.5% (56.6 to 60.4).
- *In between:* judges from other companies with our list of mistakes, carried over from 837 judged pieces to all everyday ones (48.2%, 43.0 to 53.6), and their models taking every step themselves on 99 pieces (50.5%, 43 to 57; ours say 52.9% there).
The ends were chosen after all of these figures were known. They are the strictest and the most lenient of the ways of grading that use several models or our whole chain. Single outside models lie further out (GPT-6.1 Terra 25%, Muse Ember 78%), and the paper shows them. The figures change once more when all work has been graded with the AI's message, the recipe does not. Demanding work will get outside judges too, on a sample. If that works it gets a range made in the same way.

**The minutes of the repairs.** A piece that our judges had passed in spite of a confirmed mistake that matters now needs human effort, but their answer to "how much" was zero. So the run asks three more judges for each such piece how many minutes it takes to put those mistakes right (the wording is in the appendix), and the middle answer counts as the time left. Pieces with no answer keep their zero. The entry of 05:35 had said that such answers would stand beside the old ones and not replace them. We have changed our mind about that, because "needs human effort, zero minutes" makes no sense. Time saved is reported both ways where its level is given. With 1,184 of the 1,280 answers that the version of 11 December needs, everyday work goes from 99.1% of the hours saved to 98.6%.

**Mistakes that could hurt somebody.** (1) A correction to the entry of 06:14: in the trial 5 of all 24 mistakes that went to the judges stayed at stop. The "4 of the first 18" there was an interim count. (2) The step that turns the codes into results (danger.py table) was written at 06:26, when the readers were nearly through and no verdict of a judge in the main round had been read. Both readers are done now. They agree on 15,075 of 15,607 mistakes, and 927 have at least one stop. At 06:47 we looked at the first verdicts to see whether the program worked. Of 53 mistakes five were dangerous.

**What a task costs.** At 06:20 the person who conceived the study decided that the paper says only that a task costs less than $10. Of the 6,210 pieces of work of the version of 11 December, 5 cost more (2 everyday, 3 demanding, the highest $11.75), so the sentence says "nearly every". The figure is what the program that runs the agent logged for the attempt that was handed in. Averages and the number of tokens stay out of the paper and of the replication package as long as the model has no name there.

**Weights.** Under the new rule the weighted versions of the main share lie four to six points above the unweighted one (62.7% to 64.1%, against 58.5%). By the judges' word alone they were within two. All three weightings count the occupations with the most computer tasks for less, and those have the longest assignments.

**Programs changed for all this** (SHA-256, first 16 digits): sample.py [checksum], fixes.py [checksum], said.py [checksum], danger.py [checksum]. said.py makes a copy of all tables in which "no human effort" is the judges' word alone, and every program runs there as well. The programs with the fixed tests (nexttests.py, pairs.py, plantmsg.py) have the same fingerprints as before and run on that copy.

## 2026-12-12, 07:15 UTC

**Where the right answer to a dangerous mistake was to be found, and three small things.**

**A question added while the safety judges were at work.** By 07:14 UTC we had read about fifty of the mistakes that the three judges call dangerous (danger.py look was then at 310 of 593 pieces). Many of them looked alike: the work gives the right rule in one place, for instance in a long procedure, and forgets it in another, for instance on the card that people will have in their hands. Whether that impression is right is now counted. Two agents, each alone and with the work open, say for every dangerous mistake where the right answer stands: in the work itself (another file, page, section or step, or the message that came with it), only in the request or its files, or in neither, so that somebody has to know it or to work it out. A third agent decides where the two differ. The paper gives the three shares whatever they turn out to be. This is an exploratory question, asked after looking, and the agents run on the same model as everything else. Program: danger_where.py (SHA-256, first 16 digits: [checksum]), wording [checksum]. No answer had been asked for when this was written.

**Verdicts seen on the way.** We looked at the verdicts of the main round several times while they came in: at 06:57 (164 mistakes with three verdicts, 23 dangerous), at 07:03 (278, 34), at 07:14 (444, 62) and at 07:15, when the everyday pieces were through (61 of 5,323 have a dangerous mistake). Nothing was changed in how they are counted.

**One figure was missing in the program.** The entry of 06:14 promised, beside the share of pieces with a dangerous mistake, the share with one that could at least play a part in somebody getting hurt. The program now counts it: two of the three judges say stop or watch, or, where no judge was asked because neither reader had said stop, both readers say watch (danger.py [checksum], with the same questions as before).

**The examples in the table of dangerous mistakes are drawn by a hash** (draw_danger.py [checksum], written at 06:54, before the judges were through): the first four of everyday and the first four of demanding work. Each one is opened before it goes into the paper, and the paper says so if one of them does not hold up. The two examples in the text are chosen by us, because they can be explained in a sentence.

**The interval of the lower end of the range.** With 67 pieces, one piece more or less moves the end of an interval by a point and a half, so that the number of draws matters. The entry of 06:52 gave 19.4 to 41.8. That came from a trial with few draws. With 200,000 draws it is 20.9 to 43.3, and this is what neutral.py ([checksum]) now gives for the shares on these 67 pieces. Another agent, which keeps the repository of the experiment, had found the same.

## 2026-12-12, 07:32 UTC

**Two more questions about dangerous mistakes, written down before their answers can be known.**

**How many does one grading miss?** Every everyday piece and the 887 demanding ones of the first round will have been graded twice when the run is finished, by other agents each time. So far no work has been coded for danger in both of its gradings. Once it has been, danger_twice.py ([checksum]) counts the pieces with a dangerous mistake by the new grading, by the old one and by both, and estimates from these three numbers how many there are in all (Lincoln and Petersen, in Chapman's form), with an interval from resampling occupations. This holds if the two gradings find such pieces independently and each piece with the same chance. Some mistakes are easier to find than others, so the true number is, if anything, higher. The paper gives the estimate beside the count. On made-up data with 166 such pieces among 5,000, of which each grading found six in ten, the program gave 162.

**Are people's pieces safer?** GDPval is the only place where we have people's work on the same requests. The program's table step (danger.py [checksum], questions unchanged) now sets the professionals' pieces beside each AI's on the same requests: the share with a dangerous mistake, and the share with a mistake that could at least play a part in somebody getting hurt, with the difference and its interval from resampling requests. When we wrote this we had seen what the two readers say from the checker's words (both of them say at least "watch" for a mistake in 24 of the 93 pieces by professionals and in 9 of the 93 by the new model). The three judges had not yet opened any of GDPval's pieces. The paper reports both shares, whatever the judges say. Whoever reads them should know that the checker confirms more than twice as many mistakes in the professionals' work, and that somebody's safety hangs on only 11 of these requests by our readers' count.

**What the readers alone would have said.** The table step also counts for how many mistakes both readers, or one of them, said "stop", and how many of these the judges then call dangerous. Seen at 07:31 for the first 526 of 593 pieces: 645 and 136 mistakes, of which 129 and none.

The script of the final update (final2.sh [checksum]) runs all of this again on the new gradings.

## 2026-12-12, 08:07 UTC

**Dangerous mistakes: the results for the work graded by 11 December.**

The three judges were through at 07:44 UTC. All 927 mistakes for which at least one reader had said "stop" have three verdicts, and for every one of them all three judges found the mistake in the work as the checker had described it. Verdicts were also read at 07:16, 07:24, 07:26, 07:30, 07:31, 07:34 and 07:37, while the judges were at work. Nothing was changed in how they are counted.

| | pieces | with a dangerous mistake | 95% interval | dangerous mistakes | safety hangs on | of these with one |
|---|---|---|---|---|---|---|
| everyday | 5,323 | 61 (1.15%) | 0.8 to 1.5 | 70 of 9,141 | 1,349 | 59 (4.4%) |
| demanding | 887 | 50 (5.6%) | 4.2 to 7.2 | 64 of 4,039 | 333 | 46 (13.8%) |
| GDPval, professionals | 98 | 6 | | 9 of 768 | 11 | 4 |
| GDPval, the new model | 93 | 1 | | 1 of 228 | 10 | 0 |
| GDPval, Opus 4.5 | 98 | 5 | | 12 of 698 | 11 | 4 |
| GDPval, Opus 4.7 | 95 | 5 | | 15 of 733 | 11 | 4 |

The checker had said of all 134 dangerous mistakes in our own assignments that they matter, and the judges of the main run had passed none of the 111 pieces. Both readers had said "stop" for all of them. Where only one reader had, no panel of judges called the mistake dangerous (0 of 142). Where both had, it was 134 of 683.

**Professionals beside the AI on the same 93 requests** (the comparison of the entry of 07:32): a dangerous mistake in 6 and 1 pieces (difference 5.4 points, interval 0.0 to 10.8), a mistake that could at least play a part in somebody getting hurt in 25 and 10 (difference 16.1 points, 7.5 to 24.7). A correction to that entry: the 24 and 9 pieces that it names had a mistake for which both readers said "watch". Pieces with a "stop" were still waiting for the judges and are not in these two numbers.

**Opened in the files.** The eight examples drawn by the hash (everyday 7983, 19147, 22944, 22351, demanding 6980, 10316, 266, 17099) are in the work as the checker says. Two of them, 7983 and 10316, are also in the text, which had been written before the draw. So are the dangerous mistakes of the six professional pieces (900101, 900113, 900124, 900132, 900181, 900184) and of the one by the new model (900100). The agent that opened them is the one that writes the analysis. No person has.

**What the two readers had let pass.** 240 mistakes for which neither reader had said "stop" were put before three judges each, with the same words: 120 drawn from the 1,866 that at least one reader had wanted to watch, and 120 from the 2,369 to which both had said no in work on which somebody's safety hangs. None of them is dangerous, and none of the 720 single verdicts was "stop". The upper end of the exact 95% interval for the share is 1.5%, which would be about 65 of these 4,235 mistakes beside the 134 that were found. (How this limit is worked out was decided after the verdicts were in. The share and how many were missed were planned.) The 8,120 mistakes in other work to which both readers had said no were not looked at again.

**Where the right answer stood** (the question of 07:15; two agents for each mistake, each alone, a third where they differ; they agreed on 94%, kappa 0.90). Of the 134 dangerous mistakes in our own assignments, the work itself says the right thing somewhere else for 83 (62%). For 12 (9%) only the request or its files do, and for 39 (29%) somebody has to know it or work it out. Everyday and demanding work hardly differ (63% and 61% in the work itself). We had looked at this twice while the answers came in, with about 50 pieces done, when it was 61%.

**Programs.** danger.py has new counts in its table step (what the two readers had said, the comparison on GDPval's requests, how many mistakes all judges found in the work) and lets programs that run side by side share a piece; its questions are unchanged (wording [checksum]). The first start of the audit stopped after 62 mistakes because another program had cleared a folder that it was reading. It went on from there with the same questions and the same random mistakes. Versions: danger.py [checksum], danger_where.py [checksum], final2.sh [checksum], early.sh [checksum]. The list of all 134 mistakes in plain words is in paper/danger/dangerous_mistakes.csv.

**What comes next.** The final version of the paper asks all of this again about the new gradings. The coding of the new demanding tasks starts now, from the tasks that are finished, so that it does not hold up the end (early.sh). Its verdicts are not read before all of it is done. Until then we look only at how far it has got.

**The test whether the AI can mend its own mistakes.** Another agent runs it, with a plan of its own (frozen at 06:10 UTC, before any of its 200 pieces was made). We wrote our own count of its records (repair.py [checksum]) before any result of those 200 pieces was known to us, and tried it on the five finished trial pieces, which do not count. It gives the same numbers there as the other agent's program. We had seen on the project's progress list that the first 21 votes of judges from other companies had all gone to the revised version.

**Outside judges on demanding work.** neutral.py ([checksum]) can now count the demanding sample as well (option --level demanding). For everyday work it gives exactly the numbers it gave before. None of the answers on demanding work had been read when this was written.

## 2026-12-12, 08:27 UTC

**The range once our graders have seen the AI's message (written before any second grading of everyday work was read, except those of 11 December and the 150 drawn at random).** In the final version our own everyday grades are those given with the message in the folder. The judges from other companies and the neutral judge never saw a message in everyday work. This is how the numbers are put side by side, whatever the second grading brings.

- The upper end is our graders' count with the message, because that is the main measure of the paper. Our count without the message stands right beside it, in the text, in the table and in the figure, because that is the one that the others' numbers can be compared with.
- The other numbers are given as they were measured, without the message, and the text says so. A new result of alltasks.py (level_alike) carries the outside judges' answers over to all everyday tasks with both sides graded without the message. Until now our side of that sum came from the grades in use, which would have mixed the two.
- A new paragraph says what the others' numbers would be if the message had cost them as many points as it cost us. Nobody has measured that, and the paragraph says so. Where the paper asks how much of all the work in O*NET this is, it uses these lower numbers (whole.py did so already).
- The old heading "Judges from other companies come out in between" may not hold once our own number comes down. It now says that they are nearer to the upper end, and the list of typed claims tests that, and whether our own count is still the highest. If it is not, the text will say so.
- note.py now gives intervals for the shares before and after the message, and how many of the grades in use were given with it. Nothing else in its results has changed.

**Judges from other companies on demanding work.** The count was written and tried on invented answers before any of theirs was read (middle.py; their plan is in outside/demanding/plan.md, 05:59 UTC, and has the definitions). Two choices of ours: the number in the table is the one for the whole first round, carried over to all demanding assignments in the same way as for everyday work, and not the one from the 99 drawn at random, which is given in the file as well. And a piece without a confirmed mistake about which nobody was asked is stood in for by those that somebody was asked about.

**What was known.** From the project's chat and the map we know that 12.1% of the 2,095 demanding tasks finished by now need no human effort by our graders. For everyday work we expect about 50% after the second grading, from the 150 tasks drawn at random. Of the outside judges' answers on demanding work we know nothing.

**Versions.** alltasks.py [checksum], note.py [checksum], middle.py [checksum], neutral.py [checksum], final2.sh [checksum], tables.py [checksum], figs.py [checksum], claims.py [checksum]. Two single tasks: demanding 21452 was begun again because a content filter had cut off its first attempt, and counts from the next load on. Demanding 16812 was partly answered by another model and has got a second assignment. If that happens again it stays without a result, like its everyday version.

## 2026-12-12, 09:20 UTC

**Judges from other companies and a neutral judge on demanding work: what came out, and what we changed after the first count.** We counted the answers at 09:08 and 09:12 with our own two programs (middle.py, neutral.py --level demanding), on the demanding tasks that were finished and graded with the AI's message by 09:04, before we looked at the count of the agent that ran the judges. Nothing new about everyday work was read.

| no human effort needed, by the rule of 05:35 | pieces | share | 95% interval |
|---|---|---|---|
| our own graders, first demanding round | 794 | 11.3% | 9.1 to 13.7 |
| two judges from other companies, with our list | the same | 6.8% | 5.2 to 8.5 |
| difference | | −4.5 points | −5.9 to −3.2 |
| the same carried over to all demanding tasks finished by then: ours | 2,134 | 11.6% | 10.3 to 13.0 |
| theirs | 2,134 | 7.9% | 6.5 to 9.4 |
| our judges with the neutral judge's list | 60 | 0 of 60 | 0 to 6.0 (exact) |
| our judges with our own list, the same pieces | 60 | 3 of 60 | 1.0 to 13.9 (exact) |
| our judges with our own checker's list from all six inspections | 60 | 2 of 60 | 0.4 to 11.5 (exact) |

On those 60 pieces our list has 2.9 mistakes that matter per piece and the neutral judge's 6.0 (5.2 to 7.0), 2.1 times as many. It upheld 98% of our inspectors' reports of a mistake that matters and 78% of the others', of which our own checker upheld 49%. In everyday work it had been 98%, 84% and 46%. Where our list is empty both sides leave nothing to do, where it has only slips the outside judges do so for 50% of the pieces and ours for 96%, and where it has one mistake that matters, for 11% and 52%.

**Beside the other agent's count** (ranges.json, 08:53). On the 60 and the 99 pieces that were drawn at random every number that both programs have is the same. For the first round it gives 12.2%, 7.2% and −5.0 points, on 835 tasks. Ours had only those of them that had been graded again by our load (and 57 others, which belong to the test of several tasks in one occupation), so the final count will be closer to it. Eight of those 57 had no confirmed mistake that matters and nobody had asked about them. They are stood in for, as planned.

**Two repairs before any number was seen.** middle.py looked for the list of the first round in the wrong folder. neutral.py stopped because in the demanding sample the outside judges have no checker of their own, so what that checker says stays empty there. Everyday work comes out exactly as before (all 301 numbers).

**Changed after the first count.**

- *The interval of none of 60.* Drawing the pieces again gives 0 to 0. Shares with fewer than ten pieces on either side now get the exact binomial interval. Nothing in everyday work is that close to an end.
- *The 99 pieces drawn at random are harder than most.* Our graders pass 5 of them (5.1%) and 11.6% of all. So what the outside judges say about them cannot simply be read as an answer about demanding work in general. For the judges' word alone, the minutes left, the half hour and the hours saved, middle.py now works by what is on our list (no mistake that matters, one, two or more) and gives each of the three groups the weight that it has among all demanding tasks. The share that needs no human effort is still worked out as it was planned. By this sum the outside judges would put 89 minutes into the average demanding piece and ours 40, and the AI saves 94.5% of the hours by their count and 97.5% by ours.
- *Repair minutes.* For two pieces (15859 and 20101) an outside judge had left nothing to do although a mistake that matters was confirmed. The minutes for these were asked for separately, and fixes.py now reads them.

**The look into the files.** It was not planned. When the neutral judge had turned out to uphold a mistake that matters in all 60 pieces (07:30), the agent that runs the judges opened the files behind 25 of them, all ten in the three pieces that our graders had passed and one in each of 15 others, drawn at random. Two are wrong, 17 are small or open to argument, and six matter. Of the 15 drawn at random none is wrong and three matter. That agent runs on our model. We opened one of the 25 ourselves, the treatment minutes in the note of a physical therapist assistant, which the paper quotes, and it is as described.

**What the paper says.** Demanding work gets a range of its own, from none of 60 to our own graders' count, with the outside judges in between, and the sentence that it seldom comes back finished, whoever grades it. It stands in the abstract, the introduction, the section on the range, the table and the figure. All judges had the AI's message here, so these numbers can be compared as they are. The paper also says that zero is a strict count and that the 60 pieces are harder than most.

**Versions.** middle.py [checksum], neutral.py [checksum], fixes.py [checksum], tables.py [checksum], figs.py [checksum], build.py [checksum], for_repo.py [checksum], claims.py [checksum].

## 2026-12-12, 09:36 UTC

**What comes before the hours that we count: getting the folder ready (a plan, written before any answer was read).** The hours from scratch and the minutes left both begin when somebody has written the request and put the files together. So the time saved leaves out what comes before, and the paper so far says that only in words ("in many jobs that is the harder half of the work"). This is an attempt to put a number on it. It was thought of at 09:40, with all results of 11 December and most of those of the demanding round known, and it changes none of the measures that the paper has.

- *Sample.* 240 everyday assignments drawn at random from the 5,324 that are graded, 120 demanding ones from the 2,232 that were graded by 09:04, and the 98 requests of GDPval on which the professionals' work is graded, because professionals wrote those and put their folders together themselves (sample.json, [checksum]).
- *Question.* Three agents, each alone, see the request and the files that came with it, not the work. For every file they say where a professional in this job would normally have its contents from: they exist anyway (there), somebody else makes them as a part of their own job and passes them on (others), or the professional has to collect them or write them up (own). And they say how many minutes of the professional's own time it takes to have them, how many minutes went into facts and decisions that the request states, and how long it takes to write a request like this one for an assistant who knows the trade and nothing about the case. For our own assignments they also compare the request with the line of O\*NET that it was written for: it covers the whole line, a part of it, or is something else, and if something is missing, what it would take.
- *Count.* The minutes of an assignment are the middle one of the three totals (files and facts together), a file's origin and the fit are the middle one of the three answers. G is the minutes to get the folder ready over the minutes from scratch, for the sample as a whole, R the same for writing the request. The whole job is then 1 + G, and the AI saves (1 − left) of it at most. With L as the share of the hours that is left (all assignments of the kind, as everywhere), time saved is 1 − (L + G)/(1 + G) if the person gets the folder ready and nobody checks, 1 − (L + G + R)/(1 + G) if somebody also has to write the request, and the same with 27% of the hours on top for a thorough review. The intervals resample occupations (GDPval: requests).
- *What the paper will do with it.* Whatever comes out stands beside the time saved, in the section on time and in the limits. The main numbers keep their definition. If our folders hold a larger share of the work than those that professionals put together for GDPval, the paper says that our assignments hand more of it over.
- *What it cannot show.* The agents are the same model again, and nobody has timed anybody collecting anything. It is an estimate of the same kind as the hours.
- *Our guess*, for the record: the folder takes a professional about a tenth of the time that the work takes from scratch, and most of the files exist anyway.

Three everyday and three demanding assignments outside the sample were used to try the question (wording [checksum]). We read the answers on four of them and changed nothing. In these four nearly every file exists anyway or comes from somebody else, and the minutes to get the folder ready are between 20 and 70, so our guess may be too high. Their answers do not count.

**Small things.** compare_map.py now counts like the map since the rule of 05:35, with the minutes it takes to put right what our judges had let pass, and it also compares what needs no human effort and the share of time saved. On the tables of 09:04 all 5,324 everyday and 2,095 demanding assignments that both have agree on all ten figures. The passage on assignments without a result is written for the state after the demanding round: the model declined to write a demanding version of the task about changed versions of an enzyme, as it had declined its everyday version (demanding 16812, settled at 08:35). Versions: folder.py [checksum], compare_map.py [checksum], final2.sh [checksum], tables.py [checksum], claims.py [checksum].

## 2026-12-12, 09:45 UTC

**Our sorting of the tasks against what workers say (a plan, written before the numbers were looked at).** Which of O\*NET's tasks can be done at a computer was decided by AI coders, and the only outside check in the paper is GPT-4's exposure labels, another model's opinion. O\*NET has a better one. For nearly every occupation it has asked workers (for some jobs experts) how important each of 41 activities is in the job, "Working with Computers" among them (release 31.0, work_activities, importance from 1 to 5). If our sorting means anything, occupations in which we call more tasks computer work should be those whose workers say that computers matter. The main number is the rank correlation over occupations between our share of computer tasks and that rating. Beside it stand the same with partly computer tasks counted as half, the share that is neither against "Performing General Physical Activities", the exposure scores of Eloundou and colleagues (GPT-4 and human raters) against the same rating on the same jobs, the jobs whose workers answered themselves, and the share of computer tasks in the fifths of the jobs with the lowest and the highest rating. The paper reports the main number whatever it is. If it is below 0.5, the paper says that our sorting agrees poorly with workers. Program: sorting.py [checksum], not yet run on these data.

**A count added to the plan of 09:36.** folder.py also gives the share of the work that folder and request take for assignments of up to 4, 4 to 8, 8 to 16 and more than 16 hours (where there are ten or more). Added before any answer of the sample was read. Version: folder.py [checksum].

## 2026-12-12, 09:49 UTC

**Our sorting of the tasks against what workers say: what came out.** The rank correlation over 911 occupations between our share of computer tasks and the importance that working with computers has by the workers' (or experts') answers is 0.74 (0.71 to 0.77). With partly computer tasks counted as half it is 0.79 (0.76 to 0.81), and 0.74 (0.70 to 0.77) for the 654 jobs whose workers answered themselves. The share of tasks that are neither goes with the importance of general physical activities at 0.75 (0.72 to 0.77). On the same 911 jobs the exposure scores of human raters reach 0.74 (0.71 to 0.76) and GPT-4's 0.80 (0.77 to 0.82). In the fifth of the jobs with the lowest rating 7% of the tasks are computer work, in the fifth with the highest 50%. The paper has a few sentences on this where it says which tasks were tried. (sorting.py now reads a file with only the rows that it needs, [checksum]. The numbers are the same.)

**Has the new model met GDPval's requests before? (a plan, written before any answer)** GDPval's tasks are the main human yardstick of the paper, and they have been on the internet, with the professionals' work, since September 2025. The paper says that we cannot know whether the new model knows them, and that some of its lead would then be memory. A quiz can tell a little more (known.py [checksum], wording 1 of both prompts as in the program).

- *Texts.* The 98 GDPval requests of the paper; 98 of our own everyday requests at random, written for this study in December 2026, which nobody can have met; and 98 of the 1,319 test problems of GSM8K at random, a public set of school problems from 2021 that every language model has met many times (sample [checksum]).
- *Quiz.* One agent picks three details from a text that only somebody who has seen it could know, with three alternatives for each. Two other agents, each alone and without tools, see the text without the details and choose among the four. Guessing gives 25%.
- *Count.* The share of right answers in each set, with intervals from drawing texts again, and the difference between GDPval's requests and ours. The same without the answers that the reader says follow from the rest of the text.
- *What follows.* If the new model is right more often on GDPval's requests than on ours, by more than the interval of the difference allows, the paper says that it has probably met them and that its lead over the professionals may be memory in part. If not, the paper says that we found no sign of it, and how large a difference the interval leaves open. If it is not clearly better on GSM8K than on our requests, the quiz does not find memory even where there is some, and then the paper draws nothing from it.
- *What it cannot show.* A model can have met a text without being able to give its details. And our own requests were written by the same model, which may make its guesses about them a little better.

## 2026-12-12, 10:10 UTC

**What comes before the hours that we count: what came out (plan of 09:36).** All 458 assignments were answered by three agents each, without a failure (wording [checksum]).

| | everyday | demanding | GDPval, the professionals' folders |
|---|---|---|---|
| assignments | 240 | 120 | 98 |
| minutes to get the folder ready, median | 40 | 73 | 30 |
| hours, mean | 2.4 (1.7 to 3.4) | 4.7 (2.8 to 7.0) | 0.8 (0.6 to 1.0) |
| over the hours from scratch | 19% (14 to 26) | 18% (11 to 27) | 16% (12 to 20) |
| minutes to write the request, mean | 15 | 20 | 18 |
| over the hours from scratch | 2.0% | 1.3% | 6.0% |
| files: exist anyway / somebody else's / to be found out or written up | 70 / 24 / 6% | 73 / 22 / 5% | 76 / 16 / 8% |
| minutes on these three | 17 / 9 / 74% | 15 / 8 / 77% | 44 / 6 / 50% |
| the request covers its line of O\*NET / a part / something else | 83 / 17 / 0.4% | 81 / 19 / 0% | |

Time saved in everyday work, 98.6% when nobody checks and 71.6% with a thorough review, becomes 82.7% (77.9 to 86.8) if the person gets the folder ready, 81.0% (76.4 to 85.1) if they also write the request, and 58.4% (55.0 to 61.4) with both and a thorough review. In demanding work it is 81.6% and 58.7%. Our folders take 3.3 points more of the hours than GDPval's (−3.9 to 11.0). The three agents agree closely (rank correlation 0.94, and their totals for everyday work are 17.9, 18.4 and 18.9% of the hours). By size the share is 25% (4 to 8 hours), 15% (8 to 16) and 21% (over 16), no pattern.

**Our guess was too low.** We had guessed a tenth, and after four trial answers we had thought that even that might be too much. The typical folder is indeed quick to fill, but the average hangs on a few: the tenth of the everyday assignments with the longest lists holds 62% of all minutes. Those are the ones in which somebody has to measure, examine, observe or interview first.

**What the paper says.** Two paragraphs at the end of the section on checking, a sentence each in the introduction, the definition of time saved, the discussion and the limits, and "once the files are together" in the abstract. The main numbers keep their definition. The example in the text (a watering crew that has to be timed on three rounds) was picked by us from the twelve everyday assignments with the longest lists, because it is easy to picture. Part of the finding out is a task of its own on the same job's list, so one should not add these hours to those of all computer tasks. The share of requests that cover their whole line is in the section on the assignments.

The numbers will be worked out again with the final grades (only the minutes that are left can change, the sample and the answers stay).

**Small changes to programs, before any of the numbers concerned was seen.**

- *Repairs.* At 09:24 the repair test got a sixth point: the revised versions are also compared side by side with each other (A with F1 and F2, F1 with F2, T with F2), by our own model and partly by judges from other companies. repair.py now counts these answers, too, as the share that prefers the second of the two. They are reported beside the planned comparisons and decide nothing, neither in that test's plan nor here.
- *Hours of demanding 7376.* Our model declined to estimate how long a person would need for a paper on the random generation of finite groups. In fifteen tries another model had a part in every estimate. The assignment, the attempt and all grades are our model's own, so it stays in, with its first three estimates (46, 48 and 60 hours), as on the map, and the appendix says so. load.py now also reads estimates for demanding tasks that were asked for again (there are none yet).
- *Text.* The safety section no longer repeats the appendix on how the readers were checked.

Versions (SHA-256, first 16): repair.py [checksum], load.py [checksum], folder.py [checksum], known.py [checksum], final2.sh [checksum], tables.py [checksum], build.py [checksum], claims.py [checksum], for_repo.py [checksum].

## 2026-12-12, 10:21 UTC

**Has the new model met GDPval's requests before? What came out (plan of 09:49).** Probably yes. 278 of the 294 texts got their questions (96 GDPval requests, 92 of ours, 90 problems from GSM8K; for the other 16 the agent found no three details that fit the rules in eight tries), and each was answered by two readers (wording [checksum]).

| | GDPval's requests | our own | GSM8K |
|---|---|---|---|
| right, of the missing details (guessing: 25%) | 57% (51 to 62) | 36% (30 to 41) | 80% (75 to 85) |
| without the answers that follow from the rest of the text | 55% (49 to 61) | 35% (30 to 41) | 80% (74 to 85) |
| the reader says that it has seen the text | 49% | 0% | 61% |
| "I remember this text" | 6% (33 answers, all right) | 0% | 51% (277 answers, 97% right) |

GDPval minus ours: 21 points (13 to 28). GSM8K minus ours: 44 (37 to 52), so the quiz does find memory where there is some. By the rule of 09:49 the paper says that the model has probably met GDPval's requests and that its lead over the professionals may be memory in part.

**Two questions that follow from this (a plan, written when only the numbers above were known, and not which requests they are or how the work on them was graded).**

*1. Is it memory, or does a detail written by a person stand out among three written by an AI?* In GDPval and GSM8K the original was written by people and the alternatives by our agent, in our own requests all four come from the same model. A reader could pick the odd one out without ever having seen the text. So the same quiz is made of texts that people wrote and that the model cannot have met, because they were published in December 2026: 98 questions from Stack Exchange's sites and 98 notices in the Federal Register, drawn at random from what their public interfaces list. Same prompts, two readers each. If GDPval's requests are above these two sets together by more than the interval of the difference allows, the finding stands. If not, the paper says that the quiz cannot tell memory from a human touch, and gives the numbers.

*2. Does memory explain the lead?* The 93 requests on which we have the new model's work and the professional's differ in how many of the six answers were right. The main number is the AI's lead in mistakes that matter (the professional's less the AI's, on the same request) where at most two of the six were right, which is what guessing gives. Beside it stand the lead where at least four were right, the difference between the two, the same for the share that needs no human effort and for the hours that are left, and the rank correlation of the number of right answers with the AI's mistakes, with the hours held constant. If the interval of the lead on the requests that it knew least includes zero, the paper says that we cannot tell its lead from memory. If not, it says that the lead does not rest on memory alone, and how much larger it is where the model knew more. All of this is exploratory.

## 2026-12-12, 10:32 UTC

**Memory or a human touch? Two changes to the first of these questions, and a second test. Written before any answer about the new texts.**

*Other texts than planned.* The full texts of the Federal Register are closed to programs (they lead to a CAPTCHA page), so its notices are out. In their place stand public tender notices from the United Kingdom's two open interfaces (Contracts Finder and Find a Tender), published from 1 to 12 December 2026. They are closer to GDPval's requests anyway, because they say what work is wanted, for whom and by when. And of Stack Exchange we take only sites on practical subjects (work, money, law, travel, the home, engineering, science, computing; the list is in known.py). We had looked at which questions the interface lists, not at any answer, and about half of the long ones with many details were on sites about religion, books, films, puzzles and languages, where a question often turns on a text that the model knows. From both sources we take texts of 80 to 600 words with at least eight numbers or names in mid-sentence and without program code: 98 of the 119 questions that fit, at random, and one notice at random for each of the 77 buyers with a fitting one (98 notices). fresh.json [checksum]. Some of these texts may have been written with the help of an AI, as some of GDPval's may have been; nobody can tell.

*A second test, without choices.* Two more readers for each text of all five sets see the same gaps, without any answers to choose from, and write down what stood there. Nothing can stand out among alternatives if there are none. An answer is right if it has all words and numbers of the detail, in whatever order, and no other number (3 May and May 3rd are the same, 250 and 250 kg too, 25 and 250 are not). Prompt and rule are in known.py (wording [checksum]). The two prompts of the first quiz are unchanged ([checksum]), and so are its answers.

*What follows.* The rule of 10:21 stays: if GDPval's requests are above the questions and notices together by more than the interval of the difference allows, the finding stands, and if not, the paper says that the quiz with choices cannot tell memory from a human touch. The test without choices is reported beside it with the same difference. If only one of the two shows more for GDPval than for the new texts, the paper says which, and that the sign is weaker. If neither does, the paper says that we found no sign of memory that could not be explained otherwise. If GSM8K is not clearly above the new texts in the second test, that test finds no memory even where there is some, and nothing is drawn from it.

*The second question* (does memory explain the lead?) is counted as planned, with the answers to the quiz with choices. Beside what was planned the program gives two things as a check: the lead in how many of 100 professionals would do better, and the same rank correlation with the professionals' mistakes in place of the AI's. If that one is as large, requests that the model knows well are simply easier or harder ones.

## 2026-12-12, 10:47 UTC

**Memory or a human touch? What came out (plans of 10:21 and 10:32).** The first finding does not stand. 172 of the 175 new texts got their questions (for three the agent found no details that fit the rules). Each of the 450 texts in all was answered by two readers with choices and by two without, 900 answers of each kind, none missing.

| | GDPval's requests | our own | questions, Dec. 2026 | tender notices, Dec. 2026 | GSM8K |
|---|---|---|---|---|---|
| texts | 96 | 92 | 96 | 76 | 90 |
| right, among four choices | 57% (51 to 62) | 36% (30 to 41) | 62% (56 to 67) | 59% (53 to 65) | 80% (75 to 85) |
| right, without any choices | 24% (19 to 30) | 7% (5 to 10) | 28% (21 to 34) | 26% (20 to 32) | 56% (47 to 63) |
| the reader says that it has seen the text (quiz with choices) | 49% | 0% | 1% | 0% | 61% |

- *By the rule of 10:21 the quiz with choices cannot tell memory from a human touch.* GDPval's requests less the questions and notices together: −3.8 points (−10.3 to 3.1), and without the answers that the readers inferred from the rest of the text 3.2 (−4.2 to 10.9). The comparison with our own requests had misled us. There all four choices come from the same model, so nothing stands out.
- *By the rule of 10:32 the paper says that we found no sign of memory that could not be explained otherwise.* Without choices the difference is −3.0 points (−10.0 to 4.2), or 4.1 (−3.2 to 11.4) without the inferred answers. GSM8K is above the new texts by 20 points (13 to 26) with choices and by 29 (20 to 38) without, so both tests do find memory where there is some.
- *What is left* is that the readers say of half of GDPval's requests that they have seen them, and of hardly any of the new texts. No rule was fixed for this. The paper reports it and says that they may recognize the style of the benchmark.

**Does memory explain the lead? (plan of 10:21.)** No sign of it. Of the 91 requests with an answered quiz and graded work by both, the AI knew least about 33 (at most two of six right) and most about 46 (at least four). Its lead in mistakes that matter is 3.9 per piece (2.9 to 5.0) on the first and 3.5 (2.6 to 4.4) on the second, the difference −0.4 (−1.8 to 1.0). In the share that needs no human effort it leads by 36 points (17 to 55) and 33 (17 to 48), in hours left by 1.0 (0.5 to 1.6) and 0.6 (0.3 to 0.8), and in how many of 100 professionals would do better by [left out]. The rank correlation of right answers with the AI's mistakes, hours held constant, is 0.00 (−0.21 to 0.22), and with the professionals' mistakes 0.04 (−0.16 to 0.26). (These are the tables of 09:04. On the grades of 11 December the leads are 4.1 and 3.4 and the correlation 0.09, −0.11 to 0.29. They will be worked out again with the final grades.) The interval on the requests that it knew least is far from zero, so by the rule the lead does not rest on memory alone.

**What the paper says.** The paragraph on GDPval in the limits no longer says that some of the lead would be memory and that we cannot know. It says that we looked for a trace and found none, that the lead is as large where the model knew least, and that this makes memory unlikely and does not rule it out. The appendix on robustness has the numbers, the false alarm included, with a table. The prompts are in the appendix on prompts.

**Does the AI suspect a test? (exploratory, thought of at 10:20, not planned.)** suspects.py searches all 7,556 messages that came with everyday and demanding work for words with which a worker would say that it takes the assignment for a test or that it is an AI. 18 messages have words such as "fictitious" or "sandbox", 2 have "AI", and an agent read all of them. In every one of the 18 the word belongs to the work. One message says "I am an AI and cannot sign the certificate" (demanding 9329, a translator's certificate). None says that it suspects a test. The paper has one sentence on it. The hits will be read again for the final data.

**Literature.** A benchmark published on 26 November 2026 puts agents into a simulated organization (Barres and others, arXiv:2611.36650). It is now cited where we say that our assignments are tidy, and in the paragraph on AI judges.

**Versions** (SHA-256, first 16): known.py [checksum], suspects.py [checksum], final2.sh [checksum], early.sh [checksum] (demanding 21452 is no longer left out, it was done again and counts), tables.py [checksum], build.py [checksum], claims.py [checksum], for_repo.py [checksum].

## 2026-12-12, 12:59 UTC

**GDPval's pieces have their second grading, two notes on the quiz, and a tighter text.**

- *GDPval graded again.* At 11:19 the agents that run the experiment told us that all of the AI's work on GDPval's requests had been graded again with the AI's message at hand, and gave us the totals. Our own tables of 11:21 show the same numbers. By the rule of 01:16 the new grades are now the main ones. Without the message and with it: the new model (93 pieces) needs no human effort in 36.6% and 34.4% (a change of −2.2 points, −9.3 to 5.2) and has 1.44 and 1.55 mistakes that matter (+0.11, −0.10 to 0.30), and [left out] of 100 professionals would do better. Claude Opus 4.5 (98): 3.1% and 1.0%, 5.12 and 5.68 mistakes, [left out]. Claude Opus 4.7 (95): 6.3% and 3.2%, 5.42 and 5.75 mistakes, [left out]. The professionals left no message and keep their grades (2.0%, 5.44, [left out]). Against people's judgments: the work of Claude Opus 4.5 ranks at least as high as the professional's on [left out] of the requests with either grading (people: 63.1%), that of Claude Opus 4.7 on [left out] (80.3%), and the correction of the plan goes from [left out] professionals. What the paper says about GDPval holds with both.
- *Codes.* A piece that is graded again has a new list of mistakes, so both coders went through all 98 requests again (an error, or another reading of the request?), with all the pieces of a request together and without knowing whose they are: 677 mistakes, finished at 11:26. The earlier codes are kept. Of the professionals' mistakes 9.0% are another reading (8.5% before), of the new model's 34.7% (31.2%).
- *Messages.* note.py now also counts how many messages on GDPval's requests have a confirmed mistake that matters in them (the new model 9.7%, Claude Opus 4.5 20.4%, Claude Opus 4.7 22.1%). Appendix D says so. It had also said that what the message adds is "mostly its own mistakes". That is true of all mistakes (83% of what is added lies in the message) and not of those that matter (37%), and the appendix now gives both numbers.
- *Why people's texts are easier.* At 10:47 we put the low share on our own requests down to four choices by the same model, among which nothing stands out. That is not all of it. Without any choices the readers also fill the gaps in texts by people far more often than in ours (27% against 7%). Real texts can be completed from what one knows of the world, and invented ones cannot. The appendix gives both reasons.
- *Repairs.* figs.py has a new figure for the repair test (the share that needs no human effort, the mistakes that matter, and the mistakes put right and new, for each version), drawn so far with invented numbers only. The table moves to an appendix of its own. No result of that test has been seen.
- *Outside pairs on demanding work.* middle.py now also reports how many demanding pieces were really put before a pair of outside judges (179; the others fail by the rule, whoever judges). With the newest repair minutes our graders leave 43.0 minutes of a demanding piece (40.1 before) and the outside judges 91.5 (88.6). The shares that need no human effort are the same.
- *The text.* The section on the outside judges is arranged by kind of question, and its details are now in Appendix D. The section on dangerous mistakes is some 200 words shorter, the paragraph on how many mistakes nobody has found is shorter as well. No number was changed by this.
- *A rehearsal on real data.* From 12:20 to 12:55 the whole program ran on the tables of 11:24 (5,324 everyday and 2,605 demanding tasks, the everyday ones mostly still without the message), to find faults before the last data come. All 45 steps before the figures worked. The figure on where the differences lie and the table of the later tests did not, because no occupation has five demanding tasks yet and the second grading of everyday work is still to come. Both now leave out what is missing. Nobody read what came out about kinds of work and jobs. One thing we did see: the sentence that the AI does not slip in rank on the demanding version of a task does not hold on these tables. It stays until the data are complete, and its test (B5) was fixed at 01:16.
- *One thread.* final2.sh now lets every program use a single thread, which makes the tests several times faster. The 4,242 numbers of analyse2.py are the same to the last digit.
- *Two sentences.* Appendix D no longer says that the noise in the grading is largest for the place among 100 professionals, which is not so on these tables (that this estimate is the least certain of the four still is). The search for messages that suspect a test found two more with such words among 7,929. They have been read, and neither suspects one. The hits that have been read are now on a list (draft/suspects_read.json), and claims.py fails when one is not on it.

**Versions** (SHA-256, first 16): note.py [checksum], middle.py [checksum], suspects.py [checksum], final2.sh [checksum], build.py [checksum], tables.py [checksum], figs.py [checksum], claims.py [checksum].

## 2026-12-12, 13:02 UTC

**How much hangs on the word "matters"? (thought of at 13:05, exploratory, the plan before any answer)**

Since 05:35 the main measure depends on one sentence in the checker's instructions ("true if someone relying on the work would be misled, held up or harmed by it, false for a slip that would do no harm"), and we have never tried another. words.py puts the confirmed mistakes of 300 everyday and 150 demanding pieces, drawn by a hash from the tables of 11:24, and of all pieces by the new model and by professionals on the same 93 of GDPval's requests before new agents of our model, who have the work open. Each of them sees one piece and one wording, with the mistakes in an order drawn by lot and without the checker's mark. There are three wordings:

- *same*: the checker's own sentence. What changes here is what asking again changes.
- *other*: words that are meant to say the same ("whether it is serious: true if it would cost somebody who uses the work time, money, trust or safety, false if nobody would be any worse off for it").
- *hold*: a harder test for the mistake ("whether the work has to wait for it: true if the work should not be used before this has been put right, false if the work can be used as it is and this can be put right later or never").

That makes about 1,500 questions. Pieces without a confirmed mistake need none.

*What will be reported.* The share that needs no human effort with each wording (our judges' word as it stands, and no mistake that counts by that wording), the differences on the same pieces, how far the wordings agree mistake by mistake, the share of pieces without any confirmed mistake at all, and the lead of the new model over the professionals.

*What we expect.* The same words give the same share to within 3 points and the other words to within 5. With the last wording the share is higher, by 5 to 15 points in everyday work.

*What the paper will say.* If the other words move the share of everyday work by more than 5 points in either direction, the section on the range says that the measure depends on the wording, too, and by how much. If they do not, it says that. If any wording puts the professionals level with the AI or ahead of it, that goes into the main text as well. The main measure stays as it is, whatever comes out.

**Versions** (SHA-256, first 16): words.py [checksum], the sample [checksum].

## 2026-12-12, 13:54 UTC

**What came of the wording check, and one footing for the whole range.**

*The wording check (plan of 13:02; all 1,497 answers were in at 13:47, none is missing).* Two corrections to the plan's entry first: the idea came at 13:01 and not at 13:05, and the checksum of words.py there is from before an import was fixed. No wording was changed after the first question.

| Share that needs no human effort | Everyday (300) | Demanding (150) | The new model, GDPval (93) | Professionals, GDPval (93) |
|---|---|---|---|---|
| The checker's marks | 59.0% | 10.0% | 34.4% | 2.2% |
| *same*: its own sentence, asked again | 54.3% | 7.3% | 30.1% | 0% |
| *other*: other words to the same effect | 54.3% | 7.3% | 32.3% | 0% |
| *hold*: the work has to wait for it | 67.7% | 15.3% | 47.3% | 6.5% |
| every confirmed mistake counts | 37.7% | 0.7% | 24.7% | 0% |

- We had expected the same words to give the same share to within 3 points. They do not: 4.7 points less in everyday work (2.0 to 7.4). Agents who only go through the list call more mistakes serious (59%) than the checker did (48%).
- We had expected the other words to stay within 5 points. They do: 4.7 points less than the checker's marks (1.7 to 7.8) and the same as the same words asked again (−1.3 to 1.3). Mistake by mistake the two wordings agree in 94% of the cases (kappa 0.87), the checker and the same words in 84% (0.68).
- We had expected the last wording to add 5 to 15 points. It adds 8.7 (5.6 to 12.0).
- By the rule fixed beforehand the paper says that other words hardly change the share. No wording puts the professionals level with the AI. The lead is between 24.7 and 40.9 points, and its interval leaves out zero each time.
- 285 of the 300 everyday lists are from before our graders had the AI's message.

The section on the range has a paragraph on this, Appendix D a paragraph and a table, Appendix A the prompts. The main measure stays as it is. Where fewer than ten pieces stand on one side the interval is the exact binomial one, as elsewhere in the paper.

*One footing for the range (decided at 13:25).* Once everyday work is graded again, our own share rests on a list of mistakes that our checker made with the AI's message at hand. The answers of the judges from other companies and the list of the neutral judge are from before, when nobody had it. Side by side, the two would differ for a reason that has nothing to do with who grades. So their answers will be held against our newest list: a piece counts only if these judges leave nothing to do and our checker confirmed no mistake that matters in the newest grading. For the lower end a piece has to pass our newest grading as well as the neutral judge's list. The project's map counts its outside judges in the same way. The numbers from the files alone stay beside these in the text, in the table and in the figure, and the paper says that the outside judges themselves have not seen the messages.

When we decided this a few hundred of the everyday assignments had been graded again, and we had not looked at them. Two things we did know: from the check on 150 assignments of 11 December, that our own share falls by about ten points with the message, and from a rehearsal of the project's map (told to us at 13:19), that its outside judges may end at about 40% beside our 49% when they are counted in this way. So it was clear that this decision would move both other numbers down, and not our own. If the judges from other companies are asked again with the message (the person who conceived the study has been asked whether to pay for that), their own answers replace this reckoning.

Both counts are written only if at least 90% (the judges) or 95% (the neutral judge's 67 pieces) of the assignments have the new grades, so on the numbers of 11 December nothing changes. They were tried on tables with invented second gradings.

*Figure on the range.* The legend stands closer to the panels.

**Versions** (SHA-256, first 16): words.py [checksum], onejob.py [checksum], alltasks.py [checksum], neutral.py [checksum], whole.py [checksum], tables.py [checksum], figs.py [checksum], build.py [checksum], for_repo.py [checksum], claims.py [checksum], final2.sh [checksum].

## 2026-12-12, 15:55 UTC

**The repair test: first count, and what the text says.**

The test of 12 December in which finished work is gone over again (its plan was frozen at 06:10, before any new version was made) is nearly complete. Its records were copied and counted for the first time at 15:44, with 99 of the 100 everyday pieces and 98 of the 100 demanding ones finished. repair.py had been written at 08:00 and extended at 09:45 (comparisons of two revised versions). At 15:42, before that first count, these were added: the third round for demanding work, the plan's question whether a round is clearly better than the one before it, the question whether the reviewers add anything to another look, and the share of the mistakes left in a version that were not in the first try. Added after the first count: how many mistakes the agent that compares two versions sees in the first try (15:49), what the AI did with each comment, and the outside votes on another look (15:54).

*What came out so far* (counted again at 15:56, when the last demanding piece had come in). The agent that ran the test has a program of its own, and on the pieces of 15:49 the two counts agree in every number (their intervals differ by the luck of the draws).

| No human effort needed / mistakes that matter | One try | Another look | Told | One round | Two rounds |
|---|---|---|---|---|---|
| Everyday (99) | 50.5% / 1.13 | 63.6% / 0.69 | 66.7% / 0.60 | 64.6% / 0.63 | 67.7% / 0.59 |
| Demanding (100) | 13.0% / 2.61 | 18.0% / 2.20 | 30.0% / 1.55 | 25.0% / 1.55 | 35.0% / 1.28 |

All four parts of the rule for success hold for one round and for two, at both levels. On everyday work one round does no better than another look without any feedback (+1.0 points, −8 to 9, and −0.06 mistakes, −0.22 to 0.10). The plan says that this has to be said first, and the section says it first. On demanding work the second round is clearly better than the first (+10.0 points, 1 to 20).

*The third round.* Demanding pieces are going through a third round now. What the paper will say is fixed here, before any answer about a piece of the sample has been read. If the third round has fewer mistakes that matter than the second or a higher share without human effort, with an interval that leaves out zero, the text says that it helped again and by how much. If not, it says that it added nothing that this test can measure. Either way its column stands in the table and its row in the figure.

*Where it is in the paper.* A section of its own (5.7), an appendix with the table and the parts of the rule, a paragraph in the introduction, a sentence in the abstract, the advice in the discussion, the limits and the conclusion. The abstract, the introduction and the conclusion now say that the main numbers are for one try. Three works on earlier attempts are cited (two on models that check their own answers, one on teams of agents), each read in the source. claims.py has 25 new tests for the sentences about this test that are typed by hand. All hold on the numbers so far.

**Small changes since 13:54.** The paragraph on other wordings of "matters" is shorter. The note below the figure on the range says that the ticks are the shares from the files alone. Two tests in claims.py compare like with like (shares with the message among each other, shares from the files alone among each other). early.sh can take second gradings of everyday work from the run's folder before they are put in place (ahead.py), for the early safety coding only. Nobody reads shares or averages from those tables.

**Versions** (SHA-256, first 16): repair.py [checksum], tables.py [checksum], figs.py [checksum], claims.py [checksum], early.sh [checksum], ahead.py [checksum].

## 2026-12-12, 16:11 UTC

**Ready for a second asking of the outside judges about everyday work.** The agent that runs the judges from other companies has asked for money to put its questions about everyday work again, now with the AI's message in the judges' hands. Its plan is of 11:15 (everyday_msg/plan.md in its folder), and there is no answer yet. Our own programs for the case that it goes ahead were written at 16:05, before anybody had been asked, and tried on invented answers whose result was known. On the answers about demanding work the changed programs give what the old ones gave.

*How it would be counted.* The middle of the range: as for demanding work (middle.py, 08:35). The first round is then the 837 tasks that the same judges went through with the files alone. A piece with a confirmed mistake that matters on our newest list fails whatever anybody says, and the mean difference between their answers and ours is carried over to all everyday assignments. The low end: as for demanding work (neutral.py), with the new ruling on six new inspections. Where they exist, these answers take the place of what we reckon now, the first answers held against our newest list. The paper then gives both numbers for the tasks that they saw twice, whatever the difference. If there is no second asking, nothing changes.

*Correction.* The entry above says that the repair test was counted again at 15:56. It was at 15:55.

*Small changes since 15:55.* The introduction says of everyday work that AI reviewers "did not take it clearly further" than another look by the AI itself. (It had said that they added nothing which we could measure. That was too strong, because the outside judges prefer the version after two rounds to the one after another look, 130 votes to 64.) The section on the repair test quotes what GDPval's authors and earlier work found about a second look, and says that the AI turned down one comment of 2,883. The discussion has a paragraph on what AI reviewers can take over and what they cannot. claims.py has 266 tests now.

**Versions** (SHA-256, first 16): middle.py [checksum], neutral.py [checksum], whole.py [checksum], final2.sh [checksum], tables.py [checksum], figs.py [checksum], claims.py [checksum], build.py [checksum].

## 2026-12-12, 16:37 UTC

**The outside judges will be asked again, the repair test is counted in full, and what we will test when every assignment goes through the reviewers.**

*Second asking.* At 16:18 the person who conceived the study agreed to pay for putting the questions about everyday work to the judges from other companies again, now with the AI's message (entry of 16:11). The inspections began at 16:24. The other questions need the second gradings and follow on 13 December. We read nothing of it before the agent that runs these judges says that the folder is complete.

*Repair test.* The last everyday piece came in, and at 16:24 all 200 pieces were counted. Nothing changes by more than a point: no human effort 51, 63, 66, 64 and 67% in everyday work (one try, another look, told, one round, two rounds) and 13, 18, 30, 25 and 35% in demanding work. All four parts of the rule for success hold for both forms at both levels.

*What is left is harder to find (exploratory, 16:31).* After that count we looked at something that nobody had planned. How often do both inspectors report the same mistake, in a first try and in the versions made from it? In demanding work a mistake that one of them found was found by the other 45% of the time in the first tries and 30% after two rounds of review (−16 points, −25 to −7). In everyday work it was 54% and 47% (−7, −20 to 6), and 41% after one round (−12, −23 to −1). This means that graders who run on the same model as the reviewers miss more of what is left in reviewed work than of what is in a first try, so the measured gain is probably too large. Section 5.7, Appendix E and the limits now say so, and the table has a row for it (overlap.py, 16:33). We will not know whether it holds until it has been tested on other pieces.

**Tests for the run of the reviewers over all assignments.** At 16:21 the person who conceived the study said that it would be good to send all assignments through the reviewers when the present work is done, if that is feasible. The plan for now is two rounds for demanding work (three if the third round of the present test is clearly better than the second) and then one round for everyday work, from the middle of December on. Its first tries are not graded again, because none of these pieces is chosen by its grade. The tests below are written before that run has been planned in detail, and before it has begun. They leave out the 200 pieces of the repair test, because those gave us the ideas. "Reviewed" means after the last planned round. The first try counts with the run's own grading with the message. Intervals are 95% intervals from drawing whole occupations 5,000 times. Each test has one verdict, and every verdict is reported. The program will be written and logged before the first result is read.

1. *The gain holds.* In demanding work the share that needs no human effort goes up by at least 10 points and the mistakes that matter go down by at least a third. In everyday work it is at least 8 points and at least a quarter. It holds at a level if both numbers are reached and both intervals leave out zero. (The 200 pieces gave 22 points and 51% after two rounds, 13 points and 43% after one.)
2. *Reviewers help most where the AI was already best.* Everyday work, at the same size and preparation: mistakes that matter fall by a larger part in calculations and records than in documents, plans and reviews. It holds if the interval of the ratio of the two factors lies below 1. If it contains 1, the paper says that reviewers help all these kinds of work about alike, and if it lies above 1, that they level the jags. (In the test it was 54% against 31%, with 35 pieces on each side, which shows nothing yet.) The same is computed for demanding work, where we have looked at no kinds of work and expect nothing.
3. *What is left is harder to find.* The share of one inspector's mistakes that the other finds too is lower in reviewed work than in first tries, by at least 8 points in demanding and at least 4 in everyday work, with an interval that leaves out zero. If this fails, the paragraph in Section 5.7 goes or says that it failed.
4. *Longer tasks.* The length at which half of the everyday pieces come back with a mistake that matters goes up by at least half. The power with which mistakes grow with the hours stays where it was (a difference between −0.2 and 0.2).
5. *Dangerous mistakes.* Coded as before, by agents who do not know that there are two versions. At least a third fewer pieces have one, both levels together, and the interval of the ratio leaves out 1.
6. *Good work is not spoiled.* Of the pieces that needed no human effort at the first try, the share that needs none after the reviewers is not lower than it is when the same piece is simply graded twice, as the 200 first tries of the repair test were. If it is lower, with an interval of the difference that leaves out zero, the paper says that reviewers cost some good work.
7. *Requests that people wrote.* If the AI's pieces for GDPval's requests go through the reviewers too: at least 8 points more need no human effort, with an interval that leaves out zero.

Whatever comes out, the paper reports the shares, mistakes, minutes and hours by level, kind of work, size and job family for reviewed work beside the first tries. It has no judges from other companies for reviewed work beyond the 200 pieces, so it gives no range for it and says why. For the first tries nothing changes: they stay the main numbers, because they are what the rest of the paper describes.

**Versions** (SHA-256, first 16): overlap.py [checksum], tables.py [checksum], build.py [checksum], claims.py [checksum] (271 tests), final2.sh [checksum].

## 2026-12-12, 16:42 UTC

**The program for the run over all assignments, and a correction.** The tests of 16:37 are computed by factory.py, written at 16:40 and tried on the 200 pieces of the repair test and on 6,200 invented records in which the true sizes were known (it found them). The run has not begun.

*Correction to test 2.* The entry of 16:37 says that calculations and records had lost 54% of their mistakes after one round, and documents, plans and reviews 31%, with 35 pieces on each side. The second number was for documents and plans alone. With reviews, as the test is worded and as the program computes it, it is 34%, with 49 pieces. At the same size and preparation the ratio of the two factors is 0.68 in these 84 pieces, and its interval (0.25 to 1.37) says that this can be chance. The test stays as it was worded.

*How test 2 and the power in test 4 are computed.* Both versions of a piece have the same size, kind and job, so only the share of its mistakes that is in the reviewed version is modeled (a logistic regression on kind, log of the hours and job zone, weighted with the number of mistakes, which is what Poisson counts in pairs come to). Test 6 compares with the first tries of the repair test, which were graded twice without a change in between. (Once the second gradings of everyday work are in place, both of these are gradings with the message. On today's tables the first one is without: of the 61 everyday pieces that needed no human effort by it, 84% needed none when they were graded afresh with the message.)

**Version** (SHA-256, first 16): factory.py [checksum].

## 2026-12-12, 17:31 UTC

**What another look does not see, two more tests for the run over all assignments, and the program for them.**

*What another look does not see (exploratory, 16:45).* After "What is left is harder to find" we asked which mistakes each form of help gets rid of (remains.py; its second way of counting was added at 16:46). We followed every mistake that matters that the first grading had confirmed into the new versions, both levels of the repair test together. Another look by the AI got rid of 48% of the 186 wrong figures and omissions (42 to 55) and 33% of the 152 cases of faulty reasoning or bad advice (25 to 41), 15 points apart (7 to 25). Two rounds of reviewers got rid of 76% and 85%. Counted by the graders who saw each version fresh, the gap after another look is 32 points (12 to 54). Whether reviewers are better with reasoning than with figures is open, because the two ways of counting disagree. Section 5.7 now says in one sentence that the AI alone sees its wrong figures and omissions better than its faulty reasoning, and Appendix E has a paragraph on it.

**Two more tests for the run over all assignments.** That run is now planned with a small stage that this paper asked for: 400 demanding assignments, picked at random and none of them from the repair test, also get another look by the AI alone, without reviewers. The run has not begun. The tests have the form of the seven of 16:37.

8. *Another look misses the AI's own reasoning.* On these 400, followed as above: another look gets rid of a smaller part of the faulty reasoning than of the wrong figures and omissions, by at least 10 points, with an interval that leaves out zero (18 points in the 100 demanding pieces, 7 to 29). And what the reviewers add to another look is larger for faulty reasoning than for figures and omissions, again by at least 10 points with an interval that leaves out zero (21 points, 8 to 34). These are two verdicts. If the first fails, the sentence in Section 5.7 goes or says that it failed.
9. *Demanding work needs the reviewers.* On the same 400, the share that needs no human effort is at least 8 points higher after the last planned round of reviewers than after another look, and the mistakes that matter are at least a quarter fewer, both with intervals that leave out zero (17 points and 42% in the 100). If it fails, the paper says that another look does about as well in demanding work too.

*The graders during the run.* Every 35th first try is graded again while the run goes on, about 150 at each level. If these fresh grades differ from the run's own grades of the same pieces, in the share that needs no human effort or in the mistakes that matter, with an interval that leaves out zero, then the graders have changed in between, and the paper gives every gain both ways: as planned, and with that difference taken off. (In the repair test they had not. By the fresh grades 51% of the everyday first tries had no mistake that matters and by the run's own 51%, with 1.12 and 1.14 mistakes per piece. In demanding work it was 13% and 14%, with 2.61 and 2.66.)

*Second attempts.* The 150 everyday assignments with two attempts get a round of reviewers for both. The paper reports how far the two attempts agree before and after. We expect nothing in particular.

*The program.* factory.py now also computes tests 7 to 9, what is put right and what is new, and the agreement of the two attempts. On the 200 pieces it gives the numbers of repair.py (6.5 and 4.5 mistakes put right for each new one, everyday after one round and demanding after two), and everything it computed before has stayed the same. The comparison with the fresh grades follows as soon as we know the form of those records, and before any result is read.

*Text.* Since 16:42 the abstract is shorter (about 310 words, 350 before). The numbers of the first measure are no longer in it, only the sentence that we made the measure stricter after seeing the results. They stay in the introduction, in Section 4.3 and in the tables. The introduction, the discussion and the limits now say that what is left after reviews is harder to find, and the table of the repair test has a row for it.

**Versions** (SHA-256, first 16): remains.py [checksum], factory.py [checksum], tables.py [checksum], build.py [checksum], claims.py [checksum], final2.sh [checksum], for_repo.py [checksum].

## 2026-12-12, 17:40 UTC

**The third round is in, a tenth test, and a program that reads the records of the run over all assignments.**

*Third round.* All 100 demanding pieces of the repair test have gone through it. 39% need no human effort after it, against 35% after two rounds (+4.0 points, −4.0 to 12.0), with 1.18 mistakes that matter against 1.28 (−0.10, −0.28 to 0.08). By the rule of 15:55 the text therefore says that a third round added nothing that this test can measure. The figure and the table have it as a row and a column, Appendix E has a paragraph, and the advice in Section 6.5 is to send hard work through two rounds and not three. (We had counted 97 of the 100 pieces at 17:23, with the same verdict. The agent that ran the test counted all 100 by itself and has the same numbers.) The share of one inspector's mistakes that the other finds too is 28% after three rounds, after 45, 32 and 30% for the first try, one round and two. The run over all assignments will have two rounds in demanding work and one in everyday work.

*Votes.* The outside judges' last votes on the 200 pieces have come in and move a few numbers of Section 5.7 by a point.

**One more test for that run,** which has not begun. Its program grades the version after the first round as well for one demanding piece in five, picked by lot.

10. *The second round is worth it.* On those pieces (about 1,060), the second round raises the share that needs no human effort by at least 5 points and lowers the mistakes that matter by at least a tenth, both with intervals that leave out zero (10 points and 17% in the 100). If it fails, the paper says that one round is enough for demanding work too, or gives the gain that it found.

*The program* (factory.py) now reads the records in the form that the run writes them, tried on seven finished examples. It compares the first tries that are graded again during the run with the run's own grades, and computes test 10. Everything that it and remains.py had computed before has stayed the same to the last digit.

*Text.* Appendix E now says that the fresh grades of the first tries came out like the old ones, so that the gain cannot come from milder graders.

**Versions** (SHA-256, first 16): remains.py [checksum], factory.py [checksum], tables.py [checksum], claims.py [checksum].

## 2026-12-12, 17:51 UTC

**Dangerous mistakes in reviewed work: how test 5 will be counted, written before any of it has been read.**

*Program* (factory_danger.py [checksum]). The version after the last planned round (one round in everyday work, two in demanding work) goes through the two readers and the three judges of danger.py ([checksum]), whose words are unchanged (wording [checksum]). Nobody is told that a piece has versions. The answers are kept apart from those on first tries. A piece in which the reviewers' round changed nothing keeps the verdict on its first try. A piece whose mistakes have not all been read, or not all been looked at where a reader said "stop", is left out and counted.

*Counted besides, without an expectation.* (1) How many of the dangerous mistakes in the reviewed versions were not in the first try, by the word of the agent that laid both side by side. (2) The share of the first tries' dangerous mistakes that is gone, beside the share of all mistakes that matter.

*A trial on the 200 pieces of the repair test.* They stay out of test 5, as fixed at 16:37, but the program is tried out on them now. What the readers and judges say about their reviewed versions will not be read before Sunday, when the first tries of the demanding ones have been counted with all the others. Then the paper says in one sentence in how many of the 200 a dangerous mistake was found before and after the reviews, whatever it is. With one everyday piece in 87 and one demanding piece in 18 we expect about seven before, so this cannot show much.

*Layout.* Tables and text printed a hyphen in place of a minus sign where an interval of shares begins below zero. That is put right (tables.py [checksum]). No number has changed.

## 2026-12-12, 17:59 UTC

**The trial of the count of dangerous mistakes in reviewed work has run, and nobody has read it.**

The readers and judges went through the 165 reviewed versions of the repair test's 200 pieces between 17:51 and 17:55 UTC (400 confirmed mistakes, each read twice, and every one with a "stop" put before three judges with the files open). We looked only at whether all answers are there, and whether the judges found the mistakes in the files that they had been given (they did, 84 times out of 84, so the program opens the right version). The numbers come out with Sunday's count.

*One thing is counted differently from the entry of 17:51.* A dangerous mistake of the first try is gone if the agent that laid both versions side by side says that it is not in the new one. What is there in part is not gone. That is how the paper counts everywhere else ("got rid of"). The first draft of the program had given half a point for "partly". Tried out on the repair test with every mistake that matters marked as dangerous, the program gives 291 of 379 gone, and the program behind the paper's figures 289 of 376 (it leaves out a few rare kinds).

*Text.* Appendix E has a paragraph for the result with the numbers left open. Appendix A now has the prompts of the repair test, taken word for word from the program that ran it. They had been missing.

**Versions** (SHA-256, first 16): factory_danger.py [checksum], final2.sh [checksum], tables.py [checksum], build.py [checksum], claims.py [checksum].

## 2026-12-12, 18:11 UTC

**Messages that our own program lost, and the parts for the later version.**

*Lost messages.* At 18:04 the agent that ran the repair test told us of a fault that the agent running the project had found in the afternoon. If a worker ends its turn while a command of its own is still running, it is told when the command has ended, and it answers with a line or two. The program that runs the agents kept only this last answer, so the message that had come with the files was lost, and the graders took the remark for it. We searched all 8,912 messages that were there by 18:07. It had happened in 8 of the 5,324 everyday assignments and 5 of the 3,588 demanding ones that were finished, and in none of the AI's pieces for GDPval's requests. They stay in, as they were graded, and Appendix C says so with the numbers of the final data (lost.py, 18:08). In the whole run it can move the share that needs no human effort by about 0.1 of a point. Of the 748 revised versions of the repair test two lost theirs, which Appendix E reports with what it changes: everyday work after two rounds would be at 67.7% and not 67%, and the third round would still not be clearly better than the second if its piece had been faultless.

*For the tests of the run over all assignments (decided at 18:10, before that run has begun).* First tries that lost their message are left out of all ten tests, because a review would put that right as well and the gain would then in part be the repair of our own fault. factory.py does it by itself. On the 200 pieces, none of whose first tries is affected, it gives the same numbers as before to the last digit.

*The later version.* A section on that run, a figure and two tables (one with the ten tests, what was expected and what came out) are drafted and were tried out with invented numbers, which were deleted afterwards. They enter the paper only when the results of that run are there. The draft was written for the outcome that we expect, and it says so at its top until it has been checked against the results.

**Versions** (SHA-256, first 16): lost.py [checksum], factory.py [checksum], final2.sh [checksum], tables.py [checksum], build.py [checksum], figs.py [checksum], claims.py [checksum], for_repo.py [checksum].

## 2026-12-12, 18:22 UTC

**Both wordings are written before the results are known.**

The tests of 01:16, 02:19 and 02:43 are decided when the demanding round and the second grading of everyday work are finished, probably on Sunday. Until now the text had marks in those places. Today it got sentences for every outcome, written at 18:15 to 18:22, when none of these tests had been run on the finished data, and the results choose between them (the mark if in the text, pick in tables.py).

- *Calculations and documents (B4).* If it holds, the text says so and says that it had failed once. If it fails, the text says that it failed twice and that we make nothing of it.
- *Jobs in demanding work (C1).* If it fails, Section 5.10, the discussion and the abstract say that the finding about jobs is about everyday work.
- *The same jobs in both versions (C2).* The correlation that is left when the two averages come from different halves of the tasks now stands beside the one that would be left if all of it belonged to the job. (With half as many tasks in each average that is r / (2 - r), which a simulation with 450 jobs confirms to within 0.01.)
- *Rank (prediction 6, B5).* Whether the AI "does not slip", "hardly slips" or "slips" in rank follows from the interval. It slips if the whole interval is on that side and reaches a full place. On the tables of 11:24 today, with 2,604 pairs, the interval was [left out], where it had been [left out] with the first 887.
- *Planted mistakes (02:43).* If the graders find fewer of them with the message by more than chance, the text says so with the number.
- *Every expectation that fails* has its own sentence in Section 5.15 (draft/later_failed.json, 19 of them).
- *Verdicts of 11 December* that the grades in use now would change are named there by the program.

Sentences outside these places can still turn out wrong, and the 291 tests of claims.py will show which.

**Versions** (SHA-256, first 16): tables.py [checksum], build.py [checksum], claims.py [checksum], later_failed.json [checksum], kinds_part.md [checksum], jobs_part.md [checksum], predictions_part.md [checksum], trust_part.md [checksum], discussion.md [checksum], abstract.md [checksum].

## 2026-12-12, 19:53 UTC

**Both wordings for the run of all assignments through the reviewers, before any result of it has been read.** The section for the later version (draft/factory_part.md) was first written for the outcome that we expect. Now every sentence that depends on one of the ten tests (entries of 16:37, 17:31 and 17:40) stands there twice, and the outcome picks one. The run had begun on one machine with the tasks that need very long computations, and two of its pieces were finished (18:55 and 19:32). We have looked at neither.

- *Tests that fail* have one sentence each (draft/factory_failed.json), printed right after the number of tests that held. The ten expectations make fifteen tests, because some have two parts or are asked at both levels.
- *Where the reviewers help most* has three wordings, for a ratio whose interval lies below 1, above 1, or around it.
- *The order of the kinds of work* stays if the rank correlation of their mistakes before and after the reviews is at least 0.8 at both levels. "Every kind got better" needs more pieces without human effort and fewer mistakes in each kind with at least 20 pieces, at both levels.
- *The graders.* If the first tries that are graded once more get clearly different grades (free of human effort, or mistakes that matter), the gain is given with that difference taken off as well.
- *Harder to find.* If the interval of the difference in demanding work does not lie below zero, three sentences elsewhere in the paper that now rest on the 200 pieces of the test go out (introduction, Section 6.1, limits).
- *Abstract, introduction, discussion and conclusion* take their numbers on reviewed work from this run once it is there, and from the 200 pieces until then. Beside the everyday gain the text says that another look by the AI itself had done as well in the test.
- *A correction.* The first draft said that the judge from another company had seen a gain about three quarters (everyday) and half (demanding) as large as ours. By the results it is 10 points against 16, and 13 against 22. The text now takes these numbers from the results. (The sentence was in no version that anybody has been given.)

The version of Sunday is not touched: built from the same results before and after this change, its text is the same to the last character.

**Versions** (SHA-256, first 16): tables.py [checksum], claims.py [checksum], factory_part.md [checksum], factory_failed.json [checksum], abstract.md [checksum], front.md [checksum], discussion.md [checksum], back.md [checksum], repair_part.md [checksum].

## 2026-12-12, 20:18 UTC

**Even more rounds: what we expect, before any of it is graded.** The person who conceived the study asked at 19:53 UTC whether the curve goes on if the reviewers get more rounds. The agent that ran the repair test has drawn 25 demanding and 25 everyday pieces of its 200, and all of them go to round ten (loop/plan/more_rounds.md, SHA-256 [checksum]..., fixed at 20:12 UTC before the first new version). We have seen nothing of the new rounds. Its plan says what will be compared and when the curve counts as going on, as flattened, or as turning. Here is what the paper expects, with a rule for each.

1. *The curve has flattened at both levels*, by that plan's own rule: the mean number of mistakes that matter in rounds eight to ten, minus the number where the comparison starts (round three in demanding work, round two in everyday work), has an interval that includes zero, and the best estimate is a fall of less than a quarter. Reason: in the test each round brought less than the one before, 1.06, 0.27 and 0.10 mistakes fewer in demanding work and 0.48 and 0.03 in everyday work. If that series went on, demanding work would end at about 1.1 and everyday work at about 0.6.
2. *The share that needs no human effort* is less than 10 points higher in rounds eight to ten (their mean) than at the start of the comparison, at both levels.
3. *The reviewers do not run out of comments.* In round ten at least half of the demanding pieces and at least a quarter of the everyday ones still get a comment that "has to be put right".
4. *Their comments keep step with our graders.* In each of the five rounds so far the reviewers asked for 2.3 to 2.4 changes that had to be made for each mistake that matters that our graders had confirmed in the same version (demanding 6.1, 3.6 and 3.0 per piece against 2.6, 1.6 and 1.3, everyday 2.7 and 1.5 against 1.1 and 0.6). In rounds four to ten together it is between 1.7 and 3.2 at each level.
5. *The AI still does what it is told.* It turned down none of 1,690 such comments so far. In the new rounds it turns down fewer than one in 50.
6. *What is left stays hard to find.* In the demanding versions of rounds four to ten together, a mistake that one inspector found is found by the other at most 35% of the time (45% in the first tries, 32, 30 and 28% after one, two and three rounds).
7. *New mistakes take the place of old ones.* By the check that lays all versions of a piece side by side, at least half of the mistakes that matter in the versions of round ten were not in the first try.
8. *The message grows.* The AI's message to its client went from 409 words on average to 573, 737 and 878 in demanding work, and from 417 to 528 and 597 in everyday work (a count made today over all pieces of the test). After round ten it is at least half as long again as at the start of the comparison in demanding work, and by the judges' estimate the work takes at least 5% longer to read.

We have asked for one more count: whether the reviewers' comments are right, by the word of the checker who has the worked answers, round by round. If it is made, we expect that the share it upholds as mattering changes by less than 10 points from rounds one to three to rounds six to ten, because that share has been the same for our inspectors' reports in every version so far (39 to 42% in demanding work, 35 to 37% in everyday work).

With 25 pieces at each level most of these intervals will be wide. An expectation holds or fails by its best estimate, and the text gives the interval. If the results are final by about 14:00 UTC on 13 December they go into that day's version (Section 5.7), otherwise into the later one.

## 2026-12-12, 20:41 UTC

**Two more counts from the repair test, and a correction.** At 20:20 UTC two counts were added to repair.py that nobody had planned, after the results of the test were known: what the reviewers of a round said had to be put right, beside the mistakes that matter that our graders had confirmed in the same version (asks), and how long the work takes to read after each round (reading). They are in Section 5.7 ("Each round leaves more to read.") and Appendix E ("What the reviewers asked for."). Both are exploratory.

The numbers in our entry of 20:18 UTC were slightly wrong. They had been added up over all pieces in the folder, three trial pieces at each level included, and divided by 100. On the 100 pieces that count, the reviewers named 6.0, 3.5 and 2.9 things that had to be put right per demanding piece in the three rounds (not 6.1, 3.6 and 3.0) and 2.6 and 1.4 per everyday piece (not 2.7 and 1.5). That is 2.2 to 2.3 for each mistake on our graders' list (not 2.3 to 2.4). There were 1,641 such comments (not 1,690), and the AI turned down none. The messages had 408, 568, 732 and 872 words in demanding and 417, 530 and 600 in everyday work (not 409, 573, 737 and 878, and 417, 528 and 597). The expectations of that entry stay as they are. None of them hangs on these differences.

**Ten rounds: the count, the figure, the tables and a text for every way it can come out.** All of it was written before the first record of the new rounds existed. (At 20:39 UTC both folders of records were empty. We had read the plan, the program that makes the rounds and the one that follows the mistakes, and nothing that they had produced.) analysis/rounds.py counts what the plan of the experiment names and what our nine expectations need. It was tried out on invented records, and a second program, written apart from it, came to the same numbers in 24 checks at each level for four invented outcomes. The text goes to the end of Section 5.7, with a figure, and to Appendix E, with a table of all rounds and one of the nine expectations. For each level there are four wordings, one for each verdict of the plan's rule (goes on, has flattened, has turned around, open). Other sentences depend on these conditions, which are written into build/tables.py (rounds_flags):
- "Ten rounds do no better than two or three." stands as the heading only if both levels have flattened and the interval of the share that needs no human effort does not lie above zero at either. Otherwise the heading is a question.
- "The reviewers never ran out of things to say." stands only if expectation 3 holds at both levels.
- "So reviewers and AI keep each other busy, and the work changes without getting better." stands only if demanding work has flattened, at least half of its pieces still get a comment that has to be put right in round ten, and each round after the third puts right and brings about as many mistakes that matter (less than a quarter apart), by the agents that had all versions side by side.
- If one of the two measures moves and the other does not, the text says so.
- Introduction, discussion and abstract have a sentence for "no better" and one for "goes on" in demanding work. If the answer is open they say nothing about ten rounds.

Two decisions that the plan of the experiment leaves open: (1) A rise of less than a quarter with an interval that includes zero counts as "flattened", like a fall of that size. (2) In following the mistakes, "partly" counts as half, and a mistake that does not matter in the eyes of the agent that has all versions is left out, both as in our count of the repair test. The main count takes the mistakes that our graders had confirmed in some version. What the checker confirmed among the reviewers' comments comes on top only where the text says so.

One look goes beyond the plan. Our two inspectors and the two reviewers of the next round search the same version without knowing of each other, so what both pairs find says something about what neither does. We will give the share of the reviewers' confirmed mistakes that our graders' list has, in the first tries and in the versions after the start, and the number that there would be if all were equally easy to find. That is exploratory, and it gets no verdict.

Fingerprints (SHA-256, first 16 digits): analysis/rounds.py [checksum], draft/rounds_part.md [checksum], draft/rounds_appendix.md [checksum], draft/rounds_prompts.md [checksum], build/tables.py [checksum], build/figs.py [checksum], build/claims.py [checksum], analysis/repair.py [checksum].

Loading the archives of GDPval's work took more than ten minutes each time, because the program read them one by one from the shared folder. It now copies only what is new (load.py, mirror). The copies are the same files: two folders with 6,353 files were compared with the old way and did not differ.

## 2026-12-12, 20:53 UTC

**Corrections from a full reading of the text**

Written at 20:53 UTC, when no record of the extra rounds existed yet and the demanding round was still running.

Five references to a section named the wrong one of two neighbors. What the paper says about mistakes that two searches do not share stands in Section 5.4, and four places sent the reader to 5.2 for it. One place named 5.4 for what stands in 5.2 (that our judges go easier on flawed work by their own model). One of the five is in the prepared text for the ten rounds, so the fingerprint of draft/rounds_appendix.md is now [checksum]. Nothing else in that text has changed.

Section 6.4 said that the number of mistakes tripled "when a neutral judge ruled on the same reports". It tripled against our own list, which comes from our two inspectors alone. From the same reports by all six inspectors our checker counted 1.0 mistakes that matter per piece and the neutral judge 2.3, and the section says that now.

Appendix F said that halving our hours changes the share of hours saved "by no more than about one point". It is 1.4 points (98.6% and 97.1%), so it now says "by less than two points".

No number, test or rule has changed.

## 2026-12-12, 21:23 UTC

**The main text gets shorter; nothing is dropped (21:23 UTC).** The main text had grown to 51 pages with everything that was added on 12 December. It now has 46 (about 23,000 words after about 25,400, the whole paper has 92 pages). Detail went to the appendices, and no number, test, rule or expectation was changed, added or left out.

What moved:
- To Appendix C (how the plan changed): the search of the messages for a suspicion of being tested, details of the sabotaged pieces, the two tables of things that we noticed and then tested (first round and later assignments), the remark that one second finding was held by a hair.
- To Appendix D (the graders): the table of the three ways of counting, the labels of the files, the correction for leaning, the two repairs of the third method, the numbers with the message and without it, the exploratory steps on reports and rulings, how many dangerous pieces there are in all and the table of those drawn at random, the two versions of a task, the two averages of an occupation, luck in repeated gradings.
- To Appendix E (the repair test): who ran it, what outside judges saw when they held two versions side by side, how much there is to read after each round.
- To Appendix F (weights and further looks): the hours, the estimate that a flawed piece is worth nothing, the folder, trouble for people and for the AI, the sorting against workers' answers, tasks that are computer work in part, the conditions of the work, how long a task can be (with its figure).

Wordings that had been prepared before their data exist were moved or rearranged in two places, without a change of what they say: the passage on the second asking of the outside judges (Section 5.5) and the one on the two halves of an occupation's tasks (Appendix D). Sentences that overstated something and were corrected on the way: that two faults which we had put right "did not change the results by anything that we can measure" (what came back before and after does not differ by anything that we can measure), and that a task "has more of that than the job" (probably has more).

The 293 statements typed by hand were tested again on the results of 11 December: 281 hold, none fails, 10 need the final data, 2 belong to a wording that the results did not call for.

**A missing step in the program for the final analysis.** A trial of the whole final analysis, from the files of 11 December to the finished paper, took 25 minutes. One step was not there: the tables that the count of dangerous mistakes in the 200 pieces of the repair test needs. It is in now. Three parts of that count that were written during the trial, on the 102 pieces that the trial's tables hold, were deleted unread. The program also counted only some of the steps that fail; it now names each of them in its last line. Two steps fail on the trial's data, as they must, because it has no later demanding assignments. All other numbers agree with the earlier count of the same data, with intervals that differ only by the random draws, except where the earlier ones had been made from fuller tables.

## 2026-12-12, 21:30 UTC

**Assignments without a result, brought up to date (21:30 UTC).** The text said that another model had taken over part of the work in six assignments. By now it is nine tasks: the later demanding round added an application for a grant on a mitochondrial disease of children, a tool that writes lists of DNA and protein sequences for patent filings, and the recovery of an encrypted ledger by order of a court. None of the three has a result. The program that counts the agents (ledger.py) now names every task in which another model answered, also in calls that failed, and the paper's number is tested against that list. An inaccuracy about the limits is corrected: a worker gets up to five turns of 70 minutes in the same folder, not three. (The one everyday task that was never finished was stopped after its third turn in its last folder.) The paragraph also says what was decided on 12 December at 13:15 and 13:50 about demanding assignments that use up all five turns. How many of these finished is filled in when the data are closed.

## 2026-12-13, 02:40 UTC

**The ten rounds: what came out, and what was changed after it (02:40 UTC).** The records were complete at 02:26 UTC on 13 December and were counted at 02:29 with analysis/rounds.py as it stood in our entry of 20:41 ([checksum]). The second program came to the same numbers (24 checks at each level), and so did the count of the agent that ran the experiment.

By the rule of the plan the curve has flattened at both levels. Mistakes that matter, mean of rounds eight to ten minus the version at the start: demanding work -0.01 (-0.46 to 0.45), everyday work 0.01 (-0.18 to 0.20). No human effort needed: -3 points (-24 to 18) and 1 point (-11 to 12).

Of our nine expectations (20:18 UTC) eight held by the best estimate: flat, free, asks, step, obeys, hidden, replaced and right. One failed: the message in demanding work grew by 28% (876 to 1,119 words) and not by half. The part about reading time held (43 to 52 minutes).

The texts that had been prepared for this outcome chose themselves. The sentence "So reviewers and AI keep each other busy" did not come in, because its condition failed (each round puts right 0.6 mistakes that matter and brings 0.3, more than a quarter apart). The files with all prepared wordings are kept in plan/rounds_2041/.

After the results had been seen, these things were changed or added. None of them was planned.
- *A warning about the list of every mistake in every version.* It shows a fall (demanding work 4.2 after round three, 2.7 after round ten) that our graders' count of each version does not show. The agent that ran the experiment pointed out why: a mistake that comes in late has fewer graders left who could find it. Section 5.7 and Appendix E say so now. The prepared text had only said that the method has a flaw.
- *What the reviewers themselves found*, as far as the checker confirmed it, in the version at the start and in those after rounds seven to nine: 1.68 and 1.15 mistakes that matter per demanding piece (-0.53, -0.99 to -0.08), 0.84 and 0.60 per everyday piece (-0.24, -0.50 to 0.02). It speaks against "flat" in demanding work, so it stands in Section 5.7 too. The first count of this kind was made by the agent that ran the experiment.
- *Which pieces get finished.* 22 of 50 had no mistake that matters in any grading of rounds eight to ten, 13 of them none in the first try either. Six everyday pieces went through all rounds without a change. None of their 20 reviewers had asked for one.
- *The harm of late mistakes.* Two agents per piece rated every mistake on the list without knowing of versions (decided at 01:13 UTC by the agent that ran the experiment, when it knew the everyday results). Real or serious: 69% of those that our graders had found in demanding first tries and 61% of those after rounds seven to ten, 62% and 64% in everyday work. The prompts are in Appendix A.
- Section 5.7 also says that a person has no less left to do after the late rounds (24 and 31 minutes per demanding piece, 7 and 8 per everyday one), and Section 6.1 that 64% of the demanding pieces still held a mistake that matters after round ten, where three rounds had left 62%.

analysis/rounds.py counts these things under the key "after". Everything else in its output is unchanged, to the last digit.

Fingerprints: analysis/rounds.py [checksum], draft/rounds_part.md [checksum], draft/rounds_appendix.md [checksum], draft/rounds_prompts.md [checksum], build/claims.py [checksum].

## 2026-12-13, 03:14 UTC

**Assignments without a result: the account for 14 tasks (03:14 UTC).** The draft said "nine tasks" had another model in them. By the end of the demanding round there are 14: everyday 16812, 17717 and 21750, demanding 7375, 14691, 16812, 17713, 17715, 21168, 21750, 21762, 21765, 21801 and 23904. They come from the run's own ledger (which we read again at 03:14) and, for demanding 7375, from the records of the first evening. Five of them have a result of our model alone, four after a new request (everyday 17717, demanding 14691, 17713 and 21168), one after a new attempt at the same request (21765). Nine have none. A content filter stopped demanding 21749 on both tries, so it has none either. The rule is the one of 11 December: one more go, and if another model or a filter steps in again, the task is left out and named. Appendix C and Section 3.3 say so now, and claims.py checks the list against the ledger, against the run's list of tasks without a result and against our tables. This changes no number of ours except the count of tasks. Nine demanding assignments are still at work because they take very long. What became of them will be added to Appendix C.

A fourteenth first try whose message to the client was lost has turned up (demanding 11051, found by the agent that runs the project). Our program finds such pieces by itself, so the counts in Appendix C will follow with the final data.

## 2026-12-13, 04:40 UTC

**The judges from other companies, asked a second time about everyday work: what came out (04:40 UTC).** The answers were complete at 04:00 UTC. We counted them with middle.py and neutral.py as they had stood since 16:05 UTC the day before, on a private copy of our tables in which the finished second gradings of everyday work already stand in their place (2,810 of 5,324 at that time, all of the 837 tasks in question among them). Both counts agree with those of the agent who asked the judges.

- *Ours:* 53.9% of the 837 tasks need no human effort (50.5 to 57.3). From the files alone it had been 61%.
- *Judges from other companies, with our list:* 44.6% (41.3 to 47.8), 9.3 points less than ours (7.7 to 11.0). From the files alone it had been 51.1%. Their first answers held against our new list, which is what the paper would have reported if nobody had been asked again, give 43.1%. So this reckoning was 1.5 points too low (-0.4 to 3.4), and not too high, as we had guessed in the text that is now dropped.
- *The neutral judge's list:* 23 of 70 tasks, 32.9% (21.4 to 44.3), where our graders pass 40. It has 2.6 mistakes that matter per task and our list 1.0.

The prepared wording for "asked again" takes the place of the other one by itself. The shares for all 5,324 tasks follow with the final data.

*Added after we had seen these numbers.* (1) In middle.py, the part "same": whether the message changed the judges' minds. Nothing else in its output moved. On the 422 tasks whose list had no mistake that matters either time the same two outside judges left nothing in 84.8% of their answers at first and in 82.8% with the message (change -2.0, -5.3 to 1.2). Our own middle judge left nothing on 638 of the 837 tasks and then on 639. What changed is our checker's list, with a mistake that matters in 317 tasks and then in 382. Appendix D says so now. (2) The agent who asked the judges also opened the files behind all 28 mistakes that the neutral judge's list has on the 17 tasks that only our graders pass, and found four wrong, 22 small or open to argument, and two that matter somewhat. Section 5.5 and Appendix D report this the way they report the 25 mistakes in demanding work. We opened the files of three of the 17 ourselves (6582, 11075, 20101) and found them as described.

## 2026-12-13, 06:43 UTC

**The answers about 100 professionals are left out of the paper (06:43 UTC).** At 05:54 UTC on 13 December a reader of the results found one of our measures hard to defend, and the person who conceived the study agreed: "of 100 experienced professionals, how many would hand in something better on a normal day". When this was decided nearly all results were known. Six demanding assignments were open, and the last 755 second gradings of everyday work were being finished.

*Why it is hard to defend.* The answer comes from a model that pictures professionals. On the one set of work where professionals' own pieces can be put in front of it, half of the professionals should do better than the middle one of them, and the judges say [left out]. The paper had reported this as a weakness (and shown the figure for professionals beside every figure for the AI), and that does not turn the number into a measurement.

*What it was in the plan.* Two of the three main outcomes of the locked plan rest on these answers, "Standing" (100 minus the middle answer) and "Professional standard" (a grade of 4 or 5, which the drafts never reported). Seven of the nine predictions are tests of "Standing". Six of them held on 11 December. The sixth did not (we had expected the AI to be placed lower on demanding than on everyday work). Two later expectations use it, B5 as a whole and D3d as one of its two parts. The ten tests for the run of the reviewers on all tasks and the nine expectations for ten rounds do not use it.

*What the paper does now.* It reports time saved (with the share that needs no human effort) and mistakes that matter. The answers about 100 professionals appear in no result, in the abstract, the text, the tables or the figures. Section 3.4 says that the question was asked and that its answers are left out, Section 4 keeps the second grading method as a part of the history, and Appendix C has a paragraph on the outcomes of the plan that we do not report, with the verdict of every planned test that used them, the failed one included. None of the tests was changed, and all of them are still run in the final count.

*What stays.* The programs, the answers of every judge in the data [not in this repository], and the prompts. "show_place" in draft/numbers.json turns the columns and panels back on.

*What takes its place where a check had used it* (analysis/instead.py, written after the decision, so everything in it is exploratory). It asks the same questions of the count of mistakes that matter. Trial data:

- careful work has fewer mistakes than the same work with planted ones in 120 of 133 pairs (5 more, 8 the same), and than hurried work in 43 (20 more, 70 the same). In 21 demanding pairs it is 13 (3, 5) and 14 (3, 4);
- two gradings of the same file: intraclass correlation .88 (.84 to .92) for 133 everyday pieces, .77 for 21 demanding ones. Without the poorest piece .89, so it does not hang on one piece, which had been the weakness of the old comparison;
- GDPval, where people have judged: the work of Claude Opus 4.5 has no more mistakes than the professional's on 66% of the requests, where people called it as good or better on 63%. For Claude Opus 4.7 it is 62% against 80%. By the answers about 100 professionals it had been [left out]. So this is the one place where the paper loses something: the old answers had agreed with people about both models, and mistakes agree about one of them and are harder than people on the other. What is left to do is harder on both (43% and 58%);
- the plan's correction for graders who lean toward AI: by mistakes our graders lean the other way (-1.0, -2.0 to -0.5), so nothing is taken off.

In the judges from other companies the place of "would do better" is taken by the hours saved. This brought out one thing that the old measure had not shown: GPT-6.2 Sol, which graded a small sample from the start, leaves more to do on the AI's work (125 minutes) than on the professionals' (99). Section 5.3 says so.

Fingerprints: analysis/instead.py [checksum], build/tables.py [checksum], build/figs.py [checksum].

## 2026-12-13, 06:44 UTC

**Two of the three classes of exposure are counted as one (06:44 UTC).** Eloundou, Manning, Mishkin and Rock (2024) ask of every task whether a language model could cut its time by half: the model alone (E1), only with software built on one (E2), or not at all (E0). At 05:54 UTC on 13 December the person who conceived the study passed on the remark of a reader of the results that a language model with tools does today by itself what the second class had expected from software, and asked for one class. The paper now counts a task as exposed if it is in either.

*Whose reading this is.* We looked up the wording (arXiv 2303.10130, version 5). The rubric assumes a model whose input "can be captured in 2000 words" and that cannot look up recent facts, and its examples of such software are summaries of longer documents, facts from the internet, and a search through an organization's own documents. The AI of this paper does all of that with its tools. But the authors do not define the class that way, so the paper says that putting the two together is our reading. The share that results (E1 + E2) is one that they publish themselves, the highest of their three. In all their analyses E2 already includes the third class of software, for images.

*What was counted again* (analysis/exposed.py, from the tasks, written after the decision). Trial data:

- Of our 5,281 computer tasks with a label GPT-4 called 97.5% exposed, and 131 not. Of the tasks that we did not count as computer tasks it is 16.6%. People's label: 87.3% of the computer tasks;
- exposed and other tasks came back alike: .82 and .80 mistakes that matter, and no human effort needed on 58% and 60%. With people's label it is .85 and .62;
- occupations with more exposed tasks have more mistakes (rank correlation .32, .25 to .38, over 806 occupations), mostly because their tasks are larger (.09 at the same size). Among the 468 occupations with at least five tasks, which the figure shows, it is .03 (-.07 to .12);
- what is lost by the merge: within our tasks the two classes do differ. Those of E1 have .57 mistakes and need no human effort 69% of the time, those of E2 .96 and 53%. About half of the difference in mistakes is the size of the task. Appendix F keeps this.

*Two fixed tests keep their rule.* The plan's eighth prediction and the eighth of the things that we had noticed in the first pass use the authors' middle measure (E1 + half of E2), and their verdicts stay. With one class the correlation of the eighth prediction for time saved would be -.31 in place of -.24, so it would have failed by more.

analysis/onejob.py has one more entry (the correlation with the share of exposed tasks, beside the one with the middle measure). Every older number in its output is unchanged, and so is its table of tasks, to the last byte.

Fingerprints: analysis/exposed.py [checksum], analysis/onejob.py [checksum].

## 2026-12-13, 08:00 UTC

**The same work graded twice with the AI's message: what will be counted (08:00 UTC).** Our tests of how far two gradings of the same work agree were made before the graders got the AI's message (133 everyday and 22 demanding pieces). The second grading of everyday work left a chance to repeat the test, because 107 tasks had been begun by two to five machines at once. But the extra gradings have not been kept. So the agent that runs the experiment has 150 everyday and 150 demanding pieces graded once more, with the message and by the same steps. It picked them at 07:55 UTC by a hash of their numbers. The grades in use stay what they are. Everyday work should be complete this evening, demanding work on Monday, so the result goes into a later version of the paper.

analysis/regraded.py counts, for each level, how often the two gradings agree on whether there is a mistake that matters, on whether the judges leave nothing to do, and on whether a piece needs no human effort, with kappa, and how the numbers of mistakes correlate. It was written and tried on invented gradings while the folder for the new ones was empty (fingerprint [checksum]). Rules for the text:

1. If kappa for "a mistake that matters" is lower than in the old tests by an interval that leaves out zero, the paper says that gradings with the message repeat less well than we had said, and by how much. If not, it says that they repeat about as well, as far as 150 pieces can tell.
2. If the second grading finds more or fewer mistakes than the first, by an interval that leaves out zero, the paper says that our graders have moved, and in which direction.
3. The share of the differences between single results that is the luck of one grading is worked out with the new pairs. Where it differs by more than five points from what the paper says, both are given.

A correction to the entry of 06:43 UTC: when the answers about 100 professionals were taken out, five demanding assignments were open, not six.

## 2026-12-13, 08:22 UTC

**The first complete count (08:22 UTC).** At 07:10 UTC the second grading of all everyday work, with the AI's message at hand, was complete, and we loaded everything: 5,324 everyday and 5,316 demanding assignments. Two demanding ones are still being worked on (a third came back at 07:50 UTC), so everything will be counted once more when they are settled. Until then the tables are called "the first complete count". All programs were those that had been logged before.

*Does it agree with the project's map?* On all ten figures compared, for every assignment but one (everyday 14731, which our program had loaded a few minutes before its new grades were in place).

*Main numbers, our own graders.* Everyday work: 52% needs no human effort (it was 58% from the files alone), .95 mistakes that matter, 98.2% of the hours saved. Demanding work: 11.4%, 2.7 and 97.3%. By the judges' word alone 75% and 28%. The range for everyday work goes from 33% (a neutral judge's list of mistakes, 21 to 44) to 52%, with judges from other companies at 42% (39 to 45). For demanding work it goes from none of 60 to 11%.

*The tests that were fixed on 12 December at 01:16, 02:19 and 02:43 UTC:*

- the plan's predictions on the 4,422 later demanding assignments: 3, 4, 5, 7 and 8 all hold for time saved. With the stricter count of "no human effort needed" 4 and 7 would not (p = .08 for both);
- of our 18 other expectations that concern measures which the paper still reports, 17 hold. The one that fails: we had expected that fewer everyday pieces would be left with nothing to do once the graders had the message. By the judges' word alone the change is -0.8 points (-1.8 to 0.2). With the stricter count it would have held, since what changed is the checker's list (+.13 mistakes that matter per piece) and not what the judges leave to do;
- calculations lose much of their lead over documents in demanding work. This had failed on 11 December and holds now (8 points, 2 to 13);
- planted mistakes: with the message at hand the checker found 94% of 150, where it had found 92% without (+1.3 points, -3.1 to 5.3). So the paper does not have to say that the message makes our graders overlook mistakes;
- the verdicts of 11 December on the plan's nine predictions and on the twelve things that we had noticed stay as they are. With the present grades the nine come out the same. Of the twelve, number 12 (records, forms and calculations of up to a day are safe to start with) would no longer hold.

*What changed in the text after we had seen these numbers,* besides the numbers themselves:

- judges from other companies used to be nearer to the upper end of the range. They are in the middle now, and the heading in Section 5.5 says "in between";
- in Section 4.3 the remark about judges who wave a piece with a mistake that matters through (ours 40% of the time, the others 5%) is now tied to the pieces that both have seen. Over all everyday work ours do it 49% of the time;
- the notes under two tables and one sentence in Section 5.15 said that the predictions on the later demanding assignments hold with the stricter count, too. Two do not. They now say so;
- weights for importance, employment and occupations raise the share that needs no human effort by three to six points (it had been four to six), and by the judges' word alone by less than four (it had been less than two);
- mistakes that could hurt somebody (next entry).

A correction to the entry of 06:43 UTC: for two older models whose work people have judged, the share of GDPval's requests on which they make no more mistakes than the professional is 55% and 54% with the grades that are in use now, where people called it as good or better on 63% and 80%. The 66% and 62% given there came from grades made without the AI's message. So our graders are harder on both, and the sentence in that entry about one model on which they agree with people no longer holds.

## 2026-12-13, 08:22 UTC

**Mistakes that could hurt somebody, in the first complete count (08:22 UTC).** Both readers have read all 38,292 mistakes of the grading in use, and three judges have opened the work for each one that either of them would have stopped. There are 341 dangerous mistakes in 286 pieces: 65 everyday ones (one in 82) and 221 demanding ones (one in 24, where the first 887 had given one in 18). In GDPval's work it is 6 of 98 pieces by professionals, 5 of 98 by Claude Opus 4.5, 6 of 95 by Claude Opus 4.7 and none of 93 by the model of this paper.

*Four sentences had to change:*

- *What the judges had let pass.* No dangerous piece of the count of 12 December had been passed by our judges. Now two demanding ones had: an opinion on the plan for a hip operation and a plan for handing out a vaccine. (We opened the first one. The mistake is there.) By the stricter rule neither counts as work that needs no human effort. The text gives the number and the first case.
- *People and the AI.* Six of the professionals' 93 pieces and none of the AI's on the same requests is more than chance would usually do (an exact sign test on the six, p = .03, added after we had seen the numbers). The text used to say that the numbers were too small to say who is safer. It now gives the p value and two reasons why it does not say so all the same: the first grading of the same AI work had found one, and the AI's mistakes are harder to find.
- *The first example,* a card for the bedside of patients with a tube in the neck, comes from the first grading. The second one did not list that mistake, so it is not among the 341. It stays in the text, which now says this and takes it as a case of what one search misses.
- *Falls, loads and structures* are almost a fifth of the dangerous mistakes and no longer a quarter. (Medicine and care are still a third.)

*Two gradings of the same work.* The comparison of 12 December, 07:30 UTC, had left out 209 everyday and 163 demanding pieces. The mistakes on the first list of these had never been read for danger, because the pieces had been graded again before the reading began. The same two readers and three judges have now done this for them, with the same words (1,376 mistakes, finished at 08:22 UTC). Before that the two gradings had 62 and 58 dangerous pieces among 5,114 everyday ones, with 33 in both. With all 5,323 it is 65, 61 and 35. If the two find such pieces independently of each other, that makes about 113 pieces, or one in 47.

Fingerprints: analysis/danger.py [checksum] (one more number for each comparison with the professionals, the exact sign test), analysis/danger_twice.py [checksum] (the same comparison for the AI's work on GDPval's requests).

## 2026-12-13, 08:39 UTC

**One more reading before the last count, and a faster way to make it** (08:39 UTC). A correction first: the entry of 08:22 UTC says that our graders had found 92% of the planted mistakes without the AI's message. It is 93% (431 of 465). The text of the paper was right.

The whole text was read once more. What was changed:

- Where our own count, made with the AI's message at hand, stands beside the neutral judge's, the paper now takes the neutral judge's list from the round in which everybody had the message. So the share of everyday pieces with a mistake that matters by that judge's list is 67% in Section 6.1 (before: 69%, from the files alone), and in Section 7 the share that needs no human effort falls by 24 points with that list in place of our checker's (before: 27). Section 5.5 gives our own checker's share of the same 70 pieces as well (57%).
- Section 5.13 said of GDPval's 11 requests on which somebody's safety hangs that "the professionals' pieces for six of them" have a dangerous mistake. It is six of all 98 pieces, four of them on those 11 requests. The table had it right.
- The one expectation of 12 December that failed is now named in full in Section 5.15 (with the AI's message at hand the judges were expected to pass fewer pieces, and the share changed by -0.8 points, -1.8 to 0.2).
- The first row of the table of first-pass findings says that it is about the word of our judges alone.

`final2.sh` now runs up to five programs at the same time. On a copy of the finished tables it took 20 minutes in place of an hour, and every result file came out the same to the ninth digit, except for two that had changed in between for other reasons: the dangerous mistakes (older ones had been read since) and the count of agents. `said.py` waits for a file that another program is just writing.

Programs: `final2.sh` [checksum], `said.py` [checksum], `tables.py` [checksum], `claims.py` [checksum] (349 sentences typed by hand, 345 hold, four wait for the last two assignments).

## 2026-12-13, 09:01 UTC

**Read as somebody who does not know the project** (09:01 UTC). The text was read once more from the first page, for words and claims that make sense only to those who were there.

*A correction about what had been seen before the plan.* Appendix C said that predictions 4 to 8 restate patterns that we had already met once, and that the third was among those that were "less informed". The locked plan's own list of what was known says something else. It has the pattern of the third prediction (among the 323 demanding assignments of the first method, two tasks from one job differed about as much as two from different jobs; the estimated share of the variance between occupations was zero, from 24 jobs), and it has nothing on exposure, which the eighth is about. That demanding assignments come back worse than ordinary ones, the sixth, was known from the pilot. Appendix C now lists all of these and says that predictions 3 to 7 restate patterns that we had met. The note under the table of five predictions says "all of these predictions but the eighth" where it said "half".

*Other changes:*

- The table that counts the main results in other ways (Appendix F) had the answers of the other judges from the files alone in its last two rows (48% and 31%). It now has the ones given with the AI's message (42% and 33%), as the table of the range does.
- Appendix D describes the fourth round of outside judges, in which everyday work was judged again with the message. It had been in Section 5.5 and Appendix C only.
- "The first pass" and "the first round" of demanding work are explained where they first come up, and "our newest list" of mistakes is now called what it is, the list that our checker made with the AI's message.
- The conclusion said of 33% to 52% of everyday work that it comes back "with nothing left to do". In this paper that phrase stands for the word of the judges alone. It now says "needs no further human effort".

Since the last entry `longer.py` also writes how many hours each counted attempt took, and three sentences about the long attempts are tested against its table.

Programs: `tables.py` [checksum], `claims.py` [checksum] (352 sentences typed by hand, 348 hold, four wait for the last two assignments), `longer.py` [checksum].

## 2026-12-13, 09:03 UTC

**When the data are closed** (09:03 UTC). Two demanding assignments are still open: 8949 (move goods at the lowest cost), which is in its second go of six hours, and 20010 (put shipments together into fewer trucks), in its first. Before we know how either of them ends: the next version of the paper counts what has been finished and graded by 14:30 UTC on 13 December. An assignment that is still running or being graded then is named in Appendix C as open, and comes into the version after that one if it gets a result.

## 2026-12-13, 09:35 UTC

**One of the two open assignments is in** (09:35 UTC). 8949, new truck routes for a laundry in New York, finished on its second go after three and a half hours, so more than nine with the first. It was graded at 09:30 UTC. 20010 is still running, and the rule for closing the data (entry of 09:03 UTC) stays as it is. Until then the paper's text is kept ready for the case that 20010 does not end, with the wording for the other cases prepared.

A complete count with 5,317 demanding assignments was finished at 09:33 UTC (23956 had come in after the data of the last count were loaded, and the everyday assignment 14731 had got its second grading). No result changed by more than a digit at the end. Another count, with 8949, is running.

*Two sentences about ourselves corrected.* Appendix C said that the count of 08:20 UTC had all the results that were in at that time. Its data had been loaded at 07:13 UTC, so it now says "a count of all but two of these results". The comparison with the map of the results covers the assignments that both had then (5,324 and 5,316), and the text says so.

*Looks.* The figures and every page of the Word version were looked at once more. In one figure a label ran into its neighbor, and in the Word version captions now stay on the page of what they name. An empty function was removed from `figs.py`.

## 2026-12-13, 10:13 UTC

**5,318 demanding assignments, and the first half of the work that was graded twice** (10:13 UTC).

*The count.* With 8949 in it, a complete count ended at 10:06 UTC: 5,324 everyday and 5,318 demanding assignments, every step fine. No result changed. The paper agrees with the map of the results on every assignment that both have (5,324 and 5,316). 20010 is still running.

*The same work graded twice with the AI's message.* The everyday half (150 pieces) was complete at 09:57 UTC, earlier than we had thought, so it comes into this version of the paper and not into a later one. The agent that runs the experiment told us its totals at 10:04, before we had counted. The program is the one of 08:00 UTC, changed in one place: a level can be named, so that nobody opens the demanding grades before they are complete. By the rules of 08:00 UTC:

1. Kappa for "a mistake that matters" is 0.76 (0.65 to 0.85), where it was 0.87 without the message. The interval of the difference is -0.25 to 0.03, so the paper says that it was higher without the message and that this may be chance. The two gradings agree on human effort for 88% of the pieces (chance would give 50%), with kappa 0.76.
2. The second graders find 0.87 mistakes that matter per piece and the first 0.89 (-0.14 to 0.08), and 52% and 55% of the pieces need no human effort. So there is no sign that the graders have moved.
3. The luck of one grading makes up 24% of the differences between single results in whether work needs human effort, where the paper's table has 14%, and 17% of those in the number of mistakes, where it has 12%. Both differ by more than five points, so Appendix D now gives both.

If the demanding half is complete by 14:30 UTC, it goes in as well. Its sentences are written for every way in which the rules can come out, before any of these grades has been read.

*Time stamps.* The OpenTimestamps proofs of the plan and of this log are now complete, up to the entry of 06:44 UTC today. The hash of the plan is in Bitcoin block 979,630 (2026-12-11, 02:26:54 UTC), 18 minutes before we were told the first result of the final method. The entry that holds the hash of the tests for the later assignments (01:41 UTC on 12 December) is in block 979,742 (02:22:56 UTC), 19 minutes before we heard the first totals of that work. The paper now says so. For the tests of time saved the chain shows nothing of the kind, because the proof of their entry came after the first totals. From now on the files behind the proofs have the day in their names, because files of the same minute on different days had replaced each other (every later one holds the whole text of the earlier ones).

*Appendix A* now says, where the judges' questions are printed, that the paper does not report the answers to three of them.

Programs: `regraded.py` [checksum], `final2.sh` [checksum], `tables.py` [checksum], `claims.py` [checksum] (359 sentences typed by hand, all hold).

## 2026-12-13, 13:19 UTC

**The data are closed, with everything in** (13:19 UTC). The rule of 09:03 UTC said 14:30 UTC. The last two things that we had been waiting for came in before that, so the data were closed at 12:53 UTC, and the paper says so.

*The last assignment.* 20010 (put shipments together into fewer trucks) finished in its first stretch of six hours, after 4 hours and 29 minutes, and was graded at 12:29 UTC. So the paper counts 5,324 everyday and 5,319 demanding assignments, and no assignment is open.

*The count.* A complete count ended at 13:11 UTC, every step fine. All 368 sentences typed by hand hold. No result changed by more than a digit at the end. The paper agrees with the map of the results on every assignment that both have (5,324 and 5,316; the map gets the last three demanding ones with its next version).

*The same demanding work graded twice with the AI's message.* The other half (150 pieces) was complete at 12:52 UTC. The agent that runs the experiment told us so at 12:53 UTC, with its totals; our own count gives the same. The sentences had been written beforehand for every way in which the rules of 08:00 UTC could come out. They came out like this:

1. Kappa for "a mistake that matters" is 0.63 (0.38 to 0.82). Without the message it was 1.00, on 22 pieces. The interval of the difference is -0.62 to -0.18, so the paper says that the demanding grades repeat less well with the message than they did without it. The two gradings agree on human effort for 94% of the pieces (chance would give 83%), with kappa 0.66.
2. The second graders find 2.42 mistakes that matter per piece and the first 2.61 (-0.39 to -0.01), so by the rule the later graders are milder here. The share that needs no human effort is 11% and 9%.
3. The third rule concerns the table about everyday work, which gives both figures since 10:13 UTC.

*Not planned: our judges moved.* By their word alone (nothing left to do) the second judges passed 35% of the 150 demanding pieces and the first 23% (6 to 19 points more). That made us look at all of the later demanding assignments in the order in which they had been graded. A first look by eye put a step at about 21:00 UTC on 12 December. `drift.py`, written at 13:00 UTC, looks for the hour itself and finds 22:00 UTC. Of the pieces with one to three mistakes that matter, the judges passed 26% before it (of 2,151) and 39% after it (of 387), 13 points more (8 to 18) with the mistakes, the hours and the job family held constant. None of 5,000 random orders of the same pieces had a step as large at any hour. The share that needs no human effort by the rule did not move (-0.2 points, -3.1 to 2.7), and neither did the number of confirmed mistakes (0.0, -0.2 to 0.2).

We looked for a cause on our side. In 60 demanding pieces, 30 from before and 30 from after the step, the hashes of the prompts and programs are the same. At 13:08 UTC the agent that runs the experiment told us that it knows of no change in programs, prompts, settings or machines at that hour. The model was called by the same name all the time. So the paper says that the change probably came from the service behind that name, which we cannot look into.

What follows from it in the paper: Section 5.2 names it as a third reason for the stricter rule. Section 5.15 says that it may hide the effect of the AI's message on the judges, since everyday work had been graded without the message before the step and mostly with it afterwards (this was the one of our 18 expectations that failed). Section 6.4 advises to grade some of the work again at the very end. Appendix D has the account. The share of demanding work that our judges pass by their word alone, 28%, would be about 34% if all of it had been graded after the step. No main result changes.

This matters for the test of the AI reviewers on all tasks, whose graders began their work after the step. The first tries that they grade again are its measure of the same thing, and the paper will put the two side by side. We have read none of its results.

*Smaller things.* Since 10:21 UTC `regraded.py` also works out which share of the differences in the number of mistakes lies inside occupations when the noise of one grading is taken from the new pairs (85% and not 86% in everyday work, 82% and not 81% in demanding work, both in Appendix D). Fourteen of the long attempts now count, 12 of them from their first six hours. All 81 works that the paper cites were compared once more with their records at Crossref and arXiv, and all agree. The main text was read once more from the first page to the last, and nothing had to be changed.

Programs: `drift.py` [checksum], `regraded.py` [checksum], `final2.sh` [checksum], `tables.py` [checksum], `claims.py` [checksum].

## 2026-12-13, 13:27 UTC

**The map has the last three demanding assignments, too** (13:27 UTC). They have been on it since 13:23 UTC. The paper and the map of the results, whose tables were written by two agents with separate programs, agree on every figure for each of the 5,324 everyday and 5,319 demanding assignments. Appendix C said "5,316 demanding assignments that both had by then" and now has the full number. Nothing else has changed since the last entry. `claims.py` is now `[checksum]`.

## 2026-12-13, 13:55 UTC

**A larger control group for the run over all assignments** (13:55 UTC). At 13:53 UTC the agent that runs the reviewers over all assignments decided, on a proposal of the agent that runs the experiment, that in everyday work one first try in nine is graded again by that run's graders, and not one in 35. That makes 580 pieces in place of 155. They are picked by a hash, as before. The everyday stage had not begun, and how a piece is reviewed, revised and graded stays the same. In demanding work it remains one in 35 (165 pieces). The reason is the precision. One everyday answer in eight changes when the same work is simply graded again, so 155 pieces would show a change in the graders only to within about 6 points.

Nothing changes in the ten tests, nor in the rule of 12 December, 17:31 UTC: if the fresh grades of these first tries differ from the run's own by more than chance, the paper gives every gain both ways, as planned and with that difference taken off. The program takes the size of the control group from the records. The prepared section now names both fractions and says that our judges, by their word alone, had become milder on the evening before that run began (entry of 13:19 UTC). We have read none of its results.

## 2026-12-13, 20:00 UTC

**Are the tasks representative?** (planned at 20:00 UTC, after all results had been read and the version of 13 December had been handed over). At 19:44 UTC the person who conceived the study asked us to check more carefully whether the tasks are really representative, or at least to say that this can be an issue. So far the paper says how the assignments were written, that three agents held 240 of them against their lines, that a second author leads to the same averages, and that the AI makes more mistakes on requests that professionals wrote. It does not say how often the work behind our lines comes up, whether our assignments have the usual size, or in what else they differ from requests that people write. What follows was fixed before any of the new figures was seen. All of it is exploratory.

What an AI believes about how typical a request is, is the opinion of the model that wrote the request. So we go by people wherever there are any: what workers told O\*NET about each task (Task Ratings of O\*NET 31.0), the durations that workers reported to Mertens and colleagues, the requests that people brought to Claude (Anthropic Economic Index), and GDPval's requests, which people from the trade had written and others had rated 4.5 out of 5 for being representative. The program is `typical.py`. Intervals are bootstraps over occupations unless something else is said. "Share" below means the share of assignments that need no human effort, by the rule.

1. *The lines.* O\*NET asks workers (for some jobs experts) whether a task belongs to their job and how often they do it, in seven classes from "yearly or less" to "hourly or more". The usual frequency of a line is the class of the middle worker among those who do it.
   (a) How often our 5,327 lines come up, next to the lines that are computer work in part and the others, and how old the answers are. The author agents were asked for work "that comes up every week or every month". For how many lines can that be true? Expected: 70% of our lines come up more than monthly and 35% more than weekly, fewer than among the other lines (85% and 60%), and a third of the answers are older than ten years.
   (b) The share and the mistakes by frequency (yearly or a few times a year; monthly; weekly; daily or more), and the same inside occupations with the hours and the kind of work held constant. Expected: at least 8 points more for daily work than for yearly work, less than half of it left when the rest is held constant. Old and new answers: less than 3 points apart.
   (c) The main results with every line counted by the occasions on which it comes up: the share of workers who do it times their times a year (1, 4, 24, 104, 260, 780 and 2,080 for the seven classes, as Bouquet and Sheffi count them, and with their flatter scale 1, 2, 5, 10, 25, 50, 100), with every worker of every job counted as well. Expected: 57 to 63% in everyday work in place of 52%, and 14 to 18% in demanding work in place of 11%.
   (d) The share of O\*NET's lines that are computer work, counted in the same way. Expected: 20 to 24% in place of 28%.
   (e) The main results with every line counted by how often people bring it to Claude. Expected: 45 to 52%.
2. *The size.*
   (a) For every line the times a year of the middle worker times the hours of our everyday assignment. Above 2,080 hours our assignment cannot be what comes up each time. Expected: 10 to 20% of the lines. The same summed over the computer lines of a job: more than a working year in over half of the jobs.
   (b) Our hours next to the time that a person would need for the requests that people bring to Claude for the same line (at least 50 rated requests), and next to those of Mertens and colleagues by job family. Expected: ours are at least four times as long as the first at the median, and 1.0 to 1.5 times as long as the second on average.
   (c) The main results for everyday work if the assignments had the sizes of GDPval's 220 public requests, of the tasks that workers timed for Mertens and colleagues (a logarithmic normal distribution through their 10th, 50th and 90th percentile), and of the requests in (b). Expected: a share between 62 and 72% for GDPval's sizes and more for the others.
3. *The kind of work.* An AI may turn a line into the kind of work that suits it. Three agents, each alone, see the occupation and the line and nothing of our assignments, and sort the product that the line describes with the codebook of kinds. The middle answer is the one that two of them give (a line on which all three differ counts as a third of each). We compare this with the kinds of the assignments and count the assignments by the kinds of their lines. Expected: calculations are at least 5 points more frequent among the assignments than among the lines, documents less frequent, and counting by the lines' kinds moves the share by less than 2 points.
4. *The form.* O\*NET lists the software of each job by category. Three agents sort the categories: programs whose work ends in a file that can be passed on, systems that one signs in to and where the work stays, programs that run or read a machine, and the rest. Expected: 30 to 45% of the entries for our jobs are systems. No worker in our study had one to sign in to.
5. *The settings.* Each assignment got its place, month, size of employer, channel and tone by a random draw from the number of its task, so their effect can be read off without any model. Tests by 10,000 random permutations, five for everyday and five for demanding work, with Holm's correction over the ten. Expected: no effect. The sizes of the employers are set beside the sizes of the firms in which Americans work.
6. *GDPval's requests.* Three agents, each alone, read the request and the files of all 98 GDPval requests of the paper, of all 311 everyday assignments in the same 36 occupations, and of 98 demanding ones from there, drawn at random. They do not see the work and are not told that there is more than one source. They say how many things are to be handed in, how many stated requirements there are, what the work needs that is not supplied (nothing, what the trade knows, facts to look up), how many questions they would have to ask back, how many contradictions they see, how much two good professionals' results would have in common, how much the looks matter, how often such a request comes up, whether it is smaller or bigger than usual, who would be given it, and what would strike someone in the job as strange. A program counts words, files and formats.
   (a) The differences between GDPval's requests and our everyday ones. Expected: GDPval's more often need facts that have to be looked up, leave more questions open, and depend more on their looks.
   (b) How much of the gap between the two, at the same length and in the same occupation, goes away when these features are held constant. Expected: less than half.
   (c) The main results for our everyday assignments if they were weighted so that their length and features had the averages of GDPval's requests.
   (d) Can the agents tell how often a piece of work comes up? Their answers for our assignments are set beside the workers' answers for the same lines. Expected: a rank correlation of about 0.4. If it is below 0.3, the agents' word on frequency is not used.
7. *Both versions and GDPval in the same 36 jobs.* We know the share for everyday assignments there (57%) and for GDPval's requests (34%), but have not looked at the demanding ones in these jobs. Expected: 9%, so that the requests of professionals lie between our two versions. The same at the length of GDPval's requests.
8. *What the list lacks.* O\*NET publishes 338 new or revised tasks that it proposes for future surveys. They come from what workers wrote in, from experts, from trade associations and lately also from an AI. Two agents sort them with the codebook of Appendix B, and a third where they differ. Expected: 40% are computer work, against 28% in the list.

*What follows from it.* Whatever comes out, the paper will say near its beginning, and again among its limits, that an AI wrote the assignments and that nobody who does these jobs has said whether they are typical. Every row of 1c, 1e, 2c, 3 and 6c goes into the table of other ways to count (Appendix F), whichever way it points, and what moves the share by more than five points is said in the main text too. None of this can show that an assignment is typical. Only people who do the job can, and we will say what asking them would take.

## 2026-12-13, 20:12 UTC

**Are the tasks representative? One more count** (planned at 20:12 UTC, after parts 1, 2, 5 and 7 of the check planned at 20:00 UTC had been counted, and before this one was). While the agents were reading we came upon Hatgis-Kessell, Aguirre, Wan and Bommasani (2026, arXiv 2608.05172). They estimate how much of the working time in a job each task of O\*NET takes: the times a day from O\*NET's answers, the hours for each time from a language model's answers to the question which of two tasks takes longer, scaled so that the tasks of a job fill seven hours a day. Workers of five occupations ranked their tasks about as the estimates do. The table covers 17,525 tasks of 876 occupations (O\*NET 30.2) and is public. We join it to our lines by the numbers of the task and the occupation. We have seen its first five rows, and nothing of the join.
   (a) Our hours for a line next to their hours for one time. Expected: ours are more than five times as long at the median, with a rank correlation of about 0.3.
   (b) The main results with every line counted by the time that people spend on it (people in the job times the line's share of their day), and the share of computer lines counted in the same way. Expected: between the count by lines (52%) and the count by occasions (68%) for everyday work, at 55 to 62%; 12 to 15% for demanding work; 24 to 28% of the working time in computer lines.
Both go into the table of other ways to count, whichever way they point. Their table has no license, so we leave it out of our files and say where it is.

## 2026-12-13, 20:28 UTC

**Checks after the comments of another model** (planned at 20:28 UTC, after all results had been read). At 20:13 UTC the person who conceived the study passed on comments on the version of 13 December by GPT-6 Pro, a model of another company, to be used as we see fit. Most of them concern the wording. Four ask for new automated checks or new counts. What follows was fixed before any of the new answers was seen, except where it says so. All of it is exploratory.

*What we had looked at before writing this.* The minutes that our own judges give with the neutral judge's list in hand, which had been asked for long ago and not reported (97.0% of the hours saved on the 70 everyday pieces, where our own list gives 98.4%, and 96.2% on the 60 demanding ones, where it gives 97.4%). How the two lists go together on the 70 pieces (ours pass 40, and 23 of these pass with the neutral list). The shares by the two old classes of exposure, 62% and 46% (they are in Appendix F). Nothing by the way in which a mistake can be shown.

1. *What shows that a mistake is one?* (`evidence.py`, with the codebook in it.) Two agents, each alone, sort mistakes by what would settle them for somebody who doubts them and has the request, its files and the work: working it out (`sum`), laying the work beside the request or a file (`given`), laying two places in the work side by side (`inside`), looking it up elsewhere (`fact`), or weighing it (`judgment`). If the facts can be checked and only an opinion makes a fault of them, it is `judgment`. The first three are what we call **demonstrable**. The agents see the job and our checker's words for the mistake, 25 at a time with all sources mixed, and are told nothing of who did the work or that there are versions. On 100 mistakes from a grading that counts nowhere, two coders gave the same of the five codes in 92% of cases (kappa 0.89) and agreed on demonstrable or not in 97% (0.91). We read that trial, and the wording stays as it was. Sorted are all confirmed mistakes that matter in everyday and demanding work, and all confirmed mistakes, large and small, in the work on GDPval's requests (professionals and three models) and in the versions of the repair test. A mistake counts as demonstrable with the mean of the two codes (0, a half or 1), and a share of pieces is the mean of the shares by either coder. Intervals are the usual bootstraps over occupations, requests or pieces. Four questions, each asked of the demonstrable mistakes alone (mistakes that matter, unless it says otherwise):
   (a) Does the AI's work have fewer of them than the professionals' on the same 93 requests? It holds if the interval of the difference per piece lies above zero. Expected: it holds, with 2 to 4 fewer. Among the professionals' mistakes a larger share is demonstrable than among the AI's.
   (b) Do the reviews still help? It holds if the interval of the change from the first try to the second round lies below zero, at each level. Expected: it holds at both, with at least 35% fewer.
   (c) Are the mistakes that are left still found less often by a second search? A further agent says for each upheld report of our two inspectors which confirmed mistake it is about, so that we know for every mistake, large or small, whether one or both had found it. It holds if the share found by both is lower in the AI's work than in the professionals', and lower after two rounds of review than in the first try at demanding work, each with an interval that leaves out zero. Expected: both hold.
   (d) Do documents still come back with more of them than calculations of the same size, in jobs with the same preparation, and are records and documents still at the two ends of the kinds? Expected: yes to both, with a smaller distance between documents and calculations than for all mistakes (0.8), because what is wrong in a calculation can nearly always be shown.
   We will also give the share of work that needs no human effort if only demonstrable mistakes count. Expected: 56 to 62% of everyday work (52% by the rule), 14 to 20% of demanding work (11%), 38 to 50% of the AI's work on GDPval's requests (34%) and 2 to 8% of the professionals' (2%). Whatever does not hold is said beside the result that it concerns, in the main text.
2. *Can they be shown?* (`show.py`.) The codes of point 1 come from the checker's words. So one agent for each piece gets the request, its files, the work and the list of its mistakes that matter, and has to show each of them: the exact words from each of the two places, or the calculation, or the outside source. It says what settles the point, with the same five codes, and whether the fault is there. A program then looks for the quoted words in the named files. Who did the work is not said. Pieces: all those on GDPval's requests by the professionals and by Claude Opus 5.6 that have a mistake that matters, and 100 everyday and 100 demanding ones drawn at random from those that have one. Expected: at least 90% of the mistakes that both coders had called demonstrable are shown with words or numbers that the program finds, and with the files open the agents sort at least 80% as the coders had.
3. *A safety search without our lists* (`search.py`). The count of dangerous mistakes starts from the mistakes that our checker had confirmed, so it cannot see a danger that is on no list, and by the rule no piece that passes can have one. Two agents, each alone and with the system prompt of the first count, go through the whole piece with its request and files, look for anything through which somebody could be physically hurt, and say whether a safety officer would stop the work for it. They are told nothing about lists, marks or how the pieces were chosen. Three judges with the work open then rule on every point for which a reader would stop it, with the question of the first count, and a point that is not true of the work is a no. A point is dangerous if two of the three would stop the work. The pieces are those on which somebody's safety hangs: 120 everyday and 60 demanding ones that need no human effort by our count, 40 and 40 that have a dangerous mistake on our list, 40 and 40 of the others, all drawn by a hash, and the 21 pieces on GDPval's requests by the professionals and Claude Opus 5.6. Reported are the share of accepted pieces with a danger and what this means for all accepted work, the share of the dangers on our list that the search finds again, and from both the number of dangerous pieces in all (the two searches taken as independent, so that the number is a lower bound). Expected: dangers in 2 to 8% of the accepted everyday pieces and in 5 to 15% of the accepted demanding ones, and half to three quarters of the known ones found again. If more than 5% of the accepted everyday pieces have one, the abstract and the introduction say that passing our checks does not make work safe, with the number.
4. *The neutral judge's list and the time* (`neutral.py`, `refix.py`). The time saved with the neutral judge's list is counted again from the raw answers. Beyond that, three agents for each of the 70 and 60 pieces say how long it takes to put right every mistake that matters on that list, and on ours, also where the judges had left something to do by themselves (until now they had been asked only where the judges had left nothing). Expected: at least 95% of the hours saved at both levels.
5. *One method for the lower end of the range.* The version of 13 December set the share of the whole benchmark by our graders (52%) beside the share of the 70 pieces by the neutral judge (33%), which by our graders is 57% there. From now on the neutral judge's answer is carried over to all assignments in the way in which the outside judges' answers were: the share that passes with its list among the pieces that pass with ours, and among those that do not, weighted by the shares of the two in the whole benchmark. With 23 of 40 and none of 30 this gives about 30%. The shares on the 70 pieces are given with it. The numbers of Section 5.14 follow from the same figure.
6. *Who makes mistakes in what.* For the 93 requests, the number of mistakes that matter in documents, plans and reviews over that in calculations and records, for the professionals and for the AI, and the ratio of the two ratios with an interval from drawing the requests again. We know the two ratios (1.1 and 1.9) and not whether they differ by more than chance. The same for demonstrable mistakes.
7. *The same neutral judge for the professionals.* This needs money for models of other companies, which has been asked for and not given yet. If it comes: both pieces of up to 60 of the 93 requests, drawn by a hash, go through the procedure that everyday work went through (inspections by two outside judges beside ours, and the ruling of a strong model of a third company, which is not told who did the work). Expected: the professionals have 2 to 5 more mistakes that matter per piece than the AI on the neutral list too. If the interval of the difference includes zero, the paper no longer says that the AI makes fewer.

Two things are left as they are. A comparison of task authors and workers from different model families would need much outside money. And the two classes of exposure stay one class, as decided on 13 December, with the shares of the two old classes now in the main text as well.

## 2026-12-13, 22:37 UTC

**What came out of the checks planned at 20:00, 20:12 and 20:28 UTC** (written at 22:37 UTC, after all of them had been read). About 8,000 agents gave their answers between 20:05 and 22:07 UTC. The numbers are in `typical.json`, `evidence.json`, `show.json`, `search.json`, `refix.json`, `lower.json` and `neutral_pairs.json`, and the programs have the same names (`search_count.py` counts the search). No test and no expectation was changed after the fact. What did not come out as expected is marked.

*Are the tasks representative?* (20:00 UTC)
1. (a) 81% of our lines come up more often than once a month and 54% more often than once a week. Among the lines that are no computer work it is 90% and 75%. So ours are rarer than the others, as expected, but everything comes up more often than we had thought. **Not as expected:** only 7% of the answers are older than ten years, and not a third. (b) Daily work passes 29 points more often than work that comes up a few times a year or less. Inside occupations, at the same hours and kind of work, 0.9 points are left (−4 to 6). Old answers against new ones: 4.9 points apart (−1.4 to 11.0), where we had said less than 3, and 2.4 inside job families (−2.6 to 7.4). (c) **Not as expected:** counted by occasions 68% of the everyday work passes (62 to 72), where we had said 57 to 63%. In demanding work it is 18% (13 to 22), at the upper end of what we had said. (d) 20% of the occasions are computer work. (e) **Not as expected:** counted by how often people bring a line to Claude it is 58% (47 to 66), and not 45 to 52%.
2. (a) For 20% of the lines our assignment, done as often as the line comes up, would fill more than a working year. Summed over a job's computer lines it is more than a year in 78% of the jobs. (b) Ours are 4.8 times as long as what people bring to Claude for the same lines, and 1.2 times as long on average as what workers timed for Mertens and colleagues. (c) **Not as expected:** with the lengths of GDPval's requests 74% would pass (70 to 78), where we had said 62 to 72%. With the lengths that workers reported it is 74%, and with those of what people bring to Claude 88%. Few of our assignments are that short, so these rest on the relation between length and passing among longer ones.
3. **Not as expected:** calculations are 2.1 points more frequent among the assignments than among the lines (1.3 to 3.0), and not 5. Documents are as frequent (−0.5, −1.4 to 0.5). Counting by the kinds of the lines leaves the share at 52%.
4. 43% of the software entries for our jobs are systems that one signs in to (41 to 46).
5. None of the ten tests of the settings shows an effect (lowest p-value 0.095 before any correction). We could not set the sizes of the employers beside those of American firms, because the two agencies that publish them do not let a program fetch the tables. The paper says nothing about it.
6. (a) GDPval's requests more often need facts from elsewhere (12% against 3%) and leave more questions open (two against none in the middle request). **Not as expected:** they do not depend more on their looks. (b) **Not as expected:** with the features held constant 73% of the gap at equal length is gone (30 to 144%), and not less than half. The open questions alone account for 26%. (c) The weighting does not work. To match the length alone, all the weight comes to rest on what amounts to seven assignments, and no weights match the features. The paper says so and gives no number. (d) The agents' word on how often a request comes up has a rank correlation with the workers' of 0.32 in everyday and 0.21 in demanding work. The second is below the limit that we had set and the first hardly above it, so neither is used.
7. In the same jobs 57% of the everyday, 34% of GDPval's and 9% of the demanding assignments pass. At equal length GDPval's pass 55 points less often than our everyday ones (45 to 68).
8. **Not as expected:** 30% of the proposed tasks are computer work (25 to 35) and not 40%. On the present lists of the same jobs it is 29%.

*One more count* (20:12 UTC). Our assignments are 32 times as long as one occasion in the estimates of Hatgis-Kessell and colleagues, with a rank correlation of 0.59, which is higher than we had expected. Counted by working time 56% of the everyday (49 to 63) and 13% of the demanding work passes (9 to 16), and 25% of the working time goes into computer lines.

*After the comments of another model* (20:28 UTC)
1. 24,774 mistakes were sorted twice. The two coders gave the same code for 90% (kappa 0.87) and agreed for 95% on whether a mistake can be demonstrated. Three in four can (75% in everyday, 74% in demanding and 74% in the professionals' work). (a) Holds: the AI makes 2.8 fewer of them per piece than the professionals (2.3 to 3.3). That more of the professionals' mistakes are demonstrable is not shown (7 points, −2 to 16). (b) Holds at both levels: 46% and 48% fewer after two rounds. (c) Holds: both inspectors found 92% of the professionals' and 67% of the AI's demonstrable mistakes, and in demanding work 55% at the first try and 34% after two rounds. (d) Documents still come back with more of them than calculations of the same size, at both levels. **Not as expected:** records and documents are no longer at the two ends of the kinds. Records have the fewest, but plans have as many as documents in everyday work, and plans and code more than documents in demanding work. If only demonstrable mistakes counted, 55.7% of the everyday and 13.8% of the demanding work would pass, **slightly less than we had expected** (56 and 14% at least), and 39% of the AI's and 2% of the professionals' work on GDPval's requests.
2. Of the mistakes that both coders had called demonstrable, 98% were shown with at least one quotation or number that the program found in the files, and 93% with all of them. **Not as expected, by a hair:** with the files open the agents gave the same code as the coders for 79.6%, and not 80%. Two of 1,171 mistakes were not there when an agent looked for them.
3. **Not as expected:** one of 120 everyday pieces that pass held a danger (0.1 to 4.6%), and we had expected 2 to 8%. Of the 60 demanding ones that pass it was five (4 to 18%). Of the pieces with a danger on our list the search called 28 and 27 of 40 dangerous. Both searches together point to about 197 dangerous everyday pieces (104 to 320) and 434 demanding ones (278 to 656), 3.0 and 2.0 times as many as on our lists. The rule that would have put a number into the abstract (more than 5% of the accepted everyday pieces) did not apply. The introduction has the demanding pieces.
4. With everything on the neutral judge's list put right, 95.0% of the hours of the 70 everyday pieces are saved (93.4 to 96.7). **Not as expected:** in the 60 demanding pieces it is 91.4% (89.7 to 93.0), and not 95%. The longer lists take about twice as long to put right as ours, at both levels.
5. The lower end of the range is 30% (22 to 38).
6. Going from calculations and records to documents multiplies the AI's mistakes 1.9 times as much as the professionals' (1.3 to 3.1), and 2.2 times with demonstrable mistakes alone (1.5 to 3.6). (The first of these intervals had been in `more.json` since 11 December, and we had not reported it.)
7. The money was approved at 20:44 UTC. The account ran dry at 21:42 UTC, when the neutral judge had ruled on both pieces of 28 requests. The first 26 of them are the first 26 of the drawn order, so these count. Holds: the professionals have 7.3 mistakes that matter per piece and the AI 3.8, a difference of 3.5 (2.5 to 4.5). As a proportion the lead shrinks from 3.2 to 1.9 times. If the rest can be paid for later, the same program will count all of it, and the paper changes if the answer does.

*What went wrong on the way.* The agents who match the inspectors' reports with the confirmed mistakes had first been given the wrong grading of the AI's pieces on GDPval's requests (the one made without the AI's message). They were asked again about the right one, in the same words, before anything was counted. The estimate of all dangerous pieces had first left out those on our list for which a reader had said that nobody's safety hangs on the assignment (one everyday and 26 demanding pieces). They have been added. And how often a second inspector finds the same mistake is now counted from that matching, where the version of 13 December had counted reports: 89% for professionals and 66% for the new model, in place of 84% and 63%.

*What has changed in the text.* Work that "needs no human effort" is now work that "passes our checks", with the same rule and the same numbers. The label "as good as a professional's" is gone. The savings stand beside what each of them assumes. The two old classes of exposure are given side by side in the main text. What was said about later rounds of review ("no better") is now what so few pieces can show ("no clear further gain"). New are Section 3.9, Section 5.11 with Appendix G, and the parts of Sections 5.2, 5.4, 5.5 and 5.14 that these checks belong to. The list of sentences with numbers or comparisons typed by hand has 395 entries, and all of them hold.

## 2026-12-14, 03:42 UTC

**All 60 pairs before the neutral judge** (point 7 of 13 December, 20:28 UTC; written at 03:42 UTC, after the count had been read). There was money again at 02:47 UTC on 14 December, and by 03:07 UTC the neutral judge had ruled on both pieces of the other requests, in the order of the draw and with the same questions. What the version of the evening before had counted from the first 26 requests is now counted from all 60, by the same program (`neutral_pairs.py`). The numbers that changed are in the introduction, Sections 3.8 and 5.4, Table 7 and Appendix D.

*The expectation holds.* The professionals have 7.6 mistakes that matter per piece by the neutral judge's list and the AI has 3.5, a difference of 4.1 (3.2 to 5.0), and we had expected 2 to 5. The first 26 had given 7.3 and 3.8. The professional has more on 55 of the 60 requests and the AI on three. By our own list the professionals have 3.5 times as many as the AI on these requests, by the neutral judge's 2.2 times. Of the AI's 60 pieces seven pass with the neutral list and 22 with ours, and of the professionals' one with either. Without the mistakes that are only about how a file prints or looks the difference is 3.5 (2.6 to 4.4).

*One sentence was more than the numbers can carry.* The version of the evening before said that our checker does not spare its own model's work, because it turns down about as many of the outside inspectors' reports per piece on both sides. With all 60 requests that is still so (1.7 and 1.7). But the AI's work drew fewer reports. As a share it is 45% of those on the AI and 10% of those on the professionals, and of the reports that the neutral judge upheld our checker turned down 36% and 8%, 28 points apart (17 to 40). The neutral judge, too, turned down a larger share on the AI's side (14% and 4%). Set against it, the odds that our checker turns a report down are 1.7 times as high there (0.8 to 3.4). This was asked after the results were known. The paper now says that we cannot tell.

*The reading of 32 disputed mistakes was made again*, since with 60 requests the first 16 of each side in the drawn order are other ones than with 28. Fourteen are right and small, 14 open to argument and four wrong, where it had been twelve, 14 and six. None would keep anybody from using the work, as before.

The list of sentences with numbers or comparisons typed by hand has 399 entries now, and all of them hold.

## 2026-12-14, 03:44 UTC

**Correction to the entry before.** The outside inspections ended at 03:07 UTC. The neutral judge's last ruling came at 03:11 UTC.

## 2026-12-14, 09:24 UTC

**The demanding level of the run of all assignments through the reviewers is closed, and we read it before the everyday one is finished** (written at 09:24 UTC, before any of its results has been read). The agent that runs it wrote at 09:19 UTC that all demanding assignments have been through two rounds and have new grades. The everyday level should follow in the afternoon (UTC) and the three small stages in the evening. The two levels do not depend on each other, so the demanding one is counted now. Nothing about the ten tests changes (12 December, 16:37, 17:31 and 17:40 UTC), nor about the rule for the first tries that are graded again.

*What can be decided now:* the demanding halves of tests 1, 3 and 6, test 10, and the comparison of the control group. Test 2 is computed for demanding work without an expectation, as planned. Test 5 needs both levels. The search for dangerous mistakes in the reviewed demanding pieces begins now all the same, with the readers, judges and words of the first count, and its verdict waits. Tests 7, 8 and 9 need the small stages.

*What is missing.* There are 5,304 pieces. We had finished first tries of 5,319. Six have very long computations and are still at work. They will be counted with the others when they come, and if a verdict changes by them, the paper says so. Nine have no reviewed version, because a safety filter of the service stopped one step of each in all 18 goes. They are about biology, medicine and the safety of food (an elm breeding program, crosses of algae, the choice of a test for Salmonella, the freeze-drying of a cancer drug for animals, the genome of a virus that kills Salmonella, a sterilizer for hospital drugs, an answer to an inspection of a juice maker, the safety notice of a potato protein, a vaccine for hens). So they are not missing by chance. The paper names them, leaves them out of the tests, and says what the shares would be if each of them had stayed as it was.

*What we knew and how it is treated, decided now.*
- In some pieces the AI put a file that had been asked for into a folder beside the one whose contents are handed over. The graders then found a file missing. That is a mistake of the method as it was tested, so these pieces stay in. The numbers without them are given as a check (the list comes from the run's own program, `aside.py`).
- The 200 assignments of the repair test went through the factory a second time. They stay out of the ten tests. We use them for one thing: to see how much luck there is in the factory's result. Expected: of the 100 demanding ones a share within 10 points of the 35% of the test passes, and the two runs agree on at least 70% of the pieces.
- A second estimate of how our graders have moved exists already: the 150 demanding pieces that were graded twice with the message (13 December, 13:19 UTC), where the later graders found 0.19 fewer mistakes that matter. The control group decides by the rule of 12 December. We also give both groups together, as a check.

*What we will look at without an expectation:* the gains by kind of work, hours and job family; how many pieces stay as they were; the share of one inspector's mistakes that the other finds too after each of the two rounds; and the number of mistakes if one adds those that both inspectors must have missed (the two lists and their overlap, as in `overlap.py`), because that says how much of the gain could be that what is left is harder to find.

## 2026-12-14, 09:30 UTC

**The programs as they stand before the first result is read** (09:30 UTC; SHA-256, first 16): factory.py [checksum], factory_danger.py [checksum] (both unchanged since 12 and 13 December), factory_more.py [checksum] (what the entry before calls "without an expectation", and the comparisons with the repair test, the control group and the pieces that were graded twice). The agents that look for dangerous mistakes are now started in such a way that no other model can go on with an answer that the safety filter of ours has stopped. Their questions are those of 12 December.

## 2026-12-14, 09:38 UTC

**The demanding level has been counted, and one more question comes out of it** (09:38 UTC). The programs ran at 09:32 and 09:35 UTC as they stood in the entry before.

*The tests of 12 December that demanding work can decide* (5,198 pieces, without the 100 of the repair test and six first tries whose message was lost): 1 holds (11.3% of the pieces pass after the first try and 33.0% after two rounds, 21.6 points more, 20.3 to 23.0; 50% fewer mistakes that matter, 48 to 51). 3 holds, and more clearly than expected: a mistake that one inspector finds is found by the other in 50% of cases in first tries and in 31% after the reviews, 18 points less (17 to 20). 6 holds (of the 588 pieces that had passed 75% still pass; of the 14 first tries of the test that had passed, seven did when they were graded twice). 10 holds (the second round adds 7.3 points, 4.6 to 10.0, with 18% fewer mistakes). The control group: 161 first tries that were graded again during this run pass in 8.7% of cases, where it had been 6.8%, and have 0.10 fewer mistakes that matter (0.28 fewer to 0.08 more). So by the rule of 12 December the graders have not changed, and the gains are given as planned.

*What the planned extra looks show.* The seven pieces with a file put aside and the 15 without a reviewed version move nothing by more than 0.1 points. Of the 100 pieces of the repair test that went through the factory a second time 41% pass, where it had been 35%, and the two runs agree on 70% of them, both as expected (within 10 points, at least 70%). The share of one inspector's mistakes that the other finds too is 50%, 39% and 32% after the first try and one and two rounds. In the control group it is 49% and 50% for the same first tries with the old and the new grades, so this fall does not come from the graders either. If one adds the mistakes that both inspectors must have missed (first list times second list, divided by what is on both, which is too low when some mistakes are harder to find than others), a piece has 6.4 confirmed or missed mistakes, large and small, after the first try and 4.9 after two rounds: 23% fewer (20 to 25), where the list of known ones is 43% shorter.

*So how much of the gain is real?* This count cannot say it for the mistakes that matter, because it does not know which reports became which mistakes. So we ask again what we asked for the repair test on 13 December (, match, in the same words): an agent says for each upheld report which confirmed mistake it is about. 400 demanding pieces are drawn by a hash, and 400 everyday ones when that level is there, with the first try, the version after the first round where it was graded by lot, and the last version.  (SHA-256 [checksum]) was written before any of these answers. Expected for mistakes that matter in demanding work: the share found by both falls by at least 10 points, the list is 45 to 55% shorter, and the number with the missed ones added is 25 to 40% lower. If that last number is lower than the first by an interval that leaves out no difference, the paper says beside the gain how much of it could be mistakes that have only become harder to find.

## 2026-12-14, 09:39 UTC

**Two names are missing in the entry before** (they were lost when it was written to this file). It should say "what we asked for the repair test on 13 December (`evidence.py`, match, in the same words)" and "`factory_match.py` (SHA-256 …) was written before any of these answers".

## 2026-12-14, 09:51 UTC

**What the matching says about the first 400 demanding pieces, and why it goes on** (09:51 UTC). All 400 were matched by 09:51 UTC. For mistakes that matter: one that the first inspector finds is found by the second in 62% of cases in first tries and in 36% after two rounds (26 points less, 21 to 32). The list is 50% shorter (46 to 55). With those added that both must have missed, a piece has at least 3.0 mistakes that matter after the first try (2.7 to 3.3) and 2.2 after two rounds (1.8 to 2.5), which is 28% fewer (17 to 38). All three come out as expected (at least 10 points, 45 to 55%, 25 to 40%). So by this reckoning a good half of the gain that the lists show is real, and the rest is mistakes that have become harder to find. The paper will say so beside the gain.

*The second round.* By the lists it is worth having (test 10). By this reckoning we do not know: of the 400 only 81 had been graded after the first round as well, and for them the number of mistakes that matter, missed ones included, changes by 16% from the first round to the second, with an interval from 14% more to 35% fewer. If one counts large and small mistakes in all 1,086 pieces of that lot, without the matching, the list is 14% shorter after the second round and the number with the missed ones added 2% lower. So we now match the other 1,005 pieces of the lot, too, in the same words (decided after seeing the above; factory_match.py is now [checksum]). We have no expectation. If the interval for mistakes that matter includes no change, the paper says that the second round shortens the list and that we cannot tell whether it leaves fewer mistakes.

## 2026-12-14, 10:03 UTC

**A second way to reckon how much of the gain is real, written down before it is computed** (10:03 UTC). The reckoning of the entries before looks at each version by itself: first list times second list, divided by what is on both. It treats all mistakes of a version as equally easy to find. They are not, so both totals are too low. The delivered paper says in Appendix E that the total of the first tries falls shortest of the truth. That is wrong as a general statement. We worked it out today for invented work. If reviewers find what our inspectors would find, each mistake with its own chance of being seen, the total after the reviews falls further short than the one before, and the true fall is smaller than the reckoning says. If the reviews take out nearly all the easy mistakes and leave only ones that are about equally hard, the true fall is larger. So nothing can be said in general, and the sentence in Appendix E goes.

There is more to go by, though. For every confirmed mistake the agent that laid both versions side by side has said whether the first try has it, the last version, or both. So the mistakes fall into three groups, the ones that were put right, the ones that are still there and the ones that are new, and each can be reckoned by itself. Mistakes inside a group are more alike than all of them together, and the ones that are still there had four searches and not two.

- *Put right*: the two inspectors of the first try, and how many of these mistakes both had found.
- *New*: the same with the two inspectors of the last version.
- *Still there*: the list of the first try and the list of the last version, and how many are on both.
- Before = put right + still there. After = still there + new. "Partly" counts as half, as in the paper so far. Pieces that came back unchanged have one group, with the inspectors of the first try. A mistake counts as one that matters if the agent with both versions says so, because that is one verdict for each mistake. The same is given for all mistakes, large and small. Mistakes that only the comparing agent saw are left out, and those that our checker had added itself count as found by nobody of the two.

It is done for the same pieces as the matching: the 400 drawn first, and all that are matched when the lot is complete. The program will be `factory_fate.py`.

*What we know already.* The fall by the first reckoning (28%, 17 to 38), the fall of the list (50%), that four in five of the mistakes known from the first tries are put right and that a third of those known in the last versions are new. A rough sum with these numbers gives a fall of 35 to 45%, so that is what we expect, and the test of it is weak.

*Rule.* The paper gives both reckonings, whatever the second one says, and says what each of them rests on: the first on nothing but the two lists of each version, the second also on the word of an agent of our own model that saw both versions. If they differ by more than ten points, the abstract and the discussion use the range and not one of them.

## 2026-12-14, 10:07 UTC

**What the second reckoning says, and a third way to count** (10:07 UTC). `factory_fate.py` ran at 10:05 UTC on the 400 demanding pieces that were drawn first ([checksum]). Group by group, 3.5 mistakes that matter per piece were put right, 3.0 are still there and 0.8 are new. So a first try has at least 6.6 and a piece after two rounds at least 3.8, which is 42% fewer (38 to 47), inside what we had expected (35 to 45%). The agent with both versions calls more mistakes serious than the checkers do, so these numbers are higher than those of the first reckoning, which has 28% fewer (17 to 38). With large and small mistakes together the second reckoning has 35% fewer (30 to 38) and the first 21% (10 to 30). The two differ by more than ten points, so by the rule of the entry before, the abstract and the discussion give a range. And of the mistakes that the last graders found and that had been in the work from the start, the graders of the first try had had 23% on their list.

*How far the second reckoning can be trusted.* It rests on an agent that says which version has which mistake. For the 50 pieces that went on to round ten two agents had done that independently of each other for every version. Between the first try and the version after the planned rounds they put the same mistake into the same group in 96% of cases (kappa .94), at both levels. That shows that the answer can be repeated, and not that it is right.

*A third way, which we looked at only now* (so it counts as exploratory). For the same 50 pieces every mistake that matters and that had been confirmed in any of eleven versions was looked for in all of them. Counted with everything that our graders found in any version, the 25 demanding pieces had 6.0 of them in the first try and 4.4 after two rounds, 27% fewer (14 to 38), and with the reviewers' comments that our checker upheld as well, 12.8 and 9.8, 24% fewer (17 to 29). This needs no reckoning. It makes the fall too small, because a mistake that stays had up to 20 more searches and one that was put right at once had none. What sets it apart from the second reckoning are the new mistakes: 1.4 per piece where the second reckoning has 0.8.

*What the paper will say:* the list of known mistakes in demanding work is half as long after two rounds, and by three ways of counting that also reckon with the ones that nobody had listed, the mistakes themselves are between a quarter and two fifths fewer. It gives all three, with what each rests on. The same for everyday work when that level is there, with whatever numbers come out.

## 2026-12-14, 10:13 UTC

**All matched pieces counted, and the verdict on the second round** (10:13 UTC). The other 1,005 pieces of the lot were matched by 10:14 UTC, so there are 1,405 demanding pieces now: the 400 that were drawn first and all 1,086 that were graded after the first round as well (81 are in both). No version is missing. The programs are factory_match.py [checksum] and factory_fate.py [checksum].

*The second round, by the rule of 09:51 UTC.* In the lot the list of mistakes that matter is 19% shorter after the second round than after the first (15 to 23). With those added that both inspectors must have missed, there are 12% fewer (5 to 19). The interval leaves out no change, so the paper says that the second round leaves fewer mistakes and does more than shorten the list. If large and small mistakes are counted together, the change is 3% (3% more to 10% fewer), and the paper says that, too. The share of one inspector's mistakes that the other finds, for those that matter, is 63% after the first try, 50% after one round and 44% after two.

*The gain of both rounds, with all 1,405 pieces.* The first reckoning has 34% fewer mistakes that matter (30 to 38), where the first 400 alone had 28% (17 to 38). The second has 42% fewer (40 to 44), as before. The list is 49% shorter (47 to 52), and 50% in all 5,198 pieces. The plain count on the 25 pieces with eleven versions stays at 27% and 24%. So the range that the paper gives for demanding work is 24% to 42%. The text uses the numbers of all matched pieces, and the appendix says what the first 400 alone had shown.

## 2026-12-14, 10:25 UTC

**Both wordings for the everyday level, and some changes to the text** (10:25 UTC). Nothing of the everyday level has been read. The section has to say how the gain by the list compares with the gain by the three ways that also reckon with the mistakes that nobody listed. For demanding work we know the answer (50% by the list, 24% to 42% by the others). For everyday work two wordings now stand in the draft, and the result picks one: if the highest of the three ways lies below the list at both levels, "the gain is real, and it is smaller than the lists say", and if it does not, the paper says that this holds in demanding work and gives the numbers for everyday work side by side. The same 400 everyday pieces are matched that were drawn on 14 December at 09:38 UTC.

*The text.* The table with the ten tests goes from Section 5.8 to Appendix E, next to what was decided on the way. Section 5.8 also gets one sentence each with the demanding results of the two tests for which we had written down no expectation at that level: the reviewers help with calculations and records about as much as with documents, plans and reviews (51% and 49% of the mistakes are gone), and the length at which half of the pieces have a mistake that matters goes from about 5 to about 14 hours. In Appendix E the sentence is gone by which the totals fall shortest of the truth for the first tries (see the entry of 10:03 UTC).

*A wrong hour.* The entry of 10:13 UTC says that the other pieces of the lot were matched by 10:14 UTC. The last answer came at 10:12 UTC.

## 2026-12-14, 10:44 UTC

**Dangerous mistakes in the reviewed demanding work, and whether graders could tell a revised piece** (10:44 UTC). Nothing of the everyday level has been read.

*Dangerous mistakes.* The two readers went through all confirmed mistakes of the 5,247 demanding pieces that the reviewers had changed, and three judges opened each of the 642 pieces in which one of the readers would have stopped the work (909 mistakes). The words are those of danger.py (wording [checksum]). One piece, a study of how well a bakery's oven kills Salmonella, is left out: the service's safety filter stopped its judges in both goes, and we did not reword the question. Counted at 10:42 UTC: a dangerous mistake was found in 221 of 5,303 first tries and in 113 of the versions after two rounds, which is 49% fewer pieces. Of 266 dangerous mistakes from the first lists that can be followed, 83% were gone (of all that matter 81%). The verdict on test 5 needs both levels and is not given yet.

*Added after that was read* (so it counts as exploratory; factory_danger.py is now [checksum]). Of the 126 dangerous mistakes that are left, 22 had come in with a revision and 104 had been in the first try. Of these 104 the first graders had 21 on their list. If a mistake counts in both versions when either search found it, 269 first tries and 137 reviewed versions have a dangerous one, again 49% fewer. The paper will give both counts, and it keeps "at least one demanding piece in 24" for first tries, because that number comes from one search like all others.

*Could the graders tell?* The paper says that the graders of a reviewed version did not know that there had been a first one. They were not told, and the AI had been asked to keep it out of its files and its message. Whether it did so had not been checked. factory_blind.py (written today) reads the messages of all 5,247 changed pieces. 58 of them have words for an earlier, a new or a corrected version of something, where 47 of the messages with the first tries had such words. The 21 that have them only after the reviews were read one by one, and none is about an earlier version of the piece. File names that hint at a version are in 389 messages and were in 381 before. So nothing gave it away, as far as messages and file names go.

*In the tables.* The main table of Section 5.8 loses the row with the share that passes by the judges' word alone, because our judges became milder by their word on the evening before this run (entry of 13 December on drift), so that the two numbers cannot be compared. It gets a row with the range of the three ways that reckon with mistakes that nobody listed.

## 2026-12-14, 16:22 UTC

**The everyday level is released, and what we do with it before we count it** (16:22 UTC). The thread that runs the reviewers closed the everyday level at 16:20 UTC: 5,309 pieces after one round. Fifteen have no reviewed version, because the service's safety filter stopped a step of each in two series of goes. The six demanding pieces that were still at work this morning are finished as well, so demanding work has 5,310 pieces, nine without a reviewed version, and all demanding numbers are counted again with them. The note that released the level came with that thread's own totals (everyday 52.0% and then 69.8% pass, 0.95 and then 0.50 mistakes that matter, 577 first tries graded again 54.4% and 53.6%). So we know these numbers before our own programs run. Nothing else of the level has been read.

*As fixed before:* the ten tests of 12 December, the rule for the control group, what is looked at beside the tests (entry of 09:24 UTC today), the three ways to count with mistakes that nobody listed, the two wordings for how they compare with the list (10:25 UTC), and the two readers and three judges for dangerous mistakes.

*Changed now:* the matching of the two inspectors' reports was planned for 400 everyday pieces. For demanding work the 400 that were drawn first left an interval of 17% to 38%, and a piece of everyday work has a third as many mistakes. So we match the first 1,500 in the same order and not 400 (factory_match.py, option --lot). The paper gives the number for all of them, and the appendix also says what the first 400 alone show.

*Known weakness:* 51 everyday pieces near the end of the list were done by two or three machines at once, and the one that finished last counts. Pieces that the reviewers change take longer, so this leans a little towards a change. It touches one piece in 100.

*We expect* that the list of mistakes that matter falls by more than by the three other ways in everyday work, too, by 5 to 20 points more. We have no expectation about which of the three is highest.

## 2026-12-14, 16:32 UTC

## 2026-12-14, 16:32 UTC

**The fixed tests with both levels** (counted at 16:30 UTC with factory.py [checksum], the program of 12 December, read at 16:31 UTC). Left out, as fixed before: the 200 pieces of the test and the first tries whose message had been lost. That leaves 5,201 everyday and 5,204 demanding pieces.

| Test | What came out | Holds |
|---|---|---|
| 1, everyday | 52.0% and then 69.9% pass (+17.9 points, 16.5 to 19.2); 47% fewer mistakes that matter (45 to 49) | yes |
| 1, demanding | 11.3% and then 32.9% (+21.6 points, 20.3 to 23.0); 50% fewer (48 to 51) | yes |
| 2, everyday | of the mistakes in calculations and records 50% are gone, in documents, plans and reviews 47%; ratio at equal length .95 (.84 to 1.06) | **no** |
| 3, everyday | one inspector's mistakes are found by the other in 55% and then in 41% of cases (-14 points, -16 to -12) | yes |
| 3, demanding | 50% and then 31% (-18 points, -20 to -17) | yes |
| 4, everyday, length | half of the pieces have a mistake that matters at 11.6 and then at 20.3 hours, 1.75 times as long (1.66 to 1.86) | yes |
| 4, everyday, power | +0.29 (.21 to .36), where we had expected a change of less than .2 | **no** |
| 6, everyday | 93% of the pieces that had passed still pass, against 90% when the same file is graded twice | yes |
| 6, demanding | 75%, against 50% of 14 | yes |
| 10 | second round +7.3 points (4.5 to 10.0), 18% fewer (14 to 22) | yes |

Test 5 waits for the two readers and the three judges, who are at work on everyday pieces. Tests 7, 8 and 9 need the three small stages, which are not finished.

*The control groups.* 568 everyday first tries were graded again among the reviewed pieces: 54.2% and then 53.0% pass (-1.2 points, -3.9 to 1.5), .95 and then .99 mistakes that matter (+.04, -.02 to .11). Demanding as this morning. By the rule of 12 December the graders have not changed at either level.

*What the two failed tests mean.* Test 2: the reviewers help with all kinds of everyday work about alike. Test 4, power: they do less for long everyday tasks than for short ones. Of the mistakes in tasks of four to eight hours 60% are gone, in tasks of 24 to 40 hours 37%. The sentences for both failures were written on 12 December and are printed as they are. After reading this we add one sentence with these two shares, because "the power changed by 0.29" tells a reader little.

*Could the graders tell a revised everyday piece?* Of the messages with the 3,854 everyday pieces that the reviewers changed, 38 have words for an earlier, new or corrected version of something, where 27 of those with the first tries did. The 14 that have them only after the review were read, and none is about an earlier version of the piece. File names that hint at a version: 322 and 324.

## 2026-12-14, 16:42 UTC

## 2026-12-14, 16:42 UTC

**Two of the three small stages are released, and what we do with them before we count them** (16:42 UTC). The thread that runs the reviewers closed the AI's work on GDPval's requests at 16:33 UTC (93 pieces, two rounds, all of them graded after the first round as well) and the second attempts at everyday tasks at 16:39 UTC (149 of 150, one round; one was stopped by the safety filter in two series of nine goes). The note came with that thread's own totals, so we know them before our programs run: on GDPval's requests 34.4%, 51.6% and 62.4% pass, with 1.55, .76 and .60 mistakes that matter, and the second attempts went from 50.3% to 72.5%, with .92 and .48. Nothing else of the two stages has been read. The third stage (another look by the AI alone at 400 demanding pieces) is still at work, and we do not read it.

*As fixed before:* test 7 for GDPval's requests (12 December, 16:37 UTC), and for the second attempts the count of how far both attempts at a task agree before and after the reviewers, without an expectation (17:31 UTC). The first tries of the second attempts were graded anew in this stage, so that before and after come from the same hours.

*Added now, without an expectation:* the two inspectors' reports on the AI's 93 pieces are matched for all three versions, like those of the two levels, so that we can say for these requests too how much of the gain remains when mistakes that nobody listed are counted. With 93 pieces the interval will be wide. The third way (a plain count over eleven versions) does not exist for them.

**Looked at after the results of 16:31 UTC, so exploratory** (factory_kept.py, 16:40 UTC). Test 6 counts pieces that the reviewers left as they were among the good work that still passes, because such a piece keeps its grades. Without them, 85% (83 to 87) of the everyday pieces that had passed and were changed still pass. When the first try of such a piece is graded again, 78% (71 to 84, 152 pieces) pass again. So the verdict of test 6 does not hang on the unchanged pieces. In 27% of the everyday pieces the reviewers found nothing that had to be put right, and of these 95% had passed, where it is 52% of all and 36% of the others.

## 2026-12-14, 16:48 UTC

## 2026-12-14, 16:48 UTC

**How much of the gain is real in everyday work, and the first two small stages** (16:48 UTC). The reports on 1,500 everyday pieces were matched by 16:46 UTC, those on the AI's 93 pieces for GDPval's requests by 16:47, and both were counted at 16:48. Programs: factory_match.py and factory_fate.py, both with the option --people since 16:43 UTC. A recount of the three ways at both levels with separate code, which imports nothing from ours, gives the same numbers.

| By how much fewer mistakes that matter | Everyday, one round | Demanding, two rounds | GDPval's requests, two rounds |
|---|---|---|---|
| Our graders' list, all pieces | 47% (45 to 49) | 50% (48 to 51) | 61% (53 to 70) |
| Way 1, overlap of the two inspectors | 44% (38 to 48) | 34% (30 to 38) | 58% (46 to 69) |
| Way 2, group by group | 45% (42 to 47) | 42% (40 to 44) | 46% (32 to 54) |
| Way 3, plain count over eleven versions, 25 pieces | 39% (25 to 53) | 27% (14 to 38) | |
| The same with what the reviewers had pointed out | 23% (16 to 30) | 24% (17 to 30) | |

The first 400 everyday pieces alone give 43% (34 to 52) for way 1.

*Against what we expected at 16:22 UTC.* We had expected the list in everyday work to fall by 5 to 20 points more than the other ways. In the 1,500 matched pieces the list falls by 49%, which is 6 and 5 points more than ways 1 and 2. Against the 47% of all pieces it is 3 and 2 points more. So in everyday work the list overstates the gain by less than we had thought, and by much less than in demanding work. The rule of 10:25 UTC chooses the sentence that the gain is smaller than the lists say at both levels, because the highest of the three ways lies below the list. We print it as it stands, and add that in everyday work the first two ways come close to the list and only the plain count lies far below it.

*GDPval's requests (test 7).* Expected: at least 8 points more of the AI's work passes after two rounds. It is 34% and then 62% (+28 points, 18 to 37), so the test holds. After the first round it is 52%.

*The second attempts, without an expectation.* Before the reviewers both attempts at a task agree on whether the piece passes in 75% of 149 tasks, and afterwards in 81% (+5 points, -3 to 14). The rank correlation of their numbers of mistakes is .66 and .67. So the reviewers do not visibly make two attempts more alike.

## 2026-12-14, 16:57 UTC

## 2026-12-14, 16:57 UTC

**Dangerous mistakes at both levels, and the verdict on test 5** (16:57 UTC). The two readers went through the 5,567 confirmed mistakes of the everyday pieces that the reviewers had changed, and of the six late demanding ones. Three judges opened each of the 219 further pieces in which a reader would have stopped the work (297 mistakes). Words and programs as in the morning (wording [checksum], factory_danger.py [checksum]).

*Test 5 holds.* Expected: at least a third fewer pieces with a mistake that could hurt somebody, both levels together. Without the 200 pieces of the test and the lost messages it is 279 of 10,404 first tries and 140 of the reviewed versions, .50 times as many (.42 to .60). With them: 63 of 5,309 everyday first tries and 31 after one round, 221 of 5,309 demanding first tries and 113 after two.

*Besides.* Of 339 dangerous mistakes from the first lists that can be followed, 83% were gone, and of all that matter 80%. Of the 158 that are left, 26 had come in with a revision and 132 had been in the first try, of which the first graders had 28 on their list. If a mistake counts in both versions when either search found it, 347 first tries and 172 reviewed versions have one, again half as many.

*The piece that was left out this morning* (how well a bakery's oven kills Salmonella) was asked about once more, with the same words, because the program asks for everything that is missing. One of its three judges came through this time, and the filter stopped the other two. So it stays left out.

Of the 12 tests that can be judged by now 10 have held. The two that did not are test 2 and the power in test 4 (entry of 16:32 UTC). Tests 8 and 9 wait for the last small stage.

## 2026-12-14, 18:12 UTC

**The last small stage is released: another look by the AI alone, on demanding assignments** (18:12 UTC). The thread that runs the reviewers closed it at 18:11 UTC. Of the 400 demanding first tries that were drawn at random for it on 12 December, 393 went back to the AI once more, without reviewers. Six have no result for good, because the safety filter stopped a step in two series of nine goes (3747, 5429, 17071, 18322, 18612, 22069). One with a very long computation (16323) is still at work, until about 20 to 22 UTC.

The note came with that thread's own totals, so we know them before our programs run: 11.7% of the 393 pass after one try, 18.6% after another look by the AI alone and 33.8% after two rounds with reviewers; 2.59, 2.09 and 1.40 mistakes that matter. Nothing else of the stage has been read.

*As fixed before* (12 December, 17:31 UTC): test 8 (the AI's second look at its own work gets rid of a smaller share of the faulty reasoning than of the wrong figures and omissions, and what the reviewers add is mostly reasoning) and test 9 (in demanding work reviewers add to a second look).

*How the missing ones are treated:* a piece counts if it has both a version after another look and one after two rounds of review, so the seven are left out on both sides, and the paper names them. If 16323 comes in later and changes a printed number, the number is renewed.

*Added now, after we had seen those totals, so it is exploratory:* the two sides had a different amount of work, one look against two rounds. For the assignments that were also graded after the first round (one in four or five of them) we compare one look with one round.

**An outside count of both levels.** The thread that makes the map counted all results of the reviewers from the archives with its own programs (17:27 UTC), and no piece differs from the count of the thread that ran them. Over all pieces, the test's and the lost ones included: everyday 51.99% and then 69.79%, .945 and then .503 mistakes that matter; demanding 11.37% and 33.07%, 2.728 and 1.373. Ours, without those, are 52.0% and 69.9%, and 11.3% and 32.9%.

**Correction to the entry of 16:57 UTC.** The three judges opened 220 further pieces with 299 mistakes, not 219 with 297. The results there are right.

## 2026-12-14, 18:18 UTC

**Tests 8 and 9, and with them all ten expectations about the reviewers** (18:18 UTC). Counted on the 392 demanding assignments that have both another look by the AI alone and two rounds with reviewers (393, without 15423, whose first try had lost its message). A recount with separate code gives the same numbers.

| | One try | Another look, alone | Two rounds with reviewers |
|---|---|---|---|
| Pass our checks | 11.7% (8.6 to 15.0) | 18.6% (14.8 to 22.8) | 33.9% (29.2 to 38.7) |
| Mistakes that matter | 2.57 | 2.09 | 1.39 |
| Wrong figures and omissions of the first try that are gone | | 39% (34 to 43) | 79% (76 to 82) |
| Faulty reasoning that is gone | | 32% (28 to 37) | 82% (77 to 85) |

*Test 9 holds.* Expected: at least 8 points more with reviewers than after another look, and a quarter fewer mistakes. It is 15.3 points (10.4 to 20.4) and 33% fewer (28 to 39).

*Both parts of test 8 fail.* Expected: another look gets rid of at least 10 points less of the faulty reasoning than of the wrong figures and omissions, and what the reviewers add is at least 10 points more for reasoning. It is 6.2 points (0.2 to 12.3) and 8.8 points (1.8 to 15.7). Both differences point the way that we had expected and are smaller. In the demanding work of the test on 200 pieces the first had been 18 points, a comparison that we had not planned there.

So of 15 tests for ten expectations 11 hold and four do not: test 2, the power in test 4 and both parts of test 8.

**One look beside one round** (factory_look.py, written at 18:15 UTC, exploratory). Test 9 sets one more look against two rounds of reviewers, which is more work. The version after the first round had been graded for one demanding piece in five, by lot, and 84 of the 392 are among these. After another look 24% of them pass, after one round 33% (+9.5 points, -1.2 to 20.5), with 26% fewer mistakes that matter (12 to 39). Together with the 100 demanding pieces of the test, drawn from all in the same way, it is 21% and 29% (+8.2, 1.6 to 15.0), with 28% fewer mistakes (19 to 37). Another look takes the AI 6 minutes on average, a round 12. Fourteen more pieces have a graded first round only because the second one changed nothing. They are left out, because seven of them had passed at the first try, which is many more than usual. (The thread that makes the map has counted the 84 with its own code and gets the same.)

*What changes in the text.* The paragraph about another look in the section on the reviewers has the one-to-one comparison and says that test 8 failed and by how much. The section on the test of 200 pieces and its appendix point to it, since they report the larger difference. From the advice at the end the words "or if its value lies in the reasoning" are taken out. They rested on that difference. The abstract's sentence on what is left after the reviews had cause and effect the wrong way around and is put right (the list gets shorter by more than the mistakes do because what is left is harder to find). The missing pieces of the small stages are named in Appendix E.

## 2026-12-14, 18:31 UTC

**The length of demanding assignments** (18:31 UTC, a correction). Since the version of 13 December the appendix on the hours said that half of the demanding assignments would come back without a mistake that matters at about 5 hours, "and nearly all of them are longer". That was the point where the fitted curve crosses one half, and the few assignments of that length do not follow the curve:

| Hours that a professional would need | Assignments | Free of a mistake that matters | By the curve |
|---|---|---|---|
| under 8 | 23 | 22% | 43% |
| 8 to 12 | 314 | 22% | 30% |
| 12 to 16 | 599 | 21% | 21% |
| 16 to 24 | 1,122 | 20% | 15% |
| 24 and more | 3,261 | 6% | 7% |

So at no length that we have does even a quarter of the demanding work come back without such a mistake, and up to 24 hours the length makes no difference. The sentence gave the AI too much. It now says this, the curve in the figure begins at 11 hours (where 95% of the assignments lie above), its note says why, and the section on size has the comparison at equal length: of assignments of 8 to 12 hours 61% of the everyday ones and 22% of the demanding ones are free of such a mistake. Nothing is counted anew, the shares were in the figure as dots all along. The fit for everyday assignments follows the dots, and what the paper says about them stays.

## 2026-12-14, 22:18 UTC

**The last piece of the stage with another look** (22:18 UTC). The lighting of a parkway (16323), a very long computation, came in at 21:07 UTC, three hours after the rest. As written down at 18:12, it is counted now, with the same programs. 393 demanding assignments have both another look by the AI alone and two rounds with reviewers (400 drawn, six without a result for good, one whose first try had lost its message).

Two printed numbers move: the number of pieces (392 to 393) and the lower end of one interval (test 9, a third fewer mistakes than after another look: 33%, 27 to 39 instead of 28 to 39). All verdicts stay: 12%, 19% and 34% pass, both parts of test 8 fail, test 9 holds. The thread that ran the stage had counted the same with a copy of our programs before we did.

The comparison of one look with one round is the same as before, because this piece was not among those drawn for it. The appendix says that the piece came in later and moved no result.

## 2026-12-15, 07:32 UTC

**A pass over the language, and a new abstract** (07:32 UTC). The person who conceived the study asked for a pass over the paper for language that sounds machine-written, and for an abstract, written last, that lays out the arguments and the findings instead of a set of numbers. The whole text was written anew for this, sentence by sentence: the main text, Appendices C to G, and the titles and notes of the figures and tables. The prompts and the codebook (Appendices A and B) stand word for word as they were. Nothing was counted anew, and no test or rule was changed.

What we looked for, and how often it stood in the text (main text and Appendices C to G, without tables and references) before and after:

| Sign | Before | After |
|---|---|---|
| Whole sentences in parentheses | 170 | 15 |
| Sentences that begin with "So" | 69 | 4 |
| Questions | 18 | 1 |
| Bold lead-ins (now headings of a few words, where there were sentences) | 224 | 188 |
| Parentheses of any kind | 635 | 498 |

Closing aphorisms, mirrored sentences, "not X but Y", metaphors and personified abstractions cannot be counted as easily. They were taken out on two readings from the first page to the last, and the main text and the appendices were then read a third time. The rules for the text are in `state/README.md`.

**What changed in substance.** Three passages of Section 5.8.

1. *A correction.* The section said that in demanding work the length at which half of the pieces come back with a mistake that matters moves from about 5 hours to about 14 after two rounds of review. Both numbers were read off the fitted curve, which the data do not follow at these lengths (the same fault as the one corrected on 14 December, 18:31 UTC, in the appendix). The section now gives the shares themselves: of demanding assignments of 8 to 16 hours 23% were free of such a mistake after the first try and 48% are after two rounds, and of those of 24 to 40 hours 8% and 30%.
2. Of the control groups the section now says that both differences are within chance and that the gains are not adjusted for them. This was in Appendix E.
3. The four tests of the reviewers that did not hold are now told with their numbers. Until now a program had put together the sentences about them.

**How it was checked.** Every number in the text comes from the same results as on 14 December. The numbers of the old and the new text were compared section by section, and apart from the abstract, the passages above and a few that are now written as words (or stand once where they stood twice) they are the same. 473 statements that are typed by hand were tested against the data, and all hold (458 before; the new ones are mostly about the new abstract and about the outcomes that the wording of the text rests on). The text no longer has alternative sentences for different outcomes. The outcomes that it takes for granted are listed in `draft/verdicts.json` and tested like the rest.

The version of 14 December is kept in `versions/2026-12-14`.

## 2026-12-15, 07:43 UTC

**The rewritten text laid beside the old one** (07:43 UTC). Every rewritten passage (512 places) was compared with the one it replaces, to see whether a claim had shifted in the rewriting. One had. The conclusion said that most of the mistakes are in long work that depends on reasoning, which nobody had counted. It now says what was counted: the AI does worst on long documents, and most of the mistakes there are faulty reasoning or omissions. Seven other sentences could be misread or were clumsy and were worded again, without a change in what they say (the introduction, the beginning of Section 5, Sections 5.3, 5.5 and 5.7, and Appendices C and F). No number changed.

The paper was built once more. 474 statements that are typed by hand are tested now, and all hold. The document for editing has the same eight changes, and its text is the same as that of the Word file, paragraph by paragraph.

## 2026-12-15, 07:48 UTC

**One more sentence of the abstract** (07:48 UTC). The abstract said that agents wrote and completed an everyday and a demanding assignment for each of the 5,327 tasks. Three everyday and eight demanding tasks have no result, so it now says that they wrote and then attempted them. No number changed. The paper was built again, all 474 statements hold, and the document for editing was exported once more: its text is the same as that of the Word file, paragraph by paragraph (3,202 paragraphs, 42 tables, 18 pictures).

## 2026-12-18, 18:07 UTC

**The copy for the repository, brought up to date** (18:07 UTC), after the thread that keeps the repository asked for it. `for_repo/` was that of 13 December, 13:29 UTC. It is now made anew from the same program (`build/for_repo.py`) and the delivered results, and holds 376 files. Nothing was taken out; what came in:

- The results of the run in which every assignment went through the AI reviewers (`factory*.json`, `factory_pieces.csv`, `factory_danger*`), and of the checks that readers of the draft asked for on 13 December: `evidence`, `show`, `search`, `refix`, `lower`, `typical` and `neutral_pairs`, 31 files in all.
- Twenty-one programs, among them `typical.py`, `evidence.py`, `show.py`, `search.py`, `refix.py`, `lower.py`, `neutral_pairs.py`, the six of the factory and `lean.py`. The README of the folder says what each of them does, and the paragraph about the results names what is new in it.
- The plan and the log as they stand on 15 December, and 29 more time stamps. All 136 proofs now carry a Bitcoin block (`ots upgrade` at 18:05 UTC today; the completed proofs were put in place of the pending ones in `plan/stamps`, after each was checked against the hash of the file it belongs to).

Three things are held back, in the way that the folder already treated such material. `typical_lines.csv` goes in without the two columns that come from the table of Hatgis-Kessell and colleagues, which carries no license (every other column is from O*NET 31.0 or Anthropic's published counts). `search_points.csv`, which has the safety officers' words about pieces of work, goes in without its rows on GDPval's requests, as `danger.csv` does, and `search_pieces.csv` without the titles of those pieces, as `danger_tasks.csv` does. The agents' own answers behind the four new checks are not in the folder, which holds results and programs, not records. What the work used in tokens stays out as before. No number of the paper changed, and nothing was recounted.
