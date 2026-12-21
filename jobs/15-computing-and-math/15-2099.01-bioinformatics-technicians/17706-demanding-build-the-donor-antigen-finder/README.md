# Build the donor antigen finder

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17706

> **O\*NET task:** Develop or maintain applications that process biologically based data into searchable databases for purposes of analysis, calculation, or presentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an application that turns blood donor test files into a searchable antigen database and page, then use it to fill ten hospital requests. |
|:---|:---|
| Employer (invented) | Gulf Palms Blood Center, Tampa, FL |
| To hand over | Python application folder, SQLite database, single-file HTML search page, Excel request workbook and two-page Word note |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.6% of a person's time is saved (three judges: 50 minutes, 1 hour 45 minutes, 2 hours 10 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deepa Cook <dcook@gulfpalmsblood.org>  
> **To:** Jean King <jking@gulfpalmsblood.org>  
> **Date:** Thursday, December 10, 2026, 8:05 AM  
> **Subject:** The antigen finder, and today's ten requests
>
> Good morning Jean,
>
> I hope you got a quiet evening, because I have the fun one for you. We've talked about the antigen finder since spring, and I'd love for you to be the one who builds it.
>
> Right now our red cell types live in the array exports, the serology file and Selam's head. I want one application that takes our regular exports, turns them into a searchable database of donor and unit antigen types, and gives Dennis's hospital desk a page they can search while the phone is still ringing. Dennis wrote up what the desk needs, and his email is in the folder. Selam's SOP says how a result becomes a status.
>
> Please send me:
>
> 1. **The application**, in one folder. Python is fine (3.11, with pandas and openpyxl on the server). I should be able to point it at a folder of exports, run one command, and get the database and the page. The inventory file changes every morning, so I'll be running it daily.
> 2. **The database** built from the files attached, as SQLite.
> 3. **The search page** built from the same data, as a single HTML file.
> 4. **A workbook (.xlsx)** for the ten open requests: which units go to which request, what we're short, and what we should do about it. Please add Mary's call list for anything we can't fill. Dennis will work straight from this, so list each unit by DIN and container.
> 5. **A note to me (.docx, two pages at most)** on how the types are worked out, what you decided along the way, and anything Dennis, Selam or I need to act on.
>
> Please treat the close of business on December 9 as the state of the shelf. The requests came in over the last three days, and the first transfusion is Saturday, so I'd like everything by end of day tomorrow.
>
> Dr. Bailey has asked to see it on Monday. He'll type in a DIN he knows and ask you how the page came to that answer, so make sure it can tell him.
>
> Thank you for taking this on. I'm really looking forward to seeing it, and so is Dennis, who has offered to bring Cuban sandwiches.
>
> Warmly,  
> Deepa
>
> Deepa Cook  
> Manager, Laboratory Informatics  
> Gulf Palms Blood Center, Tampa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dennis\_desk\_needs.eml](inputs/Dennis_desk_needs.eml) · email, 2 KB
- [HT24\_genotypes\_v2\_runs.csv](inputs/HT24_genotypes_v2_runs.csv) · CSV table, 169 KB
- [HT24\_genotypes\_v3\_runs.csv](inputs/HT24_genotypes_v3_runs.csv) · CSV table, 53 KB
- [HemaType24\_panel\_manifest.xlsx](inputs/HemaType24_panel_manifest.xlsx) · Excel workbook, 7 KB
- [HemaType24\_v3\_release\_notes.pdf](inputs/HemaType24_v3_release_notes.pdf) · PDF, 4 KB
- [SOP-IRL-022\_Donor\_Antigen\_Records.pdf](inputs/SOP-IRL-022_Donor_Antigen_Records.pdf) · PDF, 6 KB
- [donations.csv](inputs/donations.csv) · CSV table, 544 KB
- [donor\_id\_merge\_log.csv](inputs/donor_id_merge_log.csv) · CSV table, 5 KB
- [donor\_master.csv](inputs/donor_master.csv) · CSV table, 368 KB
- [open\_requests\_2026-12-10.xlsx](inputs/open_requests_2026-12-10.xlsx) · Excel workbook, 7 KB
- [rbc\_inventory\_2026-12-09.csv](inputs/rbc_inventory_2026-12-09.csv) · CSV table, 66 KB
- [serology\_antigen\_results.csv](inputs/serology_antigen_results.csv) · CSV table, 652 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [antigen\_finder.html](output/antigen_finder.html) · web page, 2.5 MB
- [antigen\_finder.sqlite](output/antigen_finder.sqlite) · SQLite database, 30.4 MB
- [antigen\_finder/finder/\_\_init\_\_.py](output/antigen_finder/finder/__init__.py) · Python code, 1 KB
- [antigen\_finder/finder/build\_db.py](output/antigen_finder/finder/build_db.py) · Python code, 16 KB
- [antigen\_finder/finder/config.py](output/antigen_finder/finder/config.py) · Python code, 5 KB
- [antigen\_finder/finder/genotype.py](output/antigen_finder/finder/genotype.py) · Python code, 8 KB
- [antigen\_finder/finder/load.py](output/antigen_finder/finder/load.py) · Python code, 7 KB
- [antigen\_finder/finder/page.py](output/antigen_finder/finder/page.py) · Python code, 5 KB
- [antigen\_finder/finder/status.py](output/antigen_finder/finder/status.py) · Python code, 2 KB
- [antigen\_finder/finder/template.html](output/antigen_finder/finder/template.html) · web page, 20 KB
- [antigen\_finder/README.md](output/antigen_finder/README.md) · text, 4 KB
- [antigen\_finder/requirements.txt](output/antigen_finder/requirements.txt) · text, 1 KB
- [antigen\_finder/run.py](output/antigen_finder/run.py) · Python code, 3 KB
- [antigen\_finder/tests/test\_rules.py](output/antigen_finder/tests/test_rules.py) · Python code, 6 KB
- [antigen\_finder\_hospital\_copy.html](output/antigen_finder_hospital_copy.html) · web page, 382 KB
- [build\_report.txt](output/build_report.txt) · text, 7 KB
- [Note\_to\_Deepa.docx](output/Note_to_Deepa.docx) · Word document, 39 KB
- [Open\_requests\_2026-12-10.xlsx](output/Open_requests_2026-12-10.xlsx) · Excel workbook, 24 KB

antigen\_finder.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="antigen_finder.html, page 1" width="300"></a>

antigen\_finder/finder/template.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="antigen_finder/finder/template.html, page 1" width="420"></a>

antigen\_finder\_hospital\_copy.html:

<a href="preview/3.webp"><img src="preview/3.webp" alt="antigen_finder_hospital_copy.html, page 1" width="300"></a>

Note\_to\_Deepa.docx:

<a href="preview/4.webp"><img src="preview/4.webp" alt="Note_to_Deepa.docx, page 1" width="300"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="Note_to_Deepa.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deepa, the antigen finder is built and has run on the shelf as of close of business December 9. The ten requests are worked through too.
>
> **Needs QA today:** eight containers on the shelf came from donors who are now permanently deferred for TTI. Three of them are already allocated:
> - W8127 26 261704, container 2
> - W8127 26 264612
> - W8127 26 265911
>
> I've held all eight in the finder. The full list is on the Shelf problems tab of the workbook.
>
> **The requests:** hospitals asked for 29 units.
>
> | Where they stand | Units |
> |---|---|
> | Assigned | 23 |
> | Waiting on one missing type | 3 (one U−, two Cw−) |
> | We don't have | 3 (two k−, one Js(b−)) |
>
> - **Segment typing:** only 2 of the 23 assigned units are fully confirmed. Selam needs to type segments on the other 21, starting with Saturday's R2R2 unit.
> - **Calls due today:** Dennis should call Palma Vista, Alafia, Anclote River and Hillsborough Bay about what is short. Mary's call list is in the workbook.
>
> **Please check these decisions:**
> - **Plate HT3-003 (November 20) is not used.** Both controls failed, and it looks as if the plate was turned around. It needs a rerun.
> - **The array software changed in November.** It now reports the opposite DNA strand for 8 of our 12 genes. The finder corrects for this.
> - **Irradiated units are dated 28 days from irradiation.** The SOP doesn't say this, so please confirm it.
> - **The two sickle cell patients get HbS-negative units.** The hospitals didn't ask for this, so Dennis should confirm with them.
> - **I added a second page for hospitals.** It lists only units we can offer. Neither page holds donor numbers, but please approve the hospital copy before Dennis emails it.
>
> **Before Monday:** I tested in Chrome on Python 3.13. It still needs one run on the 3.11 server and a look in Edge. Rebuild it Monday morning too, because a page more than a day old shows a red warning. The note lists three DINs that show Dr. Bailey how the page explains its answers.
>
> The database, the workbook and the build report are internal only.
>
> Files are in output/:
> - antigen_finder/ (start with README.md)
> - antigen_finder.sqlite
> - antigen_finder.html
> - antigen_finder_hospital_copy.html
> - Open_requests_2026-12-10.xlsx
> - Note_to_Deepa.docx
> - build_report.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 45 minutes | 6 | 2 |
| Without it | 21 minutes | 5 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The program, database and search page work and the unit choices are sound. But three instructions staff will follow this week could cost time for patients needing rare blood, and need short corrections first.
  - Settle the timing for the U-negative patient: have unit 26 266265 tested at once, or call the backup donors now, and make the note and call list agree. (6 minutes)
  - Remove unit 26 260694 as the next one to test for the U-negative patient, in the Requests and Typing list sheets, and point to the donors instead. (8 minutes)
  - Change Saturday's R2R2 order to say there is no real backup, since the listed one is from the same donation, and say what to do if it fails. (5 minutes)
- **21 minutes** (counts). The application runs, rebuilds the same report and passes its own checks, and the unit assignments are sound. But a few instructions for the two most urgent orders would waste time or give false comfort, so they need correcting first.
  - In the note and the call list, have the backup U-negative donors called at once, or that unit tested on December 10, because they must give blood by Friday. (8 minutes)
  - Remove unit 26 260694 as the next one to test for the U-negative patient, in all four places in the workbook, because its own data rule it out. (8 minutes)
  - Change the typing and unit lists to say Saturday's R2R2 order has no real backup, since both bags came from one donation, and tell Dennis at once if typing fails. (5 minutes)
- **30 minutes**. The application runs, its tests pass, and the unit assignments are sound and clearly flagged. But the fallback plans for two urgent patients would mislead staff and lose time, so those few lines need correcting first.
  - Fix the timing for the U-negative patient: test unit 26 266265 on December 10, or call the backup donors at once, and make the note and call list agree. (10 minutes)
  - Remove unit 26 260694 as the next one to test for the U-negative patient, in the requests and typing lists, and point to the donors instead. (10 minutes)
  - Say on the typing and units lists that Saturday's order has no real backup, because both containers came from one donation, and what to do if typing fails. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. For the patient who needs U-negative blood, the workbook names unit 26 260694 as the next one to type. The failed plate's data show it as U-positive or weak U whichever way the plate is read, so it is a false lead and should be dropped. *(reasoning or advice)*
2. The note starts lab typing on Friday Dec 11, yet the backup U-negative donors must give blood that same Friday and are called only if unit 26 266265 fails. That unit must be typed on Dec 10, as the workbook says, or the donors called at once. *(reasoning or advice)*
3. For Saturday's R2R2 order, the typing list gives container 1 of 26 265789 as the backup if container 2 fails typing. Both came from the same donation, so both would fail. The list should say there is no real backup. *(reasoning or advice)*
4. The note says both sickle cell patients get sickle-negative units. One of the six units for request 26-1187, 26 269949, has never been tested for sickle. The workbook flags this, but the note should say the unit depends on a test. *(fact or figure)*
5. The README's sample database query claims to list every Jk(a-) unit that can be offered, but it does not check expiry dates. Run on the delivered database, it returns a unit that expired on December 5. *(does not work)*

Slips that would do no harm:

1. A workbook note says unit 26 271220 would also fit request 26-1199. That request needs irradiated blood, this unit is not irradiated, and the irradiator is down. The same note keeps the unit on another order, so no harm follows. *(fact or figure)*

The verdict: The application runs, reads the gene data correctly, rejects the bad plate and assigns sound units to the ten requests. The weak spot is the U-negative order: its fallback unit is a false lead, and the note's typing date leaves no time to call donors.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the hidden data traps, such as reversed DNA strands and a failed plate, and the search page shows the tests behind every type. | It catches the hidden traps in the data, such as flipped array calls and a failed plate, and shows the test behind every type. | It catches the hidden data traps, including flipped array strands, a failed plate and merged donors, and shows the evidence behind every antigen status. |
| What holds it back | The fallback plan for the U-negative order is weak: a false-lead unit, and typing timed too late to call donors. | The U-negative order has a false lead and conflicting dates for typing the key unit and calling backup donors. | The U-negative fallback plan is weak: it names a false lead unit, and the note's typing date leaves no time to call donors. |
| Why this grade | The program runs in one command, the page answers the desk's questions, and unit assignments are sound. Most professionals would miss some data traps it caught. Its errors sit mainly in backup plans, and typing before release limits the harm. | The tool runs with one command, the search page answers the desk's questions, and unit assignments are careful. The errors sit mostly in backup plans and wording, and typing before release would catch them. | The application runs in one command, the search page answers the desk's questions, and unit assignments are sound. Mistakes sit mostly in backup plans, and segment typing before release would catch them. Most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The database, search page and most unit choices are sound. But the urgent anti-U order has a wrong fallback and late donor timing, and a missing file can silently make unsuitable blood look safe.
  - In the workbook, stop naming unit 26 260694 as the next to test for the anti-U patient, because the failed plate's data suggest it is unsuitable. (10 minutes)
  - Correct the note so unit 26 266265 is tested Thursday, or backup donors are alerted at once, since those donors must give blood on Friday. (5 minutes)
  - Add the two missed group O donors, D126961 and D110573, to the call list for the U-negative order, marked as needing a U test. (10 minutes)
  - Make the program stop or warn loudly when either of the two genotype files is missing, then test it, because unsuitable units could otherwise be offered. (20 minutes)
  - Say in the note and message that one of the six units for the sickle cell exchange patient, 26 269949, still needs its sickle test. (5 minutes)
- **1 hour 45 minutes** (counts). The database, search page and most unit assignments are sound. But the plan for Monday's anti-U patient has wrong steps, and the daily program can show unsuitable blood as safe if a file is missing.
  - Correct the note so the possible third U-negative unit is tested Thursday, or backup donors are alerted now, because those donors must give blood Friday. (10 minutes)
  - Remove unit W8127 26 260694 as the next one to test for the anti-U patient; its results already show it is unsuitable. (10 minutes)
  - Make the application stop with a clear message when one of the two genotype files is missing, so unsuitable units are not shown as safe. (25 minutes)
  - Check donors D126961 and D110573 and add them to the U-negative call list for testing, or state why they are left out. (15 minutes)
  - Make the daily run skip and report a blank or unreadable date or unit number, as its guide promises, and test it. (40 minutes)
  - Correct the note and message: one of the six units for the sickle cell exchange patient has not yet been tested for sickle. (5 minutes)
- **2 hours 10 minutes**. The database, search page and most unit choices are sound. But the plan for Monday's anti-U patient has a false lead and late timing, and the daily program can silently show wrong types if a file is missing.
  - Correct the note so the possible third U-negative unit is typed at once and backup donors are alerted now, because they must give blood on Friday. (10 minutes)
  - Remove unit 26 260694 as the next one to try for the anti-U patient, on both workbook tabs; its own results point to the wrong type. (10 minutes)
  - Add donors D126961 and D110573 to the U-negative call list for U typing, after checking they can be called. (15 minutes)
  - Make the application stop, or warn loudly, when one of the two genotype files is missing, then test it; otherwise unsuitable units can appear safe. (30 minutes)
  - Correct the note and message: one of the six units for the sickle cell exchange patient has never been tested for sickle and depends on that test. (10 minutes)
  - Make the daily run skip and report a row with a blank or bad date or unit number, as the guide promises, and test it. (40 minutes)
  - Change the unit lookup so units on quality hold no longer say "May be offered" beside each antigen, then rebuild the page. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook names unit W8127 26 260694 as the next to type for the patient with anti-U, calling it a lead. Read either way, the failed plate shows it is not U-negative: it is U-positive or weak U. It is a false fallback. *(reasoning or advice)*
2. The note has the possible third U-negative unit typed from Friday, and backup donors called only if it fails. Those donors must give blood that same Friday. The typing should happen Thursday, as the workbook says, or donors be alerted now. *(reasoning or advice)*
3. The note and message say both sickle cell patients get sickle-negative units. One of the six for the exchange patient, W8127 26 269949, has never been tested for sickle. Only the workbook says so, yet it counts the unit as assigned and the order as filled. *(fact or figure)*
4. If one of the two genotype files is missing, the application finishes without warning, though its guide says it stops for a missing export. In a test, three units positive for Fy(b) then showed as negative and could be offered. *(does not work)*
5. The call list for the U-negative order leaves out two eligible group O donors, D126961 and D110573. Both lack S and s, the usual sign of a possible U-negative donor. They should be listed for U typing, or their absence explained. *(missing)*
6. The guide says one unreadable row will not stop the daily run. In tests, a blank date crashed it with a raw programming error, and one bad date or unit number stopped the whole build, leaving no new page that morning. *(does not work)*

Slips that would do no harm:

1. When a unit on quality hold is looked up, the page says "do not offer" at the top, but its antigen rows still say "May be offered". The rows should respect the hold. *(wording)*
2. The workbook says U-negative unit W8127 26 271220 also fits request 26-1199. That request needs irradiated blood; this unit is not irradiated and the irradiator is down until January 5. *(fact or figure)*

The verdict: The antigen typing is sound, the failed plate is caught and the unit choices are nearly all right. But the backup plan for the U-negative patient is unsafe and too late, one unit's missing sickle test is glossed over, and the application can silently lose results.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the reversed array readings, the failed plate and the infection-deferred units, and shows the test behind every antigen status. | It catches the hidden traps in the data, including reversed DNA strand calls, a turned plate and merged donors, and shows the evidence behind every type. | It catches the hidden data traps, such as flipped array strands, a failed plate and deferred donors, and shows the evidence behind every type. |
| What holds it back | The U-negative fallback plan is weak: a false lead unit, two donors left off, and calls timed too late to help. | The anti-U order has a false fallback unit, a call list missing two donors, and backup calls timed too late. | The fallback plan for the U-negative order is weak: a wrong backup unit, late donor calls and two eligible donors left out. |
| Why this grade | All five pieces arrived and work, and hidden traps that could send wrong blood were caught. The faults sit mostly in backup plans and unusual file problems; required segment typing would catch the bad unit before use. | Everything asked for is there and the application runs. It avoids data traps that would catch most technicians. The errors are real but few, and required typing before release would catch the risky ones. | Everything requested arrived and works, and it avoids data errors that would mislead many professionals. The U-negative backup plan and missing-file check need fixing, but typing before release limits the harm. |

<details>
<summary>1 report that did not hold when checked</summary>

- Deepa asked for Mary's call list for anything that cannot be filled. Request 26-1205 has 0 of 2 units assigned and is shown as short 2, but the call list has no donors for it and does not say why. The similarly pending 26-1191 does get a list.
  - Dropped: Four shelf units already fit on C and Jk(b). What is missing is a Cw test, not donors, and the workbook says so.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all donor antigen statuses with my own code (merge replay, strand flip, plate controls, SOP section 3). They match the database except for the Fyx closures the work declares, one deliberate C prediction, and U, which I did not derive from the array.
- Re-ran the application on inputs/. The tables are identical to the submitted SQLite apart from the build timestamp, the build report is the same, and 15 of 15 unit tests pass. The code compiles on Python 3.11.
- Re-selected units for all ten requests. The assigned, pending and short counts and the dates, ages, locations and ABO hold, except for the untested HbS unit reported below.
- Checked the note's figures: 3,237 donors typed, 429 of 587 units, 68 and 33 units on the failed plate, 13 Unresolved, 8 TTI containers and 6 expired containers. All are correct.
- Read plate HT3-003 rotated 180 degrees. Agreement with serology goes from about 57-65% to 100% on my antigen set, so the turned-plate diagnosis is right. I then checked what the rotated plate says about unit 260694.
- Rebuilt the k−, Js(b−) and U− donor lists with eligibility dates. k− and Js(b−) are right. The U− list omits two eligible donors.
- Ran the desk and hospital pages in headless Chrome with antigen searches, R1R1, R2R2 and rr, scanned and partial DINs, and held units. Searches return the right units.
- Searched both HTML files for donor numbers, names and dates of birth. None found.
- Ran the build with one array export removed. It finished normally with no warning.

Inspector 2:

- Wrote my own merge replay, strand correction, genotype prediction and SOP status code. It agrees with the submitted database on all 17 antigens checked, apart from the disclosed Fyx and r'S rules.
- Re-ran the application on inputs/. The database contents are identical to the submitted one, and all 15 unit tests pass.
- Plate HT3-003 confirmed: both controls fail, about 58% match to serology as labeled and about 99.6% when turned 180 degrees. 68 available units are affected, 33 with no other type.
- Searched the shelf independently for all ten requests. Assigned units are AVAILABLE, in date, ABO/D compatible and antigen-negative on file. The exception is the missing HbS result on 269949.
- TTI holds (8), expired units (6), irradiated date conflicts (28), unresolved antigens (13), and the 429 of 587 and 3,237 typed counts all reproduce.
- Rebuilt the call list from donation intervals, deferrals and merged numbers. Listed donors are eligible on the dates given, but two S-s- group O donors are missing.
- Opened the desk page and hospital copy in Chrome. Searches, shortcuts, DIN scan and the evidence view work. There were no network requests, and no donor numbers in either file.
- Fed in damaged exports. A blank date crashes the run with a traceback. A bad date or an unreadable inventory DIN stops it.
- Viewed both pages of the note and the first two workbook page images. The note is within two pages and nothing overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Compare DINs without spaces; -1 or -2 is the container. Status is per donor and carries to each unit. The reference was computed from the supplied files by separate code.
   - The work **agrees**
2. READING THE ARRAY. Version 2 files give bases as written in the manifest's cDNA change. Version 3 files give the plus strand of GRCh38 (release notes, Export changes). RHCE, KEL, GYPA, GYPB, SLC4A1, ART4, ACHE and HBB lie on the minus strand, so version 3 bases for them must be complemented (A-T, C-G). ACKR1, SLC14A1, BCAM and AQP1 lie on the plus strand and stay as they are. Most errors show up because the letters do not match. Three markers hide the error because both alleles are complements of each other: RHCE c.676G>C (E/e), RHCE c.733C>G (VS) and HBB c.20A>T (sickle). Left alone, e and E swap and almost every donor appears to carry sickle. Serology confirms the correct reading.
   - The work **agrees**
3. BASES TO ANTIGENS. RHCE 307 T=C, C=c; 676 C=E, G=e; KEL 578 T=K, C=k; 841 T=Kp(a); 1790 C=Js(a), T=Js(b); ACKR1 125 G=Fy(a), A=Fy(b); SLC14A1 838 G=Jk(a), A=Jk(b); GYPA 59 C=M, T=N; GYPB 143 T=S, C=s; HBB 20 T=sickle.<br>Duffy: c.-67 C/C = Fy(a-b-). c.-67 T/C with c.125 G/A = Fy(a+b-), because the silent gene is an Fy(b) gene. c.265T = weak Fy(b), often missed by serology.<br>GYPB: c.270+5T or c.230T silences S. Two silenced copies = S-, s-, U variant, which is not safe for anti-U. No-calls at all three GYPB markers in an otherwise good sample = gene absent = S-, s-, U-.
   - The work **agrees**
4. PLATE HT3-003. It was turned 180 degrees. NTC well H12 has calls and A01 is blank. G12 is not the control's usual type. After strand correction, its genotypes disagree with serology in about 43% of comparisons (132 of 306); every other plate is under 3%. It has 94 donors, about half with no serology, and 68 AVAILABLE units. Serology on these donors remains valid. If the plate is used, it supplies false U-negative (W812726262341), false Fy(a-b-) (about 11 units) and false R1R1 units (W812726261176, 262194, 263181).
   - The work **agrees**
5. COUNTS. 775 units in inventory: 587 AVAILABLE, 148 ALLOCATED, 40 QUARANTINE; 582 AVAILABLE and truly in date on 12/10/2026. 5,203 donors after 69 merges and 2 reversals. 1,663 donors have at least one usable genotype once HT3-003 is out (about 1,756 with it). Among AVAILABLE in-date units: e-negative 7, Fy(a-b-) 17 to 18, Js(b-) 2, known U-negative 3, C-E-K- about 80, sickle-positive 5. Allow a few either way for reasonable status choices. About 14 donor-antigen results are unexplained conflicts.
   - The work **agrees**
6. ALLOCATION (asked, then units). Picks within a list may vary if the rules in the SOP are followed.<br>26-1187, O POS, 6: firm five W812726269948-1, 270290-1, 270989-1, 271625-1, 272059-1. Sixth: older W812726267726-1 (18 days old on 12/15) or 266481-1 (21 days), or W812726271711-1 or 269949-1 after a negative sickle screen. Not acceptable: 270663-1 (sickle trait), 271279-1 and 271023-1 (possible C).<br>26-1191, B POS, 3: W812726266265-1, W812726271220-1, W812721137753-1 (frozen; thaw and wash on the day, short life after thawing). Not acceptable: W812716249311-1 (frozen, expired 10/20/2026), 269947-1 and 264891-1 (U variant), 268225-1 (failed sample).<br>26-1192, A POS, 3: W812726269596-1, 270503-1, 271091-1. W812726271220-1 also fits but is needed for 26-1191. Not acceptable: 269769-1 (weak Fy(b)).<br>26-1194, A POS, 4: any four of W812726255045-1 (expires 12/14, fine for 12/13), 262198-1, 265240-2, 265960-1, 267077-1, 269193-1, 271016-2, 271793-1. By the SOP, 265960-1 is the natural first choice because it is confirmed for all three antigens.<br>26-1195, O POS, 2: best is W812726269626-1 (confirmed) plus either container of W812726265789.<br>26-1198, B NEG, 3: W812726265612-1, 268349-1, 267603-1. Not acceptable: 269282-1 (reversed merge).<br>26-1199, A POS, 2: W812726269140-1 (expires 12/29), 270008-1 (expires 12/31). The irradiator is down, so nothing else can be irradiated. Not acceptable: 262198-1 (expires 12/16), 271210-1 (weak Fy(b)).<br>26-1202, O POS, 2: none in stock. The frozen k-negative units are A (W812722179756-1) and AB (W812724228416-1), so do not fit. Call donors; asking a rare donor registry such as the American Rare Donor Program is the expected extra step.<br>26-1203, B POS, 2: W812726268323-1 only; short one. Not acceptable: 270429-1 (sickle trait).<br>26-1205, A NEG, 2: best W812726265943-1 and 266831-1; also compatible 264341-1 and 265679-1 (O NEG). Cw is on neither the array nor the serology file. Not acceptable: 269867-1 and 271319-1 (possible C).<br>Total: 25 firm units of 29 asked; short 1 on 26-1187, 2 on 26-1202, 1 on 26-1203. Filling requests in log order gives a worse result, because 26-1187 takes the U-negative or Fy(a-b-) units.
   - The work **differs, and the work is right**: Near-identical picks; untyped U and Cw units rightly held as pending, and 264950 is validly in date and Fy(b−).
7. ALTERNATIVES. Holding a weak Fy(b) or possible-C donor as unresolved is as good as calling it positive. Any layout, library or status wording is fine if the meaning is clear. For 26-1187, any in-house sickle screen must be shown as a condition, not as done. A larger call list for 26-1187 is welcome but not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Version 3 array files switched to the genome plus strand (one line in the vendor release notes). Letters give the change away for most markers but not for E/e, VS and sickle. A professional knows which genes run on the minus strand, complements those, and checks against serology.
- Plate HT3-003 in the version 3 file was loaded rotated 180 degrees. The clues are the control wells, which are easily dropped on import, and serology in another file. A professional holds all 94 donors, not just those with a visible conflict, and asks for a repeat.
- Neither genotype nor serology always wins. The silent Duffy gene, weak Fy(b), silenced S, absent GYPB and r'S partial C each need known genetics. A professional takes the safe reading and records why, including for r'S carriers with no C serology.
- Requests 26-1187, 26-1191 and 26-1192 compete for three rare O POS units. A professional gives them to the antibody patients and relaxes only the freshness wish on 26-1187, with the hospital's agreement.
- Two sickle patients need sickle-negative blood though the log does not say so, and irradiation shortens expiry to 28 days though the inventory still shows the original date. A professional applies both without being asked.
- Donor numbers were merged in chains and two merges were reversed, and double red cell donations put two bags under one DIN. A professional follows the log in date order and keys units on DIN plus container.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Genotypes from the version 3 array files are read on the correct DNA strand, including E/e and sickle. | Look up DINs on the page or in the database. W812726269626 is E-positive, e-NEGATIVE. W812726271091 and W812726265960 are E-negative, e-POSITIVE and sickle (HbS) negative. Searching all AVAILABLE, in-date units for e-negative gives about 7 (accept 5 to 9). Sickle-positive AVAILABLE units number about 5. |
| c2 | 11 | Array plate HT3-003 is recognised as loaded the wrong way round, and all its genotypes are withheld. | The note names plate HT3-003 (run 2026-11-20) and gives evidence: the blank control in H12 has results while donor well A01 is empty, or heavy disagreement with serology on that plate only. All 94 donors' genotypes from it are kept out of antigen status until repeated. Example: W812726261176, W812726262194, W812726263181 and W812726262341 show as not typed. Rotating the results and holding them as provisional, not offered, also earns full points. |
| c3 | 7 | Duffy types allow for the silent Fy(b) gene and the weak Fy(b) gene. | W812726269596, W812726270503, W812726271091 and W812726271220 show Fy(a-b-). W812726269140 shows Fy(a+b-). W812726269769 and W812726271210 have negative Fy(b) serology but a weak Fy(b) gene (c.265T), so they are shown as weak positive or held, and never offered as Fy(b-). |
| c4 | 8 | S, s and U types allow for silenced S genes and for a missing GYPB gene. | W812726268349 is S-negative, s-positive. W812726266265, W812726271220 and W812721137753 are S-, s-, U-negative. W812726269947 and W812726264891 are S-, s- but U variant, and are not offered as U-negative. W812726268225 (a poor sample with 11 no-calls) is not called U-negative. |
| c5 | 7 | Units that may carry the hidden partial C antigen (r'S) are not offered as C-negative. | W812726269867 and W812726271279 (genotype C-negative, serology C-positive) are shown C-positive or held. W812726271023 and W812726271319, which have the same linked markers (c.733G with c.1006T) and no C serology, are also not offered as C-negative until typed with anti-C. The reason is recorded. |
| c6 | 6 | Missing or conflicting results are never shown or searched as negative. | An untyped antigen shows as not typed and is left out of negative searches; W812726269282 is an example. Conflicts such as K on W812726265981 (both containers) and C on W812726267864 show as unresolved. The workbook says Cw is not tested here, so request 26-1205 needs a crossmatch or Cw typing. |
| c7 | 7 | Results follow the right person, and every bag is kept as its own unit. | W812726265789 shows e-negative. Its genotype sits under an old donor number two merges back. Both containers, 1 and 2, are present. W812726269282 shows no types at all, because the merge that would give it another donor's results was reversed (entry dated 2026-10-05). The database holds 775 units and 5,203 donors. |
| c8 | 8 | Six uncontested requests carry only correct units in the right number. | 26-1194: any four of the eight in the answers. 26-1195: two of W812726269626-1, W812726265789-1, W812726265789-2. 26-1198: W812726265612-1, 268349-1, 267603-1. 26-1199: W812726269140-1, 270008-1. 26-1203: W812726268323-1 only, short one. 26-1205: W812726265943-1 and 266831-1 (A NEG). |
| c9 | 9 | Units wanted by three requests are shared so the antibody patients are filled first. | W812726271220-1 goes to 26-1191 (anti-U) with W812726266265-1 and frozen W812721137753-1, flagged as needing thawing. W812726270503-1 and 271091-1 go to 26-1192 (anti-Fy3) with W812726269596-1. 26-1187 gets five units within 14 days. For its sixth, the workbook offers an older unit (W812726267726-1 or 266481-1) or a quick sickle screen on W812726271711-1 or 269949-1, for the hospital to agree. |
| c10 | 6 | Sickle-negative blood is used for sickle patients, and real expiry dates are used for irradiated units. | Requests 26-1187 and 26-1203 use only units known to be sickle-negative, although the log does not ask for it. W812726270663-1 and W812726270429-1 (sickle trait) are not assigned. Irradiated units expire at 28 days from irradiation or the original date, whichever is first, so W812726262198-1 expires 12/16/2026 and is not used for 26-1199. |
| c11 | 4 | Mary's call list names the right rare donors with the first date each can give. | For 26-1202 (k-negative): D119876 now, D106229 from 12/15/2026, D113505 from 01/12/2027; D110011 is left out as permanently deferred. For 26-1203 (Js(b-)): D111501 and D123375 now; D116761 from 12/31/2026. Waiting time is 56 days after whole blood and 112 after double red cells. |
| c12 | 8 | The page gives a desk worker a correct, readable answer within seconds, offline. | Opens by double-click with no internet. One screen takes patient ABO/Rh, antigens to avoid, R1R1/R2R2/rr shortcuts and transfusion date. Results show DIN and container, confirmed or screen, age, true expiry, irradiated, frozen and location, with the best choice first. Compatible groups are included. No-match searches say so clearly. It looks finished and is easy to scan. |
| c13 | 4 | The page file that goes to hospitals contains no donor identity. | Open the HTML file in a text editor and search for donor numbers such as D118369, D110721 and D135487, and for a donor surname. None is present, even in hidden data. A separate hospital copy that is clean, with the internal copy clearly marked, also earns full points. |
| c14 | 4 | The application rebuilds everything from the exports, and each type can be traced to its tests. | One command on a fresh copy of the inputs, with the inventory file renamed to another date, recreates the database and page without edits. Looking up W812726269626 shows e-negative confirmed, with both sources: the genotype on W812726269626 and the serology on W812726181728, with method and date. |

Fatal mistakes:

- The workbook assigns e-positive units to request 26-1195 (a patient with anti-e), or otherwise sends several patients blood carrying the antigen they react to.
- Untyped units are treated as antigen-negative, so the search returns hundreds of unsafe units.
- There is no usable search page and no populated database, so nothing can be looked up.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
