# The run: choosing the tasks, writing them, doing them, grading them

[Front page](../../README.md) · [all the programs](../README.md) · [what was changed in them](CHANGES.md)

These are the programs of the study itself, in the order of the work: they turn the O*NET workbooks into the list of computer tasks, have an AI author write each assignment with its files, have another AI do the work, and have inspectors, a checker and judges grade it. Then the second grading with the AI's covering note, the rule for "no human effort needed", and the tests of the graders: work done twice, hurried and spoiled versions, planted mistakes, and the professionals' work from GDPval through the same graders. The prompts are also in [`prompts/`](../../prompts/README.md) as plain text, in the order they were used.

**Not here.** `gdpval.json` is not here: it holds the 220 requests of GDPval word for word, which have no licence. `gdp_pick.py` writes it again from the public file. Older versions, the pilot, the programs that watch the machines and one-off repairs are left out as well; so are the ledgers in which each agent's own numbers were kept.

## The programs

- [`adjudicate.py`](adjudicate.py) — Stage 0b: a third coder settles the statements the first two coded differently.
- [`agree.py`](agree.py)
- [`classify.py`](classify.py) — Stage 0: sort every O*NET task.
- [`final.json`](final.json)
- [`finalize_sort.py`](finalize_sort.py)
- [`onet.json`](onet.json)
- [`order.json`](order.json)
- [`order.py`](order.py) — Order of work for the full run. Pilot tasks come first, then one task from every job, then a second from every job, and so on, jobs shuffled each round. Wherever the run stops, what is done is a fair spread over jobs.
- [`partly.py`](partly.py) — How a task that is partly computer work splits: what can be done alone at a computer, what cannot, and which share of the time the first part takes. Three coders, each alone; the middle share counts.
- [`prep.py`](prep.py)
- [`audio.py`](audio.py) — A short MP3 from a score (MusicXML, MIDI) or a sound file.
- [`common.py`](common.py) — Shared helpers: run one headless agent, log what it used.
- [`diskguard.py`](diskguard.py) — Keep one agent from filling this machine's disk for all the others. Looks every 3 seconds. When less than 3 GB are free, it stops the one agent whose private copy of the disk is the largest, if that copy is over 5 GB. Only agents started by this machine's own programs are ever stopped; the program …
- [`diskstep.sh`](diskstep.sh) — One step for every helper machine (2026-12-11, 18:10Z). Nothing at work is stopped: the everyday run and the paper's repeats go on as they are. 1. Agents of the demanding run get a cleaner box: nothing new at the top of the disk, an empty /home, their own /run (common.py). Only that program starts …
- [`everyday.py`](everyday.py) — The everyday assignments: what the author agent is asked for in the full run. An assignment is an ordinary piece of the job's real work, with no traps.
- [`go.sh`](go.sh) — start (or restart) this machine's part of the everyday run in the background.
- [`go3.sh`](go3.sh) — start (or restart) this machine's part of the demanding assignments in the background, beside the everyday run.
- [`inspect_prompts.py`](inspect_prompts.py) — Second grading design: two inspectors hunt for faults, then a referee checks every fault they allege and sets the grade.
- [`judge3.py`](judge3.py) — The graders of the full run. Every agent here runs on claude-opus-5-6. Work by people (GDPval) and work by AI goes through exactly the same steps. 1. inspect: two inspectors, each alone, test the work and report mistakes. 2. check: one agent opens the files, throws out reports that do not hold, and …
- [`judge4.py`](judge4.py) — Time saved: the two questions behind the map's headline (since 2026-12-11; the author of the study asked for time as the outcome, with "no human effort needed" as a real result). Every agent is claude-opus-5-6. hours: three people who know the trade, each alone, see the request and its files and no …
- [`long_in.py`](long_in.py) — Put the long attempts (regrade/long, long2, long3 ...: six hours instead of 70 minutes, see notes/design_log.md, Dec 12, 13:10) in the place of the ordinary ones in run3. For each task whose long attempt is finished and graded: the ordinary result, if there is one, moves to run3/t_redo and s_redo …
- [`noresult.json`](noresult.json)
- [`prompts.py`](prompts.py) — Every prompt used in the study, in one place.
- [`restart.sh`](restart.sh) — stop this machine's part of the run and start it again with the code in this folder. Finished steps are kept.
- [`run2.py`](run2.py) — The full run on everyday assignments: assignment -> attempt -> two inspectors -> check of what they reported -> three judges; three estimates of a person's hours and three judges of what is left for a person to do (judge4.py) -> site record -> archive. Same machinery as run_all.py (queue, status …
- [`run_all.py`](run_all.py) — The full run: assignment -> attempt -> two inspectors -> referee -> site record -> archive, for one share of the tasks. Every finished stage leaves a file, so a stopped run picks up where it was. Finished tasks go to the shared folder as one archive each.
- [`seeds.py`](seeds.py) — Random settings for each assignment, so that 5,000 briefs do not all happen to the same few people in the same few cities.
- [`setup.sh`](setup.sh) — Prepare a fresh machine to take part in the O*NET run. Safe to run again.
- [`siterec.py`](siterec.py) — Turn one finished task into what the site shows: a small JSON record and a few page images.
- [`siterec2.py`](siterec2.py) — Turn one finished everyday task into what the site and the tables need: rec.json, a small picture and a few page images.
- [`standing.py`](standing.py) — Grading against people instead of against perfection. standing: one judge opens one piece of work and says how it compares with what experienced professionals hand in. side: one judge opens two pieces for the same request, not told who made them, and says which it would rather have received.
- [`tidy.py`](tidy.py) — Keep the machine responsive while agents work: long computations started by our agents give way to short commands, and runaways are stopped.
- [`views.py`](views.py) — Turn whatever a worker hands in into text and page images that a grader (and later the site) can read.
- [`watch2.sh`](watch2.sh) — wait while this machine works; ends early if a program stops, many tasks fail, or the account refuses calls.
- [`first.py`](first.py) — The first grading of a task that was graded again with the AI's message at hand (regrade.py keeps it in run2 and run3, s_nomsg). What was measured without the message has to be compared with it: the hurried and the spoiled versions (about2.py), the paper's repeats (twice.py), the judges from other …
- [`fix5.py`](fix5.py) — Asks the third question about time (judge5.py) for the pieces of work on a list: where the judges left nothing to do although a mistake that matters was confirmed, how long does it take to put that right?
- [`fixahead.py`](fixahead.py) — The third question about time (judge5.py), asked as soon as a task is graded and not only at the next version of the map. It looks every few minutes at the records that machines have finished and writes a list of its own for fix5.py: where the judges left nothing to do although a mistake that …
- [`fixlist.py`](fixlist.py) — Which pieces of work need the third question about time (judge5.py, fix5.py)? Those where the judges left nothing to do although a mistake that matters was confirmed.
- [`goall.sh`](goall.sh) — The everyday tasks graded again with the AI's message at hand (the author of the study's choice of 2026-12-12): this machine's part, in the background beside the demanding run.
- [`judge5.py`](judge5.py) — The third question about time (since 2026-12-12). A task counts as "no human effort needed" only if the judges leave nothing to do (judge4.py) AND the checker confirmed no mistake that matters (judge3.py, step 2). The author of the study agreed to this rule at 05:28Z. So where the judges leave …
- [`message.py`](message.py) — Does the message that came back with the files matter for the grading? (second pass over finished tasks, since 2026-12-11 13:00Z) The workers are told that their last message is read as the covering note. The graders do not see it (since 02:15Z, because the professionals' work has none). So where a …
- [`message/all_everyday.py`](message/all_everyday.py) — Give out the second grading of the everyday tasks, with the AI's message at hand, for all helper machines (the author of the study's choice of 2026-12-12 00:52Z: after the demanding tasks). Every everyday task whose request was a "no" is done again, whatever its first result was, except the 150 of …
- [`message/firstback.py`](message/firstback.py) — A task counts with its second grading only if its request, as it stands now, wants something said in the reply or leaves that open (yes, maybe in why.json). When a second machine replaced a task after it was read, the answer can change to "no" while the second grading is already under way. This …
- [`message/fixopen.py`](message/fixopen.py) — How many pieces on the list of the third question about time have no answer yet? prints: number, and which kinds
- [`message/goregrade.sh`](message/goregrade.sh) — grade again with the message, on this machine.
- [`message/merge_fast.py`](message/merge_fast.py) — The merge of regrade.py with several copies at a time (one at a time takes 40 minutes for 4,862 tasks). The same steps, the same order within a task: the first grading is kept in <from>/s_nomsg and t_nomsg, then the second one takes its place. Before anything is moved, every pair is compared: the …
- [`message/recheck.py`](message/recheck.py) — Some tasks near the end of a list were begun by several machines, each with its own assignment, and the last one to finish stands in the shared folder (found by the thread on m3, 18:52Z on 2026-12-11). The readers of round.py look at each task once, so what they said may belong to a version that …
- [`message/round.py`](message/round.py) — One round of the second pass for finished tasks that are new: read their records, ask, told, falls, and give out what has to be graded again.
- [`message/rounds.sh`](message/rounds.sh) — every 20 minutes: sort the requests of newly finished tasks and give out what has to be graded again (round.py). Ends by itself when /home/study/msg/stop_rounds is there
- [`regrade.py`](regrade.py) — Grade finished tasks again, this time with the message that came back with the files in the graders' folder (since 2026-12-11 13:00Z; which tasks: message.py). The assignment, the attempt, the hours and the hurried and spoiled twins stay as they are. The two inspectors, the checker, the three …
- [`time4.py`](time4.py) — Ask the two questions about time (judge4.py) for tasks that were finished before the run asked them itself (2026-12-11, about 03:50Z), and for the GDPval pieces.
- [`gdp.py`](gdp.py) — The human yardstick: real tasks with the work a professional handed in (OpenAI's GDPval), through the same grading as the run, beside AI attempts at the same tasks.
- [`gdp3.py`](gdp3.py) — The human yardstick: the graders of the full run (judge3.py) on GDPval tasks, for the professionals' work and for AI work done earlier (gdp.py).
- [`gdp_again.py`](gdp_again.py) — GDPval pieces by AIs graded again with the message that came back with the files (message.md), so that the comparison with professionals follows the same rule as the O*NET tasks since 2026-12-12 (asked for by the paper's thread). The nine requests that want something said in the reply have this …
- [`gdp_part.sh`](gdp_part.sh) — one part of the human yardstick (gdp.py).
- [`gdp_pick.py`](gdp_pick.py) — How the 98 comparison tasks were chosen from GDPval's 220 public ones (run once, 2026-12-11 00:33Z; saved here for the record). A task fits if (1) every file that came with it and every file the professional handed in is a format our tools can open, (2) the professional's deliverable is included …
- [`gdpget.py`](gdpget.py) — Keep a local copy of the finished gradings of the GDPval pieces.
- [`hours4.py`](hours4.py) — Are our estimates of a person's hours right? GDPval publishes no time for single tasks, but a summary for its 220 public ones (Table 3 of the paper: mean 9.49 hours, SD 13.75, min 0.5, quartiles 2.38, 5.00, 10.00, max 100), given by people in those jobs. Here three agents, each alone, estimate the …
- [`message/chain_twice.sh`](message/chain_twice.sh) — the second look at 150 everyday and then 150 demanding pieces (twice_msg.py): starts each part, keeps it going, and ends when both are complete. One copy at a time.
- [`message/final_rep.sh`](message/final_rep.sh) — the paper's repeats, once no machine has agents at work on them: read again what a second machine replaced later (recheck.py), sort the last requests, wait for the second gradings, put them in place
- [`message/fmodels.py`](message/fmodels.py) — every agent call of the factory in which another model than ours answered, from the logs copied to the shared folder; and whether that piece is among the finished ones.
- [`message/goplanted.sh`](message/goplanted.sh) — the test with planted mistakes, graded with the message (planted_msg.py), on this machine. Runs on after a restart when started again.
- [`message/gotwice.sh`](message/gotwice.sh) — grade 150 finished pieces once more (twice_msg.py), on this machine, at low priority: the long attempts come first. Goes on after a restart when started again.
- [`message/models.py`](message/models.py) — every agent call of the run in which another model than ours answered, from the logs copied to the shared folder
- [`message/rounds_rep.sh`](message/rounds_rep.sh) — the same as rounds.sh for the paper's repeats: sort the requests of newly finished ones and give out what has to be graded again. Ends by itself when both are complete (150 each) or /home/study/msg/stop_rounds_rep is there
- [`models.py`](models.py) — every agent call of the run in which another model than ours answered, from the logs copied to the shared folder
- [`offline.py`](offline.py) — What the writers of assignments and the workers asked the internet for after it was cut off for them (from 08:00Z on 2026-12-11, 3 a.m. Eastern, when every machine had the new code), from the ledgers that every machine copies to the shared folder. count() -> (runs since then, how many of them tried …
- [`panel.py`](panel.py) — Three judges decide how much each confirmed fault matters and how long it would take to put right.
- [`planted2.py`](planted2.py) — Which of the mistakes planted on purpose did the graders find? Only new ones are read.
- [`planted_msg.py`](planted_msg.py) — Do graders who have the AI's message still find mistakes that were planted on purpose? (asked for by the paper's thread on 2026-12-12; the 155 pieces of the first round were graded without the message) Takes new demanding tasks (after position 837 of order.json, graded once, with the message) …
- [`twice.py`](twice.py) — How much is luck? 150 everyday tasks drawn at random were done twice more for the paper: once by another agent on the same assignment ("again"), once with a newly written assignment ("new").
- [`twice_msg.py`](twice_msg.py) — Would the same work get the same answer from graders who look at it afresh? (planned on 2026-12-13, 07:55Z, for the method page and the paper; all earlier tests of this were made without the AI's message) Finished work is graded once more, with the same prompts and with the AI's message, exactly …
- [`twice_sum.py`](twice_sum.py) — Would the same work get the same answer from graders who look at it afresh? What came of twice_msg.py: 150 everyday and 150 demanding pieces, drawn at random, graded a second time from the start, with the same prompts and the AI's message. What is counted was written down before the first of these …
- [`long_go.py`](long_go.py) — The second group of demanding tasks that are attempted once more with more time (main thread, 2026-12-12). The first group is in regrade/long, the reasons are in its long_go.py and in notes/design_log.md (13:10 to 13:50 UTC). A task comes here when its attempt ran out of time in all five goes of …
