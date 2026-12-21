**From:** Agnieszka Cole
**To:** Ethan Arnold
**Date:** Monday, August 17, 2026, 8:52 AM
**Subject:** FW: SHIPMENT_EVENT, slow lookups and the purge

Ethan,

Please take this one. I need the physical design and scripts for SHIPMENT_EVENT by end of day Wednesday. Homer will run them in FRTTST on Thursday, and the production change is September 13 (CHG0048817).

Please send:

1. Deploy script or numbered set (.sql): partitions, indexes, a temporary table in place of WRK_TERM_BOARD, the new purge, and the package changes that go with them.
2. Backout script (.sql).
3. Design sheet (.docx), two to three pages. Section 8 of DBS-014 lists what goes in it. The design review reads the sheet, not the code.

We can't change LoadPoint's SQL. We can change anything in our own packages, but keep the procedure names and parameters, because the router and the dock board client aren't being rebuilt.

Agnieszka

---

**From:** Homer Nguyen
**To:** Agnieszka Cole
**Date:** Saturday, August 15, 2026, 7:10 AM
**Subject:** SHIPMENT_EVENT, slow lookups and the purge

Agnieszka,

Three problems, one table:

- Since LoadPoint 8.2 went in on July 11, a portal trace takes 12 seconds and a customer reference search nearly 40.
- The terminals want the dock board every 5 minutes. A refresh takes about 85 seconds, so we hold them to once an hour.
- The March 1 purge ran 19 hours. I turned it off, and we are now past the retention schedule.

I'd like the table partitioned so the purge becomes a drop. EVT_DATA and EVT_IDX are created and empty.

The window is Sunday, September 13, 1 to 7 a.m. Handhelds and the portal stay up, so the table has to keep taking inserts.

Attached: current DDL, our two packages, statistics and top SQL, some sample rows, DBS-014 and the retention schedule.

Homer Nguyen
Lead DBA, Sheyenne Valley Freight Lines, Fargo
