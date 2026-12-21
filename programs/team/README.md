# The team of AI reviewers, on every task

[Front page](../../README.md) · [all the programs](../README.md) · [what was changed in them](CHANGES.md)

Every task of the run was given back to the AI with a team of AI reviewers. These programs did that: they share the tasks out, run the reviewers, the revision and the fresh grading, and work out the figures. The grading programs under `run/` are the main run's own, so a new version is graded exactly as a first try was. The two data files they read, `onet.json` and `final.json`, are in [the run's own programs](../run/).

## The programs

- [`orders.py`](orders.py) — Makes order.json and plan.json for the stages of the factory. Run it once more when the main run is complete, so that tasks without a result are left out (the programs read the new files by themselves; places and marks stay).
- [`longlist.py`](longlist.py) — Keeps apart.json: which tasks of the factory are done with more time, and which wait.
- [`extras.py`](extras.py) — Makes the three small stages that the paper asked for (2026-12-12, 16:26Z). They come after the two large ones.
- [`factory.py`](factory.py) — The agentic factory on all tasks (the author of the study, 2026-12-12), after the test on 200 tasks in /mnt/shared/loop. Same steps, same prompts (loop_prompts.py, unchanged), same graders (run/, a copy of the run's own programs). For every piece: the finished first try is taken from the run, with …
- [`loop_prompts.py`](loop_prompts.py) — Every prompt of the side experiment "does the AI put its own mistakes right": the AI that revises its work, the two reviewers of the factory, and the comparison of two versions. The graders' prompts are not here: they are the run's own (judge3.py, judge4.py, judge5.py), unchanged.
- [`stream.py`](stream.py) — The run's own way to ask an agent (run/common.py, run_agent), with one change. For the agent that revises the work, and for nobody else. Why: if an agent has left a command running in the background and ends its turn, claude -p gives it a notice when that command ends. The agent answers the notice …
- [`long.py`](long.py) — The factory for tasks with very long computations: the same program (factory.py), prompts, model, effort, reviewers and graders. Only our own limits differ, and no agent is told of them, as everywhere else: 1. The AI that revises may take six hours at a stretch instead of 70 minutes, and has two …
- [`go.sh`](go.sh) — The factory on all tasks: one machine's part, beside the programs of the main run.
- [`long.sh`](long.sh) — The factory for tasks with very long computations, on the leading thread's machine (L2), beside nothing else.
- [`aside.py`](aside.py) — Pieces in which the AI put a file that was asked for outside output/ while it revised, so that the program did not keep it and the graders found it missing (seen by m10 on 2026-12-13: a reviewer says that a file is not for the person who gets the message, and the prompt says that output/ holds …
- [`drift.py`](drift.py) — Have the graders changed between the main run and the factory? Two looks that need no new grading. 1. The control pieces (one first try in 35, chosen before the start, graded again by the factory's graders beside the revised work): first grading against the new one. 2. Pieces by the hour of their …
- [`insight.py`](insight.py) — What the factory changes, for the report: by job family, by kind of mistake, what got better and what got worse.
- [`results.py`](results.py) — What the factory did on all tasks finished so far: first try beside the last version of the same pieces, paired.
- [`pools_all.py`](pools_all.py) — Shares the agents out among the stages of the main run AND of the factory: the map's own program (code/pools.py, unchanged) with the factory's stages added behind its own. Only ONE program of this kind may run at a time, on one machine.
- [`give.py`](give.py) — Gives a machine a number of agents in one stage, by hand. Meant for L2, the machine for long computations (long.py), which the program that shares out the agents does not know.
- [`hold.py`](hold.py) — Pauses the factory, or lets it go on, without touching the main run.
- [`steady.py`](steady.py) — Changes a plan.json so that the change stays. The program that shares out the agents (pools_all.py on m1) reads and writes the same files once a minute, and through the network folder it can see an older copy for some seconds. Seen on 2026-12-13 at 06:30Z: a number set by hand was gone a minute …
- [`again.sh`](again.sh) — Starts the waiting program of one stage again on this machine, so that it reads the settings of the stage anew. It does so only while that program has no agents. The other stages, their agents and the guards go on untouched, and no file is copied.
- [`wait.sh`](wait.sh) — Waits while this machine works for the factory. Ends early if a program stops, many pieces fail, or the account refuses calls.
- [`progress.py`](progress.py) — How far the factory is.
- [`run/run2.py`](run/run2.py) — The full run on everyday assignments: assignment -> attempt -> two inspectors -> check of what they reported -> three judges; three estimates of a person's hours and three judges of what is left for a person to do (judge4.py) -> site record -> archive. Same machinery as run_all.py (queue, status …
- [`run/run_all.py`](run/run_all.py) — The full run: assignment -> attempt -> two inspectors -> referee -> site record -> archive, for one share of the tasks. Every finished stage leaves a file, so a stopped run picks up where it was. Finished tasks go to the shared folder as one archive each.
- [`run/common.py`](run/common.py) — Shared helpers: run one headless agent, log what it used.
- [`run/everyday.py`](run/everyday.py) — The everyday assignments: what the author agent is asked for in the full run. An assignment is an ordinary piece of the job's real work, with no traps.
- [`run/prompts.py`](run/prompts.py) — Every prompt used in the study, in one place.
- [`run/inspect_prompts.py`](run/inspect_prompts.py) — Second grading design: two inspectors hunt for faults, then a referee checks every fault they allege and sets the grade.
- [`run/standing.py`](run/standing.py) — Grading against people instead of against perfection. standing: one judge opens one piece of work and says how it compares with what experienced professionals hand in. side: one judge opens two pieces for the same request, not told who made them, and says which it would rather have received.
- [`run/judge3.py`](run/judge3.py) — The graders of the full run. Every agent here runs on claude-opus-5-6. Work by people (GDPval) and work by AI goes through exactly the same steps. 1. inspect: two inspectors, each alone, test the work and report mistakes. 2. check: one agent opens the files, throws out reports that do not hold, and …
- [`run/judge4.py`](run/judge4.py) — Time saved: the two questions behind the map's headline (since 2026-12-11; the author of the study asked for time as the outcome, with "no human effort needed" as a real result). Every agent is claude-opus-5-6. hours: three people who know the trade, each alone, see the request and its files and no …
- [`run/judge5.py`](run/judge5.py) — The third question about time (since 2026-12-12). A task counts as "no human effort needed" only if the judges leave nothing to do (judge4.py) AND the checker confirmed no mistake that matters (judge3.py, step 2). The author of the study agreed to this rule at 05:28Z. So where the judges leave …
- [`run/seeds.py`](run/seeds.py) — Random settings for each assignment, so that 5,000 briefs do not all happen to the same few people in the same few cities.
- [`run/views.py`](run/views.py) — Turn whatever a worker hands in into text and page images that a grader (and later the site) can read.
- [`run/audio.py`](run/audio.py) — A short MP3 from a score (MusicXML, MIDI) or a sound file.
- [`run/siterec.py`](run/siterec.py) — Turn one finished task into what the site shows: a small JSON record and a few page images.
- [`run/siterec2.py`](run/siterec2.py) — Turn one finished everyday task into what the site and the tables need: rec.json, a small picture and a few page images.
- [`run/calm.py`](run/calm.py) — Keep the machine responsive while agents work: long computations started by our agents give way to short commands, and runaways are stopped.
- [`run/diskguard_run.py`](run/diskguard_run.py) — Keep one agent from filling this machine's disk for all the others. Looks every 3 seconds. When less than 3 GB are free, it first deletes working folders that nobody works in any more (an agent that ran out of time leaves its folder until it is asked again), and if there are none, it stops the one …
- [`run/clockguard.py`](run/clockguard.py) — Keeps this machine's clock right while agents work.
- [`lead/go_on.py`](lead/go_on.py) — One piece of the factory outside the lists, on any machine, with the program, the prompts, the graders and the rules as they are: either it goes on from where its machine gave it up, or it begins here.
- [`lead/second_goes.sh`](lead/second_goes.sh) — The second round of goes for pieces that the safety filter stopped (PLAN.md, "Seen while it runs", 8): the same question, the same model, the same nine goes, once more at the end of the stage. To be run on the machine that has the pieces.
- [`lead/end.sh`](lead/end.sh) — The end of a stage: every check and every table, one after the other, nothing is changed (no --do).
- [`lead/missing.py`](lead/missing.py) — Is a stage complete? Every task of its list must have its three parts (r, s, t), no more and no less.
- [`lead/twice.py`](lead/twice.py) — Pieces that two machines did at the same time (a mark in c/ reaches the others only after some seconds, so near the end of a stage it happens). The one that finishes last stands. This makes sure that its three parts belong together: r/<id>.json and s/<id>.tar must be those in t/<id>.tar.zst, which …
- [`lead/stale.py`](lead/stale.py) — Which finished pieces of the factory began from a first try that the run has replaced since? Near the end of the run two machines can do the same task (the last one to finish counts), and a long attempt takes the place of an ordinary one.
- [`lead/clocks.py`](lead/clocks.py) — clocks.py <stage>: are all durations in the finished records possible? Finds those that were measured while a machine's clock was set to another day (below zero, or longer than our own limits allow). Reads only. Looked at: secs of every revision, review and comparison, the date of the record, and …
- [`lead/others.py`](lead/others.py) — others.py: calls in which another model took part, or that the safeguards stopped, by piece, over all stages and machines. Reads only.
- [`lead/look.py`](lead/look.py) — A quick look at the finished pieces of the factory: do they look as they did in the test? For the first hours of a run, and for every check-in.
- [`lead/by_machine.py`](lead/by_machine.py) — Do the graders of one machine judge otherwise than those of the others? One line for each machine, with the pieces finished so far.
- [`lead/whole.py`](lead/whole.py) — whole.py <stage>: the main figures of a stage over ALL its pieces, with the pieces of the test (results.py and insight.py count those apart). The list is order.json. Own count, written apart from results.py.
- [`lead/sample.py`](lead/sample.py) — sample.py <stage>: first try, after one round, after two, on the pieces whose middle version was graded because they were picked by chance (one in settings.middle). Only these may be compared round by round: F1 is also graded where round two changed nothing, and those are the better pieces.
- [`lead/late.py`](lead/late.py) — late.py <stage> close|add [--do]: pieces that are still at work when a level is closed for the map. close every piece of the list without a result goes to "wait" in apart.json (and to "open", which says why), then orders.py leaves it out of the list. Its work goes on. add every piece of "open" that …
- [`lead/against.py`](lead/against.py) — against.py: what the reviewers add. The 400 demanding tasks of the stage "look" (the AI goes over its own work once more, alone: A) beside the team's versions of the same tasks (F1, F2 in demanding/r). Every figure is a comparison of the same tasks. The team's first round has a table of its own …
- [`stages.txt`](stages.txt)
- [`demanding/settings.json`](demanding/settings.json)
- [`everyday/settings.json`](everyday/settings.json)
- [`gdpval/settings.json`](gdpval/settings.json)
- [`second/settings.json`](second/settings.json)
- [`look/settings.json`](look/settings.json)
