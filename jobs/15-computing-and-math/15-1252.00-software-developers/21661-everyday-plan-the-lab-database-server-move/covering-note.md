Sven,

The change plan, CHG-2026-07, is ready for Carlos. It's 13 pages in the CHG-2025-03 layout, and the first page has what he needs to decide.

- **Date:** Sunday 17 January at 14:00, with staff back in at about 21:00 and 22:00 as the limit. The lab is closed that Monday.
- **Backup date:** Sunday 14 February. It's the only other Sunday that works before the form is due.
- **Method:** Jamal's trial C. We copy the 2015–2024 results in early January and the rest on the day. The other two ways he timed would take more than 8 hours.
- **Going back:** this takes about 30 minutes, which is an estimate. It's possible until about 20:50, just before staff are let in.

**What I need from you**
1. **Approval on Tuesday.** Work starts Wednesday 16 December because Jamal is away from the 19th to 3 January.
2. **The insurance form.** One password has to stay in the old md5 format until mid 2027. It belongs to the temperature gateway, whose sealed box can't use the newer kind. I've put you down to tell the insurer.
3. **People's time.** Nobody has been asked yet:
   - Tyler and Jamal: a practice run on Saturday 9 January, and short checks from home on MLK Day.
   - Cheyenne: 19:30 to 20:30 on the 17th, after her morning reads. Jonathan is away that weekend, so she has no stand-in.

**For Joshua, before the auditors come:** the temperature table has about 1.47 million new rows this year. 22 probes reading every 5 minutes should give about 2.17 million. There may be a simple reason, such as probes added mid-year, but he should find out.

**Not yet proven**
- I tried the main database commands and the new settings on a small PostgreSQL 16 test copy, not on version 17 or your servers. The practice run is the real test.
- Jamal should check the firewall, DNS and service commands against the actual machines.
- The plan assumes the LIMS web page can be limited to one PC during Cheyenne's check. That gets tested on 13 January.
- The phone numbers are from last year's plan and need checking. Joshua's is missing.

The plan is in `output/CHG-2026-07_lims_database_move.docx`.
