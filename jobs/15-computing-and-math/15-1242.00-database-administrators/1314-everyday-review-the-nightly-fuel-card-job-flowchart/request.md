**CHG0048213 – DBA review: Fuel Card Posting (FCP_POST), new nightly job**

Requested by: Tamika Hernandez, Settlements & Fuel Applications (tamika.hernandez@oquirrhfreight.com)
Assigned to: Soo-ah Garcia, Database Services
Opened: Tue 08/11/2026 10:52
Needed by: Wed 08/12/2026, end of day

Soo-ah, quick one between meetings, sorry. Kevin's flowchart for the nightly fuel card job is done (v3) and I need your DBA review before he starts coding. The job replaces the import the Fuel Desk runs by hand every morning.

Please go through the chart step by step and fill in your DBS-014F review form, all five tabs:

- every table each step reads or changes, how it finds the rows, and how many rows on an average night and on the biggest night
- your comments for Kevin
- any tables or indexes we need, with the DDL written out
- the other jobs it will run into, and what to do about each
- approved or returned, on the front page

Kevin starts on v4 Thursday morning and I'd rather not set up a meeting, so write the comments so he can redraw straight from them.

Attached:

- the flowchart (PDF) and Kevin's step notes
- scripts for the FleetOps tables it touches
- last night's table and index stats
- the Agent job list
- the Fuel Desk's import log, May 1 to yesterday, for volumes
- your batch standard (DBS-014) and the blank form

First run is planned for Monday 08/24 at 01:00. If that has to move, say so on the front page.

Send back just the filled-in form (.xlsx) on this ticket. It goes to Kevin and George Hoffman, and I'm taking it to the change board Thursday at 2. Nothing else needed.

Thanks, Tamika
