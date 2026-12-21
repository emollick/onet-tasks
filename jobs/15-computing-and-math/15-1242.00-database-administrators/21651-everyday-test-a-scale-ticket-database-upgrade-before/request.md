**From:** Debra Dean <debra@courthouserockscale.com>
**To:** Kavita Adams <kavita@courthouserockscale.com>
**Date:** Tuesday, January 13, 2026, 10:52 AM
**Subject:** Test YardTicket 4.7.0 before Thursday

Kavita,

Between the county scale people and an 11:00 call, so quick.

Lars has the database side of 4.7.0 ready (CR-147). Jacob puts it in at Pumpkin Creek Thursday after they close. I need it tested on a copy of their real data first, upgrade and rollback both. I also need a yes or no from you on whether it goes. If it's no, tell me what has to be fixed before it can.

Two things back from you by noon tomorrow:

1. The test log, filled in with what you ran and what you got. Excel, same layout as the 4.6.0 one, saved as test_log_4.7.0.xlsx. Put your go or no-go on the Release tab, where I'll look first. Lars will work from the Defects tab, so give him enough to see each problem for himself.

2. The test script, .sql or .py, your pick. Last time the queries were only pasted in the log and we couldn't run them again. This one has to run again on Lars's next build, and on the other ten sites' copies when their turn comes, so don't tie it to Pumpkin Creek's counts. Put a line or two at the top on how to run it.

Please don't fix his scripts. Send him what you find and he'll turn a new build. Leave the .db file as it came and work on copies.

Attached:
- CR-147.docx
- upgrade_4.7.0.sql and rollback_4.7.0.sql
- dev_notes_4.7.0-rc1.txt, from Lars
- pcg_tickets_20260109.db, Pumpkin Creek's file from Friday noon, on 4.6.0
- pcg_schedule_2026-02-02.csv, their February discounts
- data_dictionary_4.6.0.xlsx
- test_log_4.6.0.xlsx

Rachel over there is counting on the five-way split, so if it can't go Thursday I want to call her tomorrow, not Thursday.

Debra
