**To:** Tyler Armstrong
**From:** Sven Collins
**Date:** Thu 10 Dec 2026
**Subject:** LIMS database meeting, notes and your action item

There: Carlos, Keisha, Joshua, Jamal, me.

**Agreed**

- The LIMS database moves from lims-db1 (Postgres 12) to lims-db2 (Postgres 17). The version is settled.
- It has to be live before the insurance form goes back on Friday 26 Feb. They won't cover an unsupported database.
- One outage, on a Sunday, starting at 14:00 once the micro reads are in. 8 hours at most, start to finish.
- A full hour of that is for Cheyenne to check the system before everyone else is let in.
- No gap in the temperature record. Joshua has auditors in January.
- lims-db1 stays untouched for 30 days afterwards.
- Not part of this: app changes, the Django upgrade, more hardware.

**Action: Tyler to write the change plan, CHG-2026-07**

Word document, same layout as CHG-2025-03. It needs:

- How we move the data, and why not the other ways. Jamal timed three.
- The date, and a backup date.
- Everything to fix or set up beforehand, with who and by when. Include the new server's settings and jobs, and a list of every machine that connects and what changes on it.
- The run sheet for the day, with times and the actual commands. You and Jamal will work straight from it.
- When we decide go or no-go, and how we go back.
- What happens afterwards.

Carlos approves it on Tuesday. He will read the first page. Jamal will read all of it.

Send me the .docx by end of Monday.

Sven

**Attached**

- `lims-db1_inventory.txt`
- `lims-db1_config.txt`
- `lims-db1_cron_and_scripts.txt`
- `trial_runs_nov-dec.txt`
- `lims_db_connections.xlsx`
- `lab_calendar_dec-feb.xlsx`
- `CHG-2025-03_app_server_move.docx`
- `RE_lims-db2_is_ready.eml`
