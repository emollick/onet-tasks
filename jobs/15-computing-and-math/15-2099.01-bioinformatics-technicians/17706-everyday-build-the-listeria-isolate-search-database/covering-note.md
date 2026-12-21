Dana, Andrea,

The Listeria isolate search is ready for Thursday. Both runs loaded cleanly: 210 isolates, 158 of them sequenced, and both run controls typed as ST35. I checked the results against the source files, and the page works with the network off.

**Andrea, before you're in front of that crowd:**

- **St. Joseph's strain is showing up at Quincy.** Four Quincy ST5 isolates are 3 to 11 SNPs from St. Joseph's ST5 strain, which goes back to June 2024. They were collected 11/17/2025 to 2/9/2026 from the line 3 scale platform, the slicing hose reel (twice) and the slicer 2 drip tray. All four are QAC Yes. Clicking any of them shows St. Joseph on screen, so you may want to talk to both plants first. The data shows a match, not how it moved.
- **Quincy's drain strain matches a finished product.** The smoked turkey log from 7/24/2025 (BFL-25-0065, lot destroyed) is 0 SNPs from isolates out of Drains 14, 15 and 17. The strain is ST121, seen from May 2024 to January 2026.
- **Quincy ST121 counts 24 in Strains by plant, but the strain has 25 isolates.** BFL-25-0060 from Drain 14 typed as Novel, so the assigned-STs-only rule leaves it out. The page lists it under the table.
- **Same ST doesn't always mean same strain.** Cape Girardeau also has ST121, but it is 73 to 82 SNPs from Quincy's.
- **The two newest Quincy drain isolates show "Not sequenced".** These are Drain 15 on 2/17 and Drain 17 on 2/26, both queued for LM2603.
- **Every plant sees every plant's full log entry.** As the requirements ask, that includes comments, CAPA numbers and the seven product positives. Please confirm you're comfortable with that before it goes on the shared drive.

**One addition:** I added a "Site or product contains" box, because the listed filters had no way to pull up drains. Choose Quincy and type "drain" to get 22 isolates.

**For Monique:** she keeps the script and database in one folder and adds the new log, SNP file and two LM2603 files. Then she runs `python load_listeria.py` and copies the new page to the shared drive. The steps are at the top of the script. It stops with a plain message if a file is missing or from the wrong run, and it lists anything else that needs checking. She needs Igor's updated SNP file, or the new isolates won't show related isolates.

I tested loading with a made-up LM2603 on Python 3.11, including loading it twice, a failed control and a sample missing from the log. That was on Linux with Chrome, so please open the page once in Edge on a plant laptop and have Monique do one practice load on the lab PC.

Files are in output/:
- load_listeria.py
- Listeria_isolates.sqlite
- Listeria_isolate_search.html
