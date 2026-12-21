**From:** Yolanda Wood <yolanda@corlearsmeter.com>
**To:** Adam Thompson <adam@corlearsmeter.com>
**Date:** Tuesday, June 9, 2026, 7:52 AM
**Subject:** Billing database design, Ormonde first

Adam,

You've talked to everyone. Now I need the design. One database to replace the building workbooks, for all 19 buildings, and proof that it works on the Ormonde.

Send me four things:

1. **design.docx**, 12 pages at most. Put what you need me to decide on page one. Then a diagram of the data that Terry can follow, what each table holds and why it is there, and the rules the database itself will enforce. Work out how big it gets and whether it fits on Floyd's server through 2032. Tell me what we keep, at what detail and for how long. If people asked for things that can't all be had, say who gets what and why.
2. **schema.sql**. It has to run from empty in SQLite. Floyd will move it to SQL Server later.
3. **ormonde.db**, a SQLite file built from that schema with everything we have on the Ormonde loaded: units, accounts, meters, readings, rates, the bills we sent, and the two months of intervals.
4. **answers.xlsx**, Roger's six questions answered from that database, one tab each.

Everything is in the inputs folder. Your session notes are in there, along with Roger's workbook and bills file, Terry's log, the rate sheets, the riser sheet, the portal exports and Floyd's list of buildings. The bakery's email is there too. Roger owes them an answer.

I'm building the rest of the company on this, so I want the design right more than I want it pretty. If something in our records had to be read one way or the other, tell me which way you went and why.

June bills go out Friday. I need this Thursday morning.

Yolanda
