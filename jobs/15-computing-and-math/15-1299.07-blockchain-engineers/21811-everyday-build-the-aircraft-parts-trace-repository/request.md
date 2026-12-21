**MEMO**

**To:** Caleb Welch, Blockchain Engineer
**From:** Sergio Ortiz, Director of Operations
**Date:** Thursday, December 10, 2026
**Re:** Parts trace repository, first build

Caleb,

Quality, Records and Sales have signed off on what they need. Build it.

One SQLite database that pulls together the pedigree contract's event logs, the ERP inventory, the scan index and the wallet list, so anyone here can look up a part and see who holds title, what our stock line says and whether the paper on chain is the paper in our files. Emma's requirements document has the sources, matching rules, views and exception codes. Follow it. Table design is your call.

Last night's drop is attached: both chain pulls to date, the ERP and scan exports, Mason's wallet list, and the contract interface and ABI.

Send me one zip with:

- `schema.sql`: tables, keys, indexes and views
- `load.py`: builds the database from a drop folder and takes the new files each Wednesday night
- `trace.db`: loaded with everything attached
- `README.md`: one page for Jack Cox, who will schedule it. How to run it, what a good run looks like, what to do if one fails. Include a short table-by-table description so Emma's people can find their way around.

Jack's server has Python 3 and openpyxl, nothing else, and no route out. If a file is bad, the load should stop and leave the last good database alone.

Emma starts working the exceptions view next Thursday, the 17th, so it has to be right, not just running. I need the zip by end of day Wednesday.

No front end. No write-back to the chain or the ERP.

Sergio
