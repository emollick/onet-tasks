Lori, CR-2026-041 is finished: the modified program, the sandbox after the March run, the three March files and the two-page release note. I recommend approving it for planning and scheduling, but not for the federal report.

**March result:** the five sandbox routes had 130,132 boardings on the new basis, against 106,396 at the farebox. Counts were accepted for 4,752 of the 8,566 trips. The rest are estimated from each trip's own farebox record.

**What Ms. Ortiz needs to decide**
1. Whether to approve the change for planning and scheduling, including the requirements I met differently.
2. Whether to keep the April 30 federal report on the farebox. Mr. Palmer asked me to say the new figures are ready, and they are not. The Federal Transit Administration has not approved our counters. As of February 3, Mr. Barnes had not started the package.
3. Whether to send checkers to count the articulated-bus trips on Routes 7 and 12 before September. Those buses have no counters, and they run some of the fullest trips.

**Where I departed from the request**
- **New columns:** they are in a separate table, because adding them to `mart_route_month` would stop Finance's `fin_board_card.sql`. Report writers should read `rpt_route_month`, which shows old and new together. Both Finance scripts give the same figures as with today's program.
- **The 15 percent screen:** it now applies to each run between layovers. Applied trip by trip, it would have rejected 85 percent of the records, most of them sound.
- **Faulty counters:** I added two daily checks on each bus. They rejected bus 1409 from March 16 and bus 1417 from March 12.
- **Stops with fewer than five counted trips:** these are blank by stop. Their boardings sit on one line, so the stop table still adds up to the route table.

**For you to know**
- **Runbook:** a closed month now returns exit code 2 and nothing is changed. The runbook needs a line for this; I have not edited it.
- **Federal rules:** I applied the rules on daily averages and counter approval from my own knowledge, without the manual. Mr. Palmer should confirm them.
- **Build time:** `loaded_at` shows December 2026, because that is what this machine's clock reads. It does not affect any figure.

Files are in output/:
- build_route_month.py
- gsta_dw_sandbox.db
- route_month_2026-03.csv
- stop_profile_2026-03.csv
- trip_loads_2026-03.csv
- release_note_CR-2026-041.docx
