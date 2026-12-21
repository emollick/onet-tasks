**Supplier portal incident: notes from Tuesday 14 April 2026, 9:00, Valdosta office**

Typed up by Lorraine Santiago, Information Security

In the room: Kenneth Daniels (CIO), Joyce Fields (General Counsel), Dylan Carter (Systems), Peter Riley (Network), Nicholas Valdez (Applications), Kai Nguyen (Security Testing), me.

- Dylan took web01, the supplier portal server, off the network Monday at 07:36 after Peter spotted it calling an outside address every hour. Somebody had been on it.
- Portal stays down until we know how they got in. Loggers and haulers are phoning AP for their settlements, so Kenneth wants that soon.
- Joyce has outside counsel Thursday at 2:00 and needs to know whose paperwork was taken. She will handle the question of who has to be notified.

**Action item: Kai. Investigate and write it up. Due to me Thursday 16 April, noon.**

1. Incident investigation report, Word (.docx). Cover how they got in and why it worked, what they did and when, what they took, whether they got past web01 to anything else, and what has to be fixed, changed or reset before the portal comes back. Kenneth and Joyce will read the first page. Dylan and Nicholas will work from the rest. Where the logs can't settle something, say so.

2. Excel workbook (.xlsx) to go with it, three sheets:
   - Timeline, in Eastern time, with the log or file each entry comes from.
   - Suppliers whose documents were taken: supplier number, name, state, W-9 or ACH form or both, and SSN or EIN. Joyce needs totals by state. If any suppliers' documents were handled by the intruder but we can't show they left, list those separately.
   - Indicators (addresses, files, hashes and so on) for Peter to block and search on.

Everything collected is in the folder. Start with Dylan's notes, web01_collection_notes.txt, which explain the servers and the files.
