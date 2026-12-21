**Work order LAB-0418**
**Opened:** Monday 19 October 2026
**From:** Folake Kelley, Engineering Manager, Stonycreek Weighing Systems, Johnstown
**To:** QA Tools
**Copy:** Nancy Gonzales, Larry Bailey
**Due:** Friday 23 October, 5:00 pm
**Subject:** Rebuild the weeknight regression run for the new window

From Monday 2 November the lab network goes to backups at 21:45. The weeknight TicketYard run moves to 19:15 and must be finished by then. Today it starts at 22:00 and ends between 01:45 and 03:25. It was red on 43 of the last 44 nights, so nobody reads it.

Rebuild the Benchrun setup so that the run fits and a red night means something.

Requirements:

1. On typical timings every bench finishes by 21:35. The last ten minutes are for reruns and bad nights.
2. Setup only. No changes to test code, no new hardware or licences before 2 November, and the benches stay as they are cabled.
3. QA-07 applies as written.
4. Every catalogue test runs on weeknights unless it cannot. If something has to come off, give up as little protection as you can, move it to Saturday, and tell me why you chose it. Saturday has no finish time.
5. No more than one false red in 20 nights. A false red is a red run when nothing is wrong with TicketYard. Give me your figure and how you got it.

Hand over:

- `lane_plan.csv` and `saturday_plan.csv`, in the operator guide's format, with a time limit and a rerun setting for every test
- `benchrun.ini`, ready to load
- `quarantine.csv`, complete, replacing the current one
- `memo.docx`, two pages at most, addressed to me

The memo covers:

- the planned finish time for each bench
- every test that failed on more than one night in the history: the cause, and what you did about it. Group tests that share a cause.
- what moved to Saturday
- what other people have to do, by name, and what must be done before 2 November
- what it takes for a test to leave quarantine

Hassan Tidwell ran this until Friday. He is now on the road with field service and cannot be reached. His handover note is attached. Where you disagree with it, say so and show the evidence.

Attached: nightly_history.csv, test_catalogue.xlsx, bench_inventory.xlsx, benchrun.ini, quarantine.csv, benchrun_operator_guide.pdf, QA-07_weeknight_regression.docx, lab_log.txt, handover_tidwell.eml

Folake
