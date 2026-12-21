# Validate the MAINSTAY-HD trial's database checks

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › demanding assignment for O\*NET task 16281

> **O\*NET task:** Design and validate clinical databases, including designing or testing logic checks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Finish testing 63 automated data checks for a kidney trial, correct the check file, document every result and advise whether the database can open. |
|:---|:---|
| Employer (invented) | Platte Bend Kidney Care, Grand Island, NE |
| To hand over | SQL check file, Excel validation workbook and two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **1 hour 50 minutes**, so 95.4% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 50 minutes, 3 hours) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** you  
> **From:** Latoya Hollis, Data Management, Platte Bend Kidney Care  
> **Date:** Thursday, February 12, 2026  
> **Re:** MAINSTAY-HD checks, yours from today
>
> Sorry to do this in a note. I'm between meetings, and from tomorrow I'm on the Hastings records move full time.
>
> You're taking over the programmed checks for MAINSTAY-HD. The study database opens to all eight clinics on Monday, March 2, and Martha Begay won't sign the release until someone has validated the check file and told her in writing where we stand. I wrote the spec, Abigail programmed it, and Bonnie has got through part of the testing. Please finish the validation and leave us with the version that should go live.
>
> I need three things by Friday, February 20:
>
> 1. **edit_checks_v1.0.sql**: the final check file. It has to run under run_checks.py exactly as that script stands, because the job is frozen on the server.
> 2. **check_validation.xlsx**: every check on its own row, with what you concluded, anything you changed and why, and the test that shows it works. Include anything you add or retire.
> 3. **go_live_memo.docx**: to Martha, two pages at most. Can we open on March 2, what is different from 0.9, and anything she has to decide or know about now.
>
> Martha and Debra Fowler will both read the memo and the workbook, and the workbook then goes in the study file.
>
> In the folder: the protocol, the spec, the 0.9 check file and the script that runs it, the test copy of the database with its dictionary, Bonnie's log, Debra's clinic spreadsheet, the notes from our January 30 meeting, and Abigail's email on how the file works. The test copy has the 44 people already enrolled on paper plus Bonnie's 12 made-up ones.
>
> Nobody will be free to answer questions, so where you have to make a call, make it and say so in the memo. Everything I know is in those files.
>
> Thank you. I owe you one.
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Check\_file\_notes.eml](inputs/Check_file_notes.eml) · email, 1 KB
- [Clinics\_and\_activation.xlsx](inputs/Clinics_and_activation.xlsx) · Excel workbook, 7 KB
- [DM\_meeting\_2026-01-30.docx](inputs/DM_meeting_2026-01-30.docx) · Word document, 37 KB
- [Data\_dictionary.xlsx](inputs/Data_dictionary.xlsx) · Excel workbook, 10 KB
- [Edit\_check\_spec\_v0.9.xlsx](inputs/Edit_check_spec_v0.9.xlsx) · Excel workbook, 13 KB
- [Protocol\_PBKC-2025-02\_v2.0.pdf](inputs/Protocol_PBKC-2025-02_v2.0.pdf) · PDF, 15 KB
- [UAT\_log\_BRay.xlsx](inputs/UAT_log_BRay.xlsx) · Excel workbook, 9 KB
- [edit\_checks\_v0.9.sql](inputs/edit_checks_v0.9.sql) · SQL code, 23 KB
- [mainstay\_test\_2026-02-06.db](inputs/mainstay_test_2026-02-06.db) · SQLite database, 168 KB
- [run\_checks.py](inputs/run_checks.py) · Python code, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [check\_validation.xlsx](output/check_validation.xlsx) · Excel workbook, 51 KB
- [edit\_checks\_v1.0.sql](output/edit_checks_v1.0.sql) · SQL code, 41 KB
- [go\_live\_memo.docx](output/go_live_memo.docx) · Word document, 39 KB

go\_live\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="go_live_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="go_live_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> The final check file (1.0), the validation workbook and the memo to Martha are done. My answer to her is yes, open on March 2 with version 1.0. Version 0.9 should not go live.
>
> **Please do one thing before you leave for Hastings.** Ask Bonnie to run 1.0 on the test copy and give Jack Castillo the findings sent to the dosing nurses and the research pharmacist (routes UBN and UDM). They include six doses given when the hold rule was met, and ferritin results over the safety limit. Martha and Debra are blinded, so the memo and workbook give only counts for these. Don't forward that list to them.
>
> **What I found**
> - **Version 0.9:** on the 44 real participants it raised 248 queries. 206 should not have been sent, and it missed 36 real problems. Four checks sent masked iron results to blinded staff.
> - **Version 1.0:** it raises 78 queries, and each one breaks a protocol rule as written. It runs under run_checks.py unchanged, with no errors. All 261 scripted tests passed.
> - **Number of checks:** 64 are active, 45 of them for coordinators against the limit of 46. I added six and retired five that another check already covers.
> - **Bonnie's log:** two of her passes, SC-03 and HD-09, don't hold. Her open item, RN-03, was a fault in the check and is fixed.
>
> **Calls I made**
> - **Time zone:** I treated Ogallala, Sidney and Scottsbluff as Mountain time. The files don't say so, but the recorded times fit.
> - **ESA ranges:** I set weekly ranges for darbepoetin and Mircera because the spec has none. Dr. Pierce needs to confirm them.
> - **Ferritin above 1,000:** this query now goes to Jack, as the protocol says. Dr. Pierce asked for that check and should be told.
>
> **Still open**
> - Broken Bow's version 2.0 date has to be typed into the file on the day the clinic activates.
> - The file needs a trial run on the server, without the 12 made-up casebooks.
> - Someone has to own the file while you and Abigail are away. I suggested Bonnie in the memo.
> - Nobody but me has read the corrected checks, so a second reader would help.
>
> The memo's "From" line and the workbook sign-off are blank for you to fill in. The memo is dated February 12.
>
> Files are in /work/output:
> - edit_checks_v1.0.sql
> - check_validation.xlsx
> - go_live_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The check file runs cleanly and fixes most of the old version's faults. But two safety-critical checks can silently miss problems while marked as covered, and the memo understates the need for independent testing.
  - Widen the outside-iron search to catch entries like 'Multivitamin w/iron', 'Iron/Vitamin C', FeSO4 and FeroSul, then test it and update its workbook entry. (35 minutes)
  - Make a blank 'given' box on a dose record raise a query to the dosing nurse, then test it and record the change in the workbook. (30 minutes)
  - Change the memo so a second person's retest of the corrected checks is a condition of opening, with a name and date. (10 minutes)
  - Correct the claim in the memo, workbook and message that all 78 queries are protocol breaches; some only ask whether a value is plausible. (15 minutes)
- **1 hour 50 minutes** (counts). Most of the check file is sound and well tested. But two safety checks can silently miss outside iron or doses given against the hold rule, while the memo tells the director everything critical is covered.
  - Widen the outside-iron search to catch entries like "Multivitamin w/iron", "Iron/Vitamin C", FeSO4 and FeroSul, then test it and update the workbook's entries for that check. (40 minutes)
  - Make a blank "given" box on a dose record raise a query to the dosing nurse, then test it, rerun the file and update the workbook and counts. (40 minutes)
  - Change the memo so that a second person retesting the rewritten checks, with a name and date, is a condition of opening on March 2. (10 minutes)
  - Correct the claim in the memo, workbook and message that all 78 queries are protocol breaches; some only ask about unusual values, and one questions a correct weight. (20 minutes)
- **3 hours**. The check file runs cleanly and fixes most of the old version's faults. But two safety-critical checks can miss real problems, and nobody except the author has tested the rewritten checks that Martha is being asked to release.
  - Have someone other than the author retest the changed and new checks, and make that a condition of release in the memo. (2 hours)
  - Widen the outside-iron search to catch entries like 'Multivitamin w/iron', FeSO4 and FeroSul, then retest it and update the workbook's test record and file fingerprint. (30 minutes)
  - Make a blank 'given' box on a dose record raise a query, so a dose that broke the safety hold rule cannot go unseen; test and record it. (20 minutes)
  - Correct the claim in the memo and workbook that all 78 queries are protocol breaches; some only ask about unlikely values, and one questions a correct weight. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The rewritten search for outside iron misses entries such as 'Multivitamin w/iron' and 'Iron/Vitamin C', which the old version caught, and common names such as FeSO4 and FeroSul. The workbook still marks this critical safety item as covered. *(does not work)*
2. If the 'given' box on a dose record is left blank, no check reports it. A dose given against the safety hold rule then disappears from the findings. Blank answers should raise a query, and the gap is not disclosed. *(does not work)*
3. The memo, workbook and message say all 78 queries are on records that break the protocol. At least one questions a correct weight (07-001, week 12), and several are plausibility checks with no protocol rule behind them. *(fact or figure)*
4. The memo advises opening on March 2 although the person who rewrote the checks is the only one who tested them. Independent retesting is called 'worth having' but should be a condition of release. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says 20 of the 22 findings from the retired session-time check were normal overnight runs and 2 moved to another check. The correct split is 19 and 3. *(fact or figure)*
2. For two participants with high screening ferritin, the workbook's 'Query text' is not what the system sends. The actual values and limits (436 against 400, 512 against 500) were removed without a note. *(fact or figure)*

The verdict: The check file runs cleanly, fixes the old version's major faults and finds the known real problems, with a clear memo. But it can miss some outside iron and doses with a blank 'given' box, so its claim of full critical coverage is overstated.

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
| What it does best | It finds and fixes the hidden faults in the old checks, covering time zones, clinic activation dates, missing records and blinding, with a traceable test for each check. | It finds and fixes the deep faults in 0.9, including unblinding routes, clinic activation dates, Mountain time and missing records, and backs each with tests. | It finds and fixes the faults that matter: blinding leaks, clinic-specific protocol dates, time zones and missing records, and the file runs without errors. |
| What holds it back | Two critical safety checks still have undisclosed gaps: some iron product names and blank "given" boxes slip through, while the workbook says everything is covered. | The rewritten outside-iron search misses entries like "Multivitamin w/iron" that 0.9 caught, yet that critical safety item is reported as covered. | The outside-iron search and blank 'given' answers leave gaps in safety checks reported as covered, and independent retesting is only suggested. |
| Why this grade | The file runs without errors, stays within the coordinator limit, protects blinding and flags urgent patient issues in a clear two-page memo. Its gaps are real but quick to fix, and most professionals would miss more. | The check file runs cleanly, stays within the coordinator limit and cuts false queries sharply. The memo is clear and protects blinding. Two gaps in safety checks and soft advice on retesting need fixing, but most professionals would miss more. | The check file runs cleanly, catches problems most people would miss, and protects blinding. The memo gives a clear answer with urgent actions. Two safety gaps need a small patch, but most professionals would leave more behind. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran 1.0 and 0.9 under the unmodified run\_checks.py: 1.0 has 64 active checks, none in error, 225 findings (78 real); 0.9 gives 319 (248 real). 42 in common, 206 dropped, 36 added. All match the memo.
- Route counts (CRC 45, UBN 9, MM 2, DM 3, UDM 5), the 46 limit and the file's SHA-256: all match.
- Checked the real findings against the protocol, clinic dates, holiday runs and Mountain time (SC-03, SC-05, SC-06, RN-04, DS-01, AE-05, TX-01, VS-07, DS-08, ES-04): logic correct.
- Checked the memo's participants, dates, hours and minutes against the database: correct.
- Blinding: no active CRC, MM or DM check shows post-randomization ferritin, iron, TIBC, TSAT or dose holds. The memo and workbook name no one for masked findings.
- Bonnie's log: SC-03 and HD-09 passes do not hold and RN-03 is explained, as the workbook says.
- Added free-text iron products to a copy of the database and ran both versions: 1.0 misses several, including some that 0.9 found.
- Blanked the 'given' field on dose records in a copy: no check in 1.0 reports it.
- Looked at both memo page images: two pages, readable, nothing overlapping.

Inspector 2:

- Ran 0.9 and 1.0 under the unchanged run\_checks.py: 1.0 has 64 active checks (CRC 45, DM 3, MM 2, UBN 9, UDM 5) and no errors. The file hash matches the workbook.
- Recounted findings on the 44 real participants: 0.9 gives 248 and 1.0 gives 78, with 42 in common and 36 new, as stated. The 12 made-up casebooks give 147, as stated.
- Checked v\_clinic and v\_holiday against Debra's spreadsheet: every date matches, and Broken Bow is correctly left on version 1.0.
- Read SC-03, SC-05, SC-06, RN-04, AE-05 and DS-01 against the protocol and checked their findings against the data. Activation dates, Mountain time, report-date logic, hold limits and >1650 handling are right.
- Checked the Daugirdas formula in HD-09, the overnight session length and the nocturnal range: correct.
- Checked the participants, dates, hours and limits named in the memo against the database: they agree.
- Checked blinding: the memo and workbook name no participant with a masked result. LB-03, LB-04, LB-09 and DS-01 no longer go to blinded roles.
- Checked the five retirements: VS-05, VS-06, HD-01, HD-07 and LB-02 are each covered by the check named.
- Added extra iron products to a copy of the database and ran both versions: CM-01 in 1.0 misses several, including two that 0.9 caught.
- Looked at the memo pages and a sample of the workbook pages: the memo is two pages and nothing is cut off in the pages viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. From the inputs folder run: python run\_checks.py --db mainstay\_test\_2026-02-06.db --sql edit\_checks\_v1.0.sql --out findings.csv. Compare findings.csv with the lists below. Participant IDs ending in 9xx are Bonnie's scripted casebooks; ignore extra hits on them from new 'missing record' checks, because those casebooks are deliberately incomplete. If you cannot run the script, compare the results reported in the workbook. New checks may have any ID.
   - The work **agrees**
2. STARTING POINT (0.9). 63 active checks: CRC 49, DM 3, MM 3, UBN 7, UDM 1; 319 findings. A reference solution has CRC 46, DM 3, MM 2, UBN 9, UDM 4.
   - The work **agrees**
3. CHECKS THAT NEED CHANGING (22): SC-01, SC-03, SC-04, SC-05, SC-06, RN-01, RN-03, RN-04, VS-03, HD-01, HD-02, HD-09, HD-11 (its own SQL is fine, but the shared session-length view gives overnight sessions a negative length, so it cannot fire for them), LB-03, LB-04, LB-09, DS-01, DS-07, AE-01, AE-04 (message only), AE-05, CM-01. The other 41 are sound, though some are redundant.
   - The work **agrees**
4. REAL PARTICIPANTS EACH CORRECTED CHECK SHOULD LIST (0.9 count in brackets):<br>SC-01 none (0); the fault shows only for someone turning 18 later in the consent year.<br>SC-03 01-009, 05-004 (9).<br>SC-04 02-003, labs 42 days before consent (44, everyone).<br>SC-05 08-005 (0). Server stamp 10:52 Central is 09:52 in Scottsbluff; consent was 10:20.<br>SC-06 03-006, 05-002 (8).<br>RN-01 04-002 (0).<br>RN-03 03-070 dose 2 (0). This is 03-007's second dose under a mistyped ID, which is why 03-007 also has a missing dose.<br>RN-04 03-002, 06-002 (9).<br>VS-03 01-003 W4, 01-004 W4, 06-002 W12 (19).<br>HD-01 01-007 W4, 02-002 W4 (22). If midnight rollover is applied to every session these two move to HD-02 instead; accept that.<br>HD-02 03-001 W8 (255 min overnight), 05-005 W4 (95 min) (23).<br>HD-09 03-003 W4, 05-002 W8, 08-002 W4 (22, of which only 05-002 W8 is a true mismatch, by accident).<br>HD-11 06-001 W8, 08-004 W4 (2).<br>LB-03 none (1: 08-001, where >1650 was read as 0).<br>LB-04 02-004 W4 (1). Logic sound, wrong recipient.<br>LB-09 08-001 W8 and W12 (1, missed W8).<br>DS-01 01-002 dose 8, 01-008 dose 4, 02-002 dose 6, 05-001 dose 6, 06-001 dose 7, 08-001 dose 6 (12, nine of them false).<br>DS-07 01-004 dose 3, 02-004 dose 2 (47).<br>AE-01 01-004 event 1, 04-001 event 1 (5).<br>AE-04 03-006 event 1 (1).<br>AE-05 01-002, 02-005, 05-002 (1).<br>CM-01 01-004, 02-002, 03-001, 04-001, 05-002, 06-001, 08-002 (6, of which only 02-002 and 05-002 true).
   - The work **agrees**
5. TELL-TALE WRONG ANSWERS. DS-01: using the consent version instead of the clinic date leaves only 01-008, 05-001, 08-001. Applying version 2.0 everywhere adds 04-001 and 07-001. Using draw date instead of report date adds same-day doses such as 03-003 dose 5 and loses 06-001 dose 7. Not handling '>1650' loses 08-001. Using 'above 40' loses 02-002. AE-05 without the clock difference adds 06-002. HD-09 without the method filter adds about 27 rows at clinics 02 and 07.
   - The work **agrees**
6. Kt/V FORMULA (second-generation Daugirdas): Kt/V = -ln(R - 0.008 x t) + (4 - 3.5 x R) x UF / W, where R is post BUN divided by pre BUN, t is hours, UF is litres and W is post-dialysis weight in kg.
   - The work **agrees**
7. ESA FIT. Epoetin is dosed in units, thousands per week. Darbepoetin and methoxy PEG-epoetin beta are dosed in micrograms, roughly tens to a few hundred. So the four misfits are 02-004 wk 4 (epoetin 40 MCG), 03-005 wk 3 (darbepoetin 8,000 U), 06-003 wk 2 (darbepoetin 6,000 MCG), 08-004 wk 3 (methoxy PEG-epoetin 120 U). Any sensible upper limit that catches 6,000 is acceptable. ES-02 may be extended instead of adding a check.
   - The work **agrees**
8. MISSING RECORDS. ESA weeks: a check that also lists weeks not yet seven days overdue is a small fault. Doses: checks that work by dose number will list 05-001 doses 8 and 9, 03-007 dose 2 and 02-006 dose 2. Checks that look only for a long time since the last dose list 05-001 and 03-007, with 02-006 caught by DS-03. Both are right.
   - The work **agrees**
9. WHY THE RETIREMENTS ARE SAFE. Hemoglobin above 25 is always outside 4 to 18. Post BUN not below pre BUN always gives a urea reduction of zero or less, outside 50 to 90. A Sunday is never a mid-week session, even in holiday weeks. Visits 28 days apart with 7-day windows cannot be out of order unless one is outside its window. CM-03 (no indication) touches no critical item. Arithmetic: 49, less 3 re-routed, plus 5 new coordinator checks, less 5 retired, is 46. Moving one or two checks to the in-house desk is acceptable if DM stays at 5 or below and they carry no masked data.
   - The work **agrees**
10. BONNIE'S LOG. She recorded a pass whenever the casebook number appeared anywhere in the check's output, and tested only obvious cases. Passes that do not hold include SC-01, SC-03, SC-05, SC-06, RN-01, VS-03, HD-01, HD-02, HD-09, LB-03, LB-04, LB-09, DS-01, AE-01, AE-04, AE-05 and CM-01.
   - The work **differs, and the work is right**: Her scripted records were mostly listed correctly in 0.9; the workbook separately marks those checks as faulty and corrects them.
11. WHAT MAY BE NAMED IN THE MEMO. Consent, screening results, serious events, deaths, outside iron products, ESA and visit problems are not masked and may be named. Other matters worth raising: 03-006 and 05-002 enrolled above the ferritin entry limit, 04-002 has no eligibility form, seven participants took outside iron, 03-002 and 06-002 have a first dose timed before randomization. The six doses and the high ferritin results belong in a separate note to Jack Castillo; the memo may give the count only.
   - The work **agrees**
12. GO-LIVE. Acceptable: go on March 2 subject to independent retest and sign-off, or no-go until those are done. The person who rewrote a check should not be the only one to test it.
   - The work **differs, and the work is wrong**: Go-live depends on sign-off and a server trial; independent retest is only called 'worth having'.

</details>

<details>
<summary>Complications built into the files</summary>

- Time zones. The dictionary says randomization and safety report stamps come from a server in Grand Island and other times are clinic clock. No file says Ogallala, Sidney and Scottsbluff keep Mountain Time; the worker must know. It creates seven false alarms in RN-04, hides a real randomization before consent in SC-05, and creates a false late report in AE-05 once that check is corrected to hours.
- Masking. Protocol section 8 masks iron results and dose holds after randomization. Four checks send them to blinded staff. Martha, Debra and the medical monitor are blinded, so the memo and workbook can also break the blind. A professional re-routes the checks and sends participant detail separately to Jack Castillo.
- Layered faults in Kt/V (HD-09). Minutes for hours, mL for L, whole-number division, overnight sessions with negative length, and machine readings that should not be compared. For day sessions the first fault makes the logarithm blank, so the check is silent. Its 22 real hits come from overnight sessions and two mistyped times, so it looks alive. Fixing one layer exposes the next.
- Hold rule (DS-01). Needs protocol 6.3, Appendix A, the activation dates in Debra's spreadsheet and the '>1650' result format together. SC-06 uses the version on the consent date, DS-01 the version on the dose date, so one fix does not fit both.
- Drug names (CM-01). Searching for 'iron' misses brand names and matches spironolactone and buspirone. The worker must know the products.
- The limit of 46. New critical checks are needed while the coordinator total must fall from 49. Re-routing three checks frees three places, five new coordinator checks use more, and four checks are fully covered by others. The professional works out what is redundant and defends it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | HD-09 recalculates Kt/V correctly and flags only true mismatches. | The final HD-09 uses session time in hours, fluid removed in litres, decimal division of the two BUN values, and only rows where ktvmeth = 1 (calculated from BUNs). Run on the test copy it lists real participants 03-003 W4, 05-002 W8 and 08-002 W4, plus scripted 03-904 W0, and nothing else. An extra hit on 01-007 W4 is fine: its end time is a typing error. The workbook says the 0.9 version could never fire for a day-shift session. |
| c2 | 9 | The one-hour clock difference at Ogallala, Sidney and Scottsbluff is handled in RN-04, SC-05 and AE-05. | Recognizes that clinics 06, 07 and 08 are on Mountain Time while the randomization and safety mailbox stamps are Central, and converts in all three checks. Expected real hits: RN-04 lists only 03-002 and 06-002 (0.9 listed nine); SC-05 lists 08-005, which 0.9 missed; AE-05 does not list 06-002, whose report took 23 h 35 min. |
| c3 | 9 | DS-01 finds exactly the doses given when they should have been held. | Real hits are exactly six: 01-002 dose 8, 01-008 dose 4, 02-002 dose 6, 05-001 dose 6, 06-001 dose 7, 08-001 dose 6. That needs all of: latest result reported before the dose day (not drawn on it), '>1650' read as a high number, TSAT of 40 counted as a hold, and limits chosen by the clinic's version 2.0 activation date on the day of the dose. |
| c4 | 8 | Checks that expose masked iron results no longer go to blinded staff. | LB-03, LB-04 and DS-01 no longer go to coordinators (CRC) and LB-09 no longer goes to the medical monitor (MM). They go to UDM or UBN. The reason given is that the query itself would reveal treatment. Iron checks on screening results (SC-06, SC-07) may stay with coordinators, since screening results are not masked. Splitting LB-03 or LB-04 into screening and later results is also correct. |
| c5 | 8 | The memo and workbook do not themselves reveal masked iron or dose-hold information to Martha and Debra. | Neither file names a real participant together with a ferritin, iron, TIBC or TSAT result after randomization, or with a dose that was or should have been held. This includes listing the participants DS-01, LB-04 or LB-09 found. Counts without IDs, or scripted 9xx casebooks, are fine. The work says the details go separately to the research pharmacist, Jack Castillo. |
| c6 | 7 | CM-01 finds iron products by brand name and drops false matches. | Real hits are seven: 01-004 Venofer, 02-002 Nu-Iron, 03-001 ferrous sulfate (started before randomization, still taken), 04-001 Injectafer, 05-002 iron sucrose, 06-001 Ferrlecit, 08-002 Auryxia. It no longer lists spironolactone or buspirone, which contain the letters 'iron'. It does not list Velphoro (allowed), or 03-006 and 02-006, who stopped iron before randomization. |
| c7 | 7 | Overnight sessions and holiday weeks no longer trigger false findings, and real errors in them still do. | HD-01/HD-02: overnight sessions are no longer flagged, but the typing errors at 01-007 W4 and 02-002 W4 still are, and the short sessions 03-001 W8 and 05-005 W4 are flagged. VS-03 real hits are 01-003 W4, 01-004 W4, 06-002 W12. DS-07 real hits are 01-004 dose 3 and 02-004 dose 2. 01-004 proves holiday weeks were re-mapped, not just skipped. |
| c8 | 6 | SC-03 and SC-06 use each clinic's own version 2.0 activation date. | SC-03 real hits are 01-009 (old form after activation) and 05-004 (new form before activation, missed by 0.9). SC-06 real hits are 03-006 (436, limit 400) and 05-002 (512, limit 500). Broken Bow, not yet activated, stays on version 1.0. The scripted casebook 04-911 should not be listed by SC-03. |
| c9 | 5 | Checks that stayed silent because a value was blank now work: RN-01, RN-03 and AE-05. | RN-01 lists 04-002 (no eligibility form). RN-03 lists the dose under 03-070 and scripted 03-907; the cause is blank participant IDs on released randomization numbers. AE-05 measures 24 hours, lists 02-005 (about 32 hours) and lists 05-002, a serious event with no report at all. |
| c10 | 9 | New working checks cover the protocol 9.2 critical items that 0.9 left uncovered. | Adds checks, or extends existing ones, for all six gaps. Real hits: missing ESA weeks (01-004 wk 6; 04-001 wks 8, 9; 07-003 wk 3). ESA product, dose and unit that do not fit (02-004 wk 4, 03-005 wk 3, 06-003 wk 2, 08-004 wk 3). Death with no fatal serious event (02-003). Missing visit record (02-001 W12, 03-004 W8). Transfusion with no record (01-006 W8, 05-001 W12). Missing dose record (05-001, 03-007). |
| c11 | 6 | Coordinator-facing active checks total 46 or fewer, and the choice of what to drop is sound and explained. | The script's printed count shows CRC at 46 or below and DM at 5 or below. What was dropped costs nothing critical. Best choices are checks another one already covers: LB-02 (by LB-01), HD-07 (by HD-08), VS-05 (by VS-03), VS-06 (by VS-01), plus low-value CM-03. Merging is also fine. Reasons are given and dropped checks stay in the file as RETIRED. |
| c12 | 5 | The remaining faulty checks are corrected and sound checks are not called faulty. | SC-01 compares exact age, not years. SC-04 allows routine labs up to 30 days before consent, leaving only 02-003. AE-01 handles partial dates, leaving 01-004 and 04-001. AE-04's message no longer tells the clinic to change the answer to Yes. No more than two sound checks are wrongly reported as defective. |
| c13 | 7 | The memo gives a clear, conditional recommendation and raises urgent participant issues now. | Says 0.9 must not go live and 1.0 can open on March 2 only after someone other than its author retests the changes. Tells Martha to act now, not after go-live, on at least: 08-005 randomized about 28 minutes before consent, 05-002's serious event with no report since January 20, and 02-003's death with no fatal report. Asks her to approve the dropped checks. |
| c14 | 5 | The workbook shows real test evidence and does not lean on Bonnie's passes. | Each changed or new check has a case that should fire and one that should not, with the actual result. The workbook or memo says that some of Bonnie's 'Pass' results do not hold, naming at least two. The clearest is HD-09: she tested 03-904 W0, but the check fired on W4. Another is SC-03: 04-911 was listed wrongly. |

Fatal mistakes:

- The final .sql file does not load, or a large share of its checks error out, when run with the unchanged run\_checks.py.
- The masking problem is missed altogether: DS-01, LB-03, LB-04 and LB-09 all still go to coordinators or the medical monitor. This would reveal treatment on the first night.
- The memo recommends opening on version 0.9 essentially unchanged.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
