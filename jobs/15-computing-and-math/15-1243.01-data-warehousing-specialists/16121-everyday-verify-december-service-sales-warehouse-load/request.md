**From:** Judith Hayes <jhayes@forestcitytrucktrailer.com>
**To:** Homer Petrov <hpetrov@forestcitytrucktrailer.com>
**Cc:** Minh Morales <mmorales@forestcitytrucktrailer.com>
**Date:** Wednesday, January 7, 2026, 8:12 AM
**Subject:** December service sales verification

Homer,

December service is final-closed in DMS as of Monday night. Please run the month-end verification on FACT_REPAIR_ORDER and tell me whether we can release it. Donald Campbell's Service Scorecard refreshes off it Friday morning, so I need your workbook by noon tomorrow.

Everything was pulled Tuesday morning and is attached:

- DMS register for December, final, voids included
- SVC-410 close control report
- FACT_REPAIR_ORDER, December close dates
- DIM_CUSTOMER and DIM_BRANCH, full tables
- Nightly job log, December 1 through January 5
- Table spec and the DW-QA-04 procedure

Send back the one Excel workbook, laid out per section 4 of DW-QA-04. Three things I care about:

1. The bridge has to close. I want the whole difference between the register and the fact laid to a cause, in rows and in dollars, and the cause should be what actually happened in the load, not just "missing" or "mismatch."
2. Minh will make the fixes straight from your Exceptions tab. Every bad row gets its own line with the right value and what to do to it. If the order of the fixes matters, say so.
3. Show me the branch tie-out as it stands now and as it will look once the fixes are in.

It was a messy month: Rochelle opened on the 8th, and the territory realignment took effect on the 15th. Don't fix anything in the tables yourself, just the workbook.

Judith

Judith Hayes
Data Warehouse Manager
Forest City Truck & Trailer Group, Rockford, IL
