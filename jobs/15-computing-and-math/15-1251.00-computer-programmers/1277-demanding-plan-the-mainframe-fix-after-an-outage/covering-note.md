Ms. Riley,

The change package for May 17 is attached: the change plan (four pages), the installation jobs, and the local modification. **The correction for Friday's failure cannot go into production on May 17. It goes in on June 7.**

**Where the plan departs from your request**

| You asked for | What we will do | In production |
|---|---|---|
| UJ96412 | Not installed. IBM has found it can stop every system at once. UJ97055 contains the same correction and repairs that fault. All our systems must first be running a preparatory fix, which goes in on May 17. | June 7 |
| UJ96655 | Installed as you asked, with the service IBM requires alongside it. | May 17 |
| UJ95877 | Already in production, inside the newer UJ96207. IBM has since found a fault in UJ96207, so we add its repair, UJ96820. | April 19; repair May 17 |
| LCMOM01 | Replaced by LCMOM02, which does the same job. The old version does not fit the new level of the print software. | May 17 |

**Protection from a repeat of Friday:** The fault is still using up JES2's capacity every day. At the old limit we would run out again about June 4. On May 13 we raise the limit from 30,000 to 55,000 with the systems running. By our forecast that lasts past June 7, and past June 21 if we need that window.

**The missed warning:** An alarm came on April 30, eight days before the failure. It was logged and not followed up. The plan sets out the daily readings and who receives them.

**What is not yet proven**
- **Dangerous goods rule:** LCMOM02 has not yet run on a real system. In simulation it gave the same result as the present version in all 36,864 cases. It must pass a live test on our test system before production moves. On May 18 we will report to you by noon on your first live declarations.
- **Installation jobs:** None has been run yet. The first run is on May 13, on disks no system is using. They assume our usual data set names and that set B's system library is on volume MVSRB1. If that volume is wrong, the job stops without changing anything.

**If you print form CSD1** (consignment security declaration), it changes on May 17. It will have its own printer and a 30-minute hold instead of 60. We test this before May 17.

If IBM reports anything new that affects June 7, you will have the changed pages by June 3.

Chidi Ferguson
Systems Software, Blue Lagoon Cargo Data Services

Files are in output/:
- CHG0048351_Change_Plan.docx
- CHG0048351_Installation_Jobs.txt
- LCMOM02_Local_Modification.txt
