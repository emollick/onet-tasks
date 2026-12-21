**REQ0048813  TRACE schema documentation for Corliss**
Opened by: Randy Williams, Enterprise Applications
Date: Wed, July 8, 2026
Assigned to: Data Architecture
Priority: 3
Site: Turtle Creek Works, Pittsburgh

Hi there! So, the short version: we need TRACE written down properly, and nobody has done it since Marisol's drawing in 2019.

TRACE is the parts traceability database (every valve, wheelset and bearing we make, what went into it, which rail car it ended up on). Corliss Data Services starts August 3 building the parts history feed off it. They will NOT get a login. What you give them is all they'll have to write their queries from, so please make it something a stranger can trust.

The other audience is Crystal Morales and her field inspectors. Her email is attached, it's worth reading. Page one is really for them. She also wants a worked example and I said yes, sorry, or you're welcome.

What I need back:

1. The diagrams, one PDF. Overview first, then the detailed sheets.
2. The data dictionary, one Excel workbook, all the tables in production today. Put Crystal's car list on a tab in there too.
3. A cover note to the Corliss developers, Word, two pages at most. What they need to know before they write their first query, plus the recall example worked through: how you got from the heats to the cars, how many cars, whose.

Olga's standard (DM-STD-014) applies to the lot. She will check, she always does.

Attached: the schema and code scripts Danielle pulled in June, the 7.4 release script that went in at the end of June, a copy of the data you can open on your own machine plus Brenda's notes on it, the standard, the 2019 drawing, and the two emails. Please use July 6 as the as-of date, since that's when the copy was taken.

You can't get onto production from where you are and Wei's on the Salt Lake cutover now, so work from what's here. If you have to make a call on something, make it and say so in the note.

Oh, and please document it, don't redesign it! I know it's tempting. There's a 7.5 coming and that's a different ticket.

I'm out from Thursday, back on the 20th. Just attach everything to this ticket when you're done.

Thank you!!
Randy
