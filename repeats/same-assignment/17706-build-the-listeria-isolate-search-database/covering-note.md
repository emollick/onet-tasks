Dana, Andrea,

The loader, the database and the search page are ready for Thursday. Both runs are loaded and both controls typed as ST35. The database has all 210 isolates from the log: 158 are sequenced and 52 are not.

**Andrea, before you're in front of the plants**
- **Quincy has St. Joseph's strain.** Quincy had no ST5 until 11/17/2025. It now has four ST5 isolates, the latest from 2/9/2026, and all four are QAC Yes.
  - They are 3 to 11 SNPs from the St. Joseph ST5 isolates, which go back to June 2024. They came from a scale platform, a hose reel (twice) and the slicer 2 drip tray, not from drains.
  - Opening any of them lists St. Joseph by name. You may want to call both plants before 2:00. SNPs alone don't show how it got there or which way it moved.
- **Quincy's drains are mostly one strain.** ST121 has turned up in all four drains, from May 2024 to January 2026, and nearly every isolate is QAC Yes.
  - A smoked turkey log from 7/24/2025 (test and hold, lot destroyed) is 0 SNPs from isolates in Drains 14, 15 and 17. It shows up when you click through.
- **Same ST doesn't always mean same strain.** Cape Girardeau also has ST121 with QAC Yes, but its closest isolate to Quincy's is 73 SNPs away.
- **Strains by plant runs slightly low.** It counts assigned STs only, as your rules say. Quincy shows 24 ST121, but BFL-25-0060 from Drain 14 is the same strain with a Novel ST. St. Joseph and Dubuque each have one like it, typed Incomplete.

**For the demo:** I added a "Site or product contains" box, which wasn't in the requirements. Pick Quincy, type "drain", and you get 22 isolates. Two of those are waiting for LM2603 and show as Not sequenced.

**For Monique:** she puts the new files in the folder with the script and database, then runs `python lmdb_load.py`. It ends with a list of anything to check, such as a failed control, samples missing from the log, or an old SNP file. I tested this with a made-up LM2603, including loading it twice. I tested on Python 3.11 and Chrome, but not on the lab PC or in Edge, so please open the page once on a plant laptop before the call.

**For Igor:** the SNP file puts ST5 and ST121 isolates only 65 to 85 SNPs apart. They are different lineages, so I'd expect far more. This doesn't affect the page, which only uses pairs within 20 SNPs, but he should check it.

Files are in output/:
- lmdb_load.py
- LmDB.sqlite
- Listeria_isolate_search.html
