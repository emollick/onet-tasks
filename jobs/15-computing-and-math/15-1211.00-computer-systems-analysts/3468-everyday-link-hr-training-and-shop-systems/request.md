**From:** Roger Patterson, Benchline Software
**To:** Thuy Castillo <thuy.castillo@palmettoaccessory.com>
**Cc:** Donna Chavez, Arthur Le
**Date:** Tuesday, February 17, 2026, 8:52 AM
**Subject:** Sign-Off Control: need your interface package by noon Thursday

Thuy,

Test load is Friday morning, so I need Palmetto's side of the interface by noon Thursday, Feb 19. Three things:

1. **The first load file** (.txt), built to the PAI 4.2 spec from the Feb 13 exports. As-of date is Feb 13. The import takes the whole file or none of it, so check it against the spec before you send it.

2. **The script that builds it** (Python, .py). This is what Arthur schedules on PAO-INT01 every night, so it has to take the folder and as-of date when it's run. If something is wrong it should stop with a clear message, not write a bad file.

3. **The mapping workbook** (.xlsx), so Donna and I can see how the three systems line up:
   - field map: every field in the spec, where it comes from, and what you do to it
   - code maps: cost center to shop, job code to role
   - ID crosswalk: one row per person in the file, with employee number, Benchline user ID, CourseLedger login(s), and how you matched them
   - leftovers: every Benchline login that isn't going in the file and why, plus anyone Donna needs to look at before March 2

Arthur's exports, Donna's matrix, our spec and the kickoff notes are attached. The notes have everything we settled on the 5th. Work from those and don't reopen it.

On Friday I'll load your file as is. If it goes in clean, we're on for March 2.

Roger Patterson
Implementation Lead, Benchline Software

**Attachments:**
harborhr_employees_20260213.csv
courseledger_completions_20260213.csv
benchline_users_20260213.csv
QF-145-12_RevF_Authorization_Matrix.xlsx
Benchline_PAI_File_Spec_4.2.pdf
Kickoff_Notes_2026-02-05.docx
