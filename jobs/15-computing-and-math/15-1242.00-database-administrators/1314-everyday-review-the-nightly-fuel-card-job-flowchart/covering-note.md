Tamika,

The DBS-014F form is filled in, all five tabs. The chart is **returned**, with 16 must-fix comments. Kevin can redraw v4 from tab 3; comment 21 lists the new step order.

**The first run has to move.** 08/24 doesn't leave time to redraw, review again, code and test. I propose Wednesday 09/09 at 01:00. That is after the large Labor Day file and gives five runs before the first settlement on 09/15. The Fuel Desk keeps running the morning import until then.

**Main reasons it was returned**
- **Run time:** about 32 hours on an average night, not 25 minutes. The duplicate check reads all 19.5 million fuel lines for every line in the file. I scaled this from Kevin's DEV run. Even on a much kinder assumption it is 8 hours.
- **Blocking:** everything is one transaction, so dispatch, telematics and Tuesday's settlement would wait on it.
- **Driver/cash cards:** these lines have no truck, and one is enough to fail the whole file. 70 of the 85 files since May 1 had at least one.
- **Wrong loads:** about 416 lines a night have no load and would be charged to the previous line's load.
- **Fuel tax:** no IFTA gallons would be recorded from 09/01, because only the morning import creates those rows.

With the changes I estimate under 10 minutes on the biggest night. The DEV test has to prove that.

**For the change board Thursday:** you could ask for the new date and approval to build the table and indexes (tab 4) on Sunday 08/23.

**Questions for you**
1. Will Settlements agree to start the balance check, SETTLE_CALC and SETTLE_PRINT one after another behind this job, instead of by the clock? Without that, a late Tuesday file can miss the week's checks.
2. Can the exceptions screen take a truck number and a new site, and does it work without the morning import? Joshua should know.
3. Do the Fuel Desk and Tax agree to delete resolved exceptions after 180 days? They can't be brought back.
4. Does anything read the "settled" flag on Tuesdays? It would now change early Wednesday.
5. Does today's import add cash advances to fuel owed and to load fuel cost? If it does, nothing changes.

The review is dated 08/11. The 1,000-miles-a-day odometer limit is my own figure, and Maintenance can change it.

The file is `/work/output/DBS-014F_review_form_CHG0048213.xlsx`.
