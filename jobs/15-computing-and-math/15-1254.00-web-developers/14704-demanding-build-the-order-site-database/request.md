**From:** Maxine Delgado, Director of Web and IT, Calico Basin Event Rentals
**To:** Jacob Burns, Web Developer
**Date:** Monday, November 9, 2026, 8:14 AM
**Subject:** Order site database, due Friday

Jacob,

I need the database for the new order site by end of day Friday, November 13. We cut over on the night of Sunday, November 22. Adaeze's pages are finished and waiting on it.

It replaces the old order system. Last night's full export is in the folder, along with Charles's notes on it, James's stock rules, Adaeze's SQL contract, Andrew's email about logins, and Delia's open orders report from the same night.

Send me these, in one folder:

1. `schema.sql`, with everything that creates the database.
2. `load.py`, which builds the database from an export folder in one command: `python load.py <export folder> <database file>`. Standard library only. On cutover night we run it once, unattended, on a fresh export that nobody has looked at.
3. `calico.db`, built by that script from last night's export.
4. `queries/`, holding every file in Adaeze's contract, named and shaped exactly as she has them.
5. `cutover_note.docx`, two pages at most, addressed to me. I will forward it to James and Delia.

My requirements:

- Stock has to be right. The old site told people yes when we were out and no when we weren't, and we have paid for both. The database itself has to refuse to overpromise, whatever the page sends it.
- Delia's months have to match her report to the cent.
- Nothing disappears quietly. If a record was changed, merged, set aside or left out, I want to know what, how many and why. History stays findable.

In the note, tell me what you did with the records that would not go in as they stood. List every item we have already oversold from last night on: how many short, when in Las Vegas time, which orders, and what you would do about each one. James will work from that list. Then tell me what has to happen before we go live, and who has to do it. If you need a decision from me, put it at the top with your recommendation.

I don't need a description of the schema. I will read the files.

Maxine
