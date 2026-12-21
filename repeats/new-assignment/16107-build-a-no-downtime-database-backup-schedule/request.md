**Lindley Aero Records, Inc. (Greensboro, NC)**
**#hosted-platform, Tuesday, February 10, 2026**

**Latoya Fox** (Director of Hosted Services), 8:42 AM
Good morning, Ms. Singh. HangarLog goes into read-only mode while the full backups run on the primary, from 12:30 to about 2:35 each morning and until nearly 6:00 on Sundays. Those are the hours when line crews need to sign off aircraft. Ms. West has told our clients that this will stop by the end of the month.

**Latoya Fox**, 8:47 AM
Please design the replacement. The backups are to be shared between the two secondaries, with read sessions moved from one to the other so that sign-offs are never interrupted and no node is overloaded. I would be grateful for two files by Wednesday, February 18:

1. An Excel workbook with the weekly backup schedule: every database, its node, day, start and expected finish, and its log backups. Please include the load figures that show each node within the DBS-07 limits, at today's sizes and with six months of growth.
2. One .sql script that sets all of this up, including the read routing, and retires the three old jobs.

**Charlotte Morgan** (Database Administrator), 8:55 AM
Good morning. I will run the script on the test cluster on February 19 and in production on Sunday, February 22. I would like to run the same file, unchanged, on each of the three nodes. It should also keep working without edits after a failover between SQL01 and SQL02. Jobs marked Fixed in the inventory cannot be moved.

**Charlotte Morgan**, 8:58 AM
Files attached:
- DBS-07_Backup_and_Read_Routing_Standard_Rev4.docx
- HLAG01_inventory.xlsx
- HLAG01_availability_group.sql
- current_backup_jobs.sql
- read_sessions_hourly_2026-01-12_to_2026-02-08.csv
- backup_history_2026-01-26_to_2026-02-08.csv

**Latoya Fox**, 9:01 AM
Thank you both.
