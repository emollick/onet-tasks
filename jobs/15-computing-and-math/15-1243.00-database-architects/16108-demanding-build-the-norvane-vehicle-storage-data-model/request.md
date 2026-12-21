**From:** Rosa Mendez, Inbound Logistics Manager, Norvane Motors of America
**To:** Minh Matthews, Database Architect, Hawkins Point Vehicle Services
**Cc:** Wayne Lynch, Norvane Finance
**Date:** Thursday, July 16, 2026, 10:14 AM
**Subject:** Storage data model: need it by Friday July 24

Minh,

Stephen Oliver says you're the one building this. We've spent three months trading spreadsheets over storage charges and I'm done with it. I want one data model, loaded with our units, that both companies query and neither argues with.

Our requirements are in the attached document, rev 4. Section 2 is what the model has to answer. Section 3 is the set of figures I want with it. Emeka said he'd get you the yard extracts and invoices, and your own modeling standard applies.

Send Wayne and me:

1. The database, as one SQLite file (.db), built and loaded with the March to July extract. Tables, constraints, views and the metadata tables. It goes on our shared drive as is, and Finance and our two carriers start using it the following Monday.
2. The script or scripts that build and load it from the extract files (.sql, plus Python if you need it). Wayne's team will run the same load every month.
3. The section 3 figures in one Excel workbook (.xlsx), one sheet per figure.
4. A design note in Word (.docx), three pages at most. Tell us how the model is laid out and why, where the charges stand against what we've been invoiced, and anything we need to decide or you couldn't settle.

Wayne will book from the figures, so they have to come out of the database you send, not a side calculation.

I'm traveling next week and won't be answering questions. If something is open, make the call and say so in the note.

Rosa
