**From:** Kathleen Vega
**To:** Olga Dunn
**Cc:** Igor Hart, Walter Hussain, Alexander Price
**Date:** Tuesday, August 11, 2026, 8:14 AM
**Subject:** ShiftCheck production database, CHG0048812

Olga,

ShiftCheck is going from 12 pilot sites to all 372, starting October 19. Igor's team built the pilot database for speed and it won't carry that. I need you to design the production database and give us the build.

Two files, by end of day Thursday:

1. **shiftcheck_build_v1.0.sql**. The full build script for PostgreSQL 16: schemas, tables, keys, constraints, indexes, roles, grants, row-level security, defect history and the retention rows. It has to run clean on an empty database. Walter builds TEST from it on Monday. Put a list of what changed from the pilot in a comment block at the top, table by table, so Igor can rework his data layer from it.
2. **ShiftCheck_sizing.xlsx**. Rows and storage by table at month 12 and month 36, the disk size to order, and the DocStore volume for photos. Show the working. Alexander places the order from it.

Attached:

- the production requirements, approved by Anita and Igor
- our PostgreSQL standard, rev 3
- the pilot schema, dumped last Friday
- the query workload with call rates and targets
- Jessica's access matrix
- the volumes workbook

The requirements are signed off, so build to them. Stay inside the standard. If you have to depart from it somewhere, say so in the script where it happens.

Moving the pilot data is Igor's job. The replica, backups and server settings are Walter's. Leave both out.

Kathleen

Kathleen Vega
Director, Data Platforms & Architecture
Jones Valley Materials Company, Birmingham, AL
kathleen.vega@jonesvalleymaterials.com
