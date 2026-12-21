**From:** Anita Alvarez <aalvarez@kinzie-elevator.com>
**To:** Adam Maldonado <amaldonado@kinzie-elevator.com>
**Cc:** Cynthia Begay <cbegay@kinzie-elevator.com>
**Date:** Tuesday, July 14, 2026, 8:52 AM
**Subject:** KEDW-0042, service tables for LiftLog

Adam,

Samuel and Aisha have signed off on what they want to report from LiftLog. Please design the service area of the warehouse and write the scripts to build it. This is change KEDW-0042; use `service` as the short name.

I need two files by end of day Friday:

- `KEDW-0042_service_deploy.sql`
- `KEDW-0042_service_rollback.sql`

The deploy script should create everything the ten reports in Samuel's document need: new dimensions, facts, keys, constraints, indexes, fixed rows, comments, grants and the `rpt` views. Use the dimensions we already have where they fit. The existing tables and views stay as they are.

Cynthia runs it on the test server Monday morning and starts writing the loads against your tables that day, so leave the load code to her. The landing tables are already in place from 0041. She will work from the comments in your script, so you don't need to write a separate document.

Attached:

- `kedw_baseline.sql`: the warehouse as it stands, PostgreSQL 16. It builds an empty copy if you want one to test on.
- `KEDW_conventions_v2.3.docx`: our conventions, same version as last time.
- `service_reporting_requirements.docx`: Samuel and Aisha's list, with their definitions and what has to keep its history.
- `liftlog_data_dictionary.xlsx`: LiftLog tables, columns, codes and volumes, plus the route and fault code lists in full.
- `liftlog_units.csv`, `liftlog_tickets.csv`, `liftlog_ticket_labor.csv`, `liftlog_ticket_faults.csv`: all units, and every ticket touched in June.

Thanks,
Anita

Anita Alvarez
Data & Reporting Manager
Kinzie Elevator Company, Chicago
