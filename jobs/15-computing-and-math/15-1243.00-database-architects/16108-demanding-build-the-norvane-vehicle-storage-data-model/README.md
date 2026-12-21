# Build the Norvane vehicle storage data model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16108

> **O\*NET task:** Develop data models for applications, metadata tables, views or related database structures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and load a database that tracks each vehicle's time at a port terminal, prices its storage, and explains differences from three issued invoices. |
|:---|:---|
| Employer (invented) | Hawkins Point Vehicle Services, Inc., Baltimore, MD |
| To hand over | SQLite database with build scripts, Excel workbook of seven figures, and a Word design note of up to three pages |
| Time a person needs from scratch | **60 hours** (three estimates: 56, 60, 70) |
| Left for a person after the AI | **2 hours 30 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 2 hours, 2 hours 30 minutes, 2 hours 35 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 59 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosa Mendez, Inbound Logistics Manager, Norvane Motors of America  
> **To:** Minh Matthews, Database Architect, Hawkins Point Vehicle Services  
> **Cc:** Wayne Lynch, Norvane Finance  
> **Date:** Thursday, July 16, 2026, 10:14 AM  
> **Subject:** Storage data model: need it by Friday July 24
>
> Minh,
>
> Stephen Oliver says you're the one building this. We've spent three months trading spreadsheets over storage charges and I'm done with it. I want one data model, loaded with our units, that both companies query and neither argues with.
>
> Our requirements are in the attached document, rev 4. Section 2 is what the model has to answer. Section 3 is the set of figures I want with it. Emeka said he'd get you the yard extracts and invoices, and your own modeling standard applies.
>
> Send Wayne and me:
>
> 1. The database, as one SQLite file (.db), built and loaded with the March to July extract. Tables, constraints, views and the metadata tables. It goes on our shared drive as is, and Finance and our two carriers start using it the following Monday.
> 2. The script or scripts that build and load it from the extract files (.sql, plus Python if you need it). Wayne's team will run the same load every month.
> 3. The section 3 figures in one Excel workbook (.xlsx), one sheet per figure.
> 4. A design note in Word (.docx), three pages at most. Tell us how the model is laid out and why, where the charges stand against what we've been invoiced, and anything we need to decide or you couldn't settle.
>
> Wayne will book from the figures, so they have to come out of the database you send, not a side calculation.
>
> I'm traveling next week and won't be answering questions. If something is open, make the call and say so in the note.
>
> Rosa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-16\_extracts\_note.eml](inputs/2026-07-16_extracts_note.eml) · email, 1 KB
- [DM-07\_data\_modeling\_standard\_rev5.docx](inputs/DM-07_data_modeling_standard_rev5.docx) · Word document, 37 KB
- [VSA-2024-017\_Amendment\_3.pdf](inputs/VSA-2024-017_Amendment_3.pdf) · PDF, 3 KB
- [VSA-2024-017\_excerpt.pdf](inputs/VSA-2024-017_excerpt.pdf) · PDF, 6 KB
- [hold.csv](inputs/hold.csv) · CSV table, 73 KB
- [hold\_audit.csv](inputs/hold_audit.csv) · CSV table, 20 KB
- [norvane\_data\_requirements\_rev4.docx](inputs/norvane_data_requirements_rev4.docx) · Word document, 38 KB
- [norvane\_invoices\_2026Q2.xlsx](inputs/norvane_invoices_2026Q2.xlsx) · Excel workbook, 44 KB
- [storage\_tariff.xlsx](inputs/storage_tariff.xlsx) · Excel workbook, 9 KB
- [voyage\_manifest.csv](inputs/voyage_manifest.csv) · CSV table, 93 KB
- [yard\_event.csv](inputs/yard_event.csv) · CSV table, 571 KB
- [yard\_schema.sql](inputs/yard_schema.sql) · SQL code, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [extract\_2026-07-14/hold.csv](output/extract_2026-07-14/hold.csv) · CSV table, 56 KB
- [extract\_2026-07-14/hold\_audit.csv](output/extract_2026-07-14/hold_audit.csv) · CSV table, 15 KB
- [extract\_2026-07-14/norvane\_invoices\_2026Q2.xlsx](output/extract_2026-07-14/norvane_invoices_2026Q2.xlsx) · Excel workbook, 42 KB
- [extract\_2026-07-14/storage\_tariff.xlsx](output/extract_2026-07-14/storage_tariff.xlsx) · Excel workbook, 7 KB
- [extract\_2026-07-14/voyage\_manifest.csv](output/extract_2026-07-14/voyage_manifest.csv) · CSV table, 77 KB
- [extract\_2026-07-14/yard\_event.csv](output/extract_2026-07-14/yard_event.csv) · CSV table, 446 KB
- [load/01\_schema.sql](output/load/01_schema.sql) · SQL code, 47 KB
- [load/02\_reference.sql](output/load/02_reference.sql) · SQL code, 6 KB
- [load/03\_views.sql](output/load/03_views.sql) · SQL code, 43 KB
- [load/04\_metadata.sql](output/load/04_metadata.sql) · SQL code, 102 KB
- [load/load\_extract.py](output/load/load_extract.py) · Python code, 20 KB
- [load/make\_figures.py](output/load/make_figures.py) · Python code, 18 KB
- [load/prepare\_extract.py](output/load/prepare_extract.py) · Python code, 5 KB
- [norvane\_storage.db](output/norvane_storage.db) · SQLite database, 1.9 MB
- [norvane\_storage\_design\_note.docx](output/norvane_storage_design_note.docx) · Word document, 221 KB
- [norvane\_storage\_figures\_2026Q2.xlsx](output/norvane_storage_figures_2026Q2.xlsx) · Excel workbook, 72 KB

norvane\_storage\_design\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="norvane_storage_design_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="norvane_storage_design_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosa, Wayne,
>
> I've built the storage database, the load scripts, the section 3 workbook and a three-page design note. On today's records and the amended agreement, HPVS owes Norvane a credit of **\$4,730.15** for April to June.
>
> | Invoice | Invoiced | Charge now | Difference |
> |---|---|---|---|
> | April, INV-260418 | \$19,639.00 | \$19,264.00 | -\$375.00 |
> | May, INV-260533 | \$30,592.25 | \$26,783.45 | -\$3,808.80 |
> | June, INV-260641 | \$23,109.40 | \$22,563.05 | -\$546.35 |
> | **Total** | **\$73,340.65** | **\$68,610.50** | **-\$4,730.15** |
>
> - **What caused it:** Amendment 3 accounts for \$2,986.80 of the credit, all in May. Late yard and hold corrections account for \$2,263.05.
> - **Our billing error:** our billing run closed each day at midnight UTC instead of midnight in Baltimore. Correcting that adds \$519.70 to the charge. With days closed at UTC midnight, the database reproduces all 754 invoice lines to the cent.
> - **Three units not in the figures:** they were scanned on arrival under wrong VINs, so they were never invoiced. Once HPVS corrects them, the charge rises by \$907.00 and the credit falls to \$3,823.15.
> - **April hold history:** hold changes were not logged before 18 May, so \$243.50 of April's cut-off figure (F3) rests on inferred hold states. Today's charge does not depend on this.
>
> Questions for you:
> 1. **Rosa:** should the carriers get the whole file? Anyone who opens it sees your rates, invoices and dealer credit-hold remarks. I recommend giving them an export of unit status only. Please decide before Monday the 27th.
> 2. **Wayne:** can you wait for the VIN corrections before taking the memos? I suggest accruing the \$4,730.15 now, so that each invoice needs only one memo.
> 3. **Wayne:** who in Finance will hold the master copy? The shared file should be read-only, because two people writing to it over a network drive can damage it.
>
> I also included the July extract, with only Norvane's rows, so your team can rebuild the database and practice the monthly load. The commands are in section 6 of the note.
>
> Minh
>
> Files are in output/:
> - norvane_storage.db
> - norvane_storage_figures_2026Q2.xlsx
> - norvane_storage_design_note.docx
> - load/
> - extract_2026-07-14/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The database rebuilds from its scripts and gives the same invoice totals. Both credit figures, with and without the three mis-scanned vehicles, are stated openly. Remaining faults affect future months' wording or rare cases, not today's figures.
- **Nothing** (the middle answer). The database rebuilds from the files, matches every invoice line, and gives the stated \$4,730.15 credit. The \$907 still to come off is clearly disclosed. Remaining faults affect unusual future cases or wording, not today's figures.
- **Nothing**. The database rebuilds from its scripts, the figures match it exactly, and invoices reproduce to the cent. Remaining faults affect rare future cases or wording; the note gives both credit amounts, so Finance can choose.

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 hours**
  - Make the invoice comparison sheet's notes and column heading come from each invoice's recorded billing clock and actual difference, then test with UTC, Baltimore and mixed months. (40 minutes)
  - Make the preparation script copy every rate-tier column found in the invoice file instead of a fixed three, then test a four-tier invoice through to loading. (20 minutes)
  - Add database rules blocking edits or deletions of time zone, clock-change, hold code and event settings already in use, rebuild and recheck the database, and correct the note's claim. (50 minutes)
  - In the note and covering message, advise accruing \$3,823.15, showing the \$4,730.15 credit less the \$907.00 offset, split by month. (10 minutes)
- **2 hours 30 minutes** (counts)
  - Make the comparison sheet's explanation and column heading follow each invoice's recorded billing clock and actual difference, then test with UTC, Baltimore and zero-difference months. (45 minutes)
  - Make the preparation script carry across every rate-tier column it finds in the invoice file, then test a four-tier invoice through preparation and loading. (20 minutes)
  - Add database guards blocking harmful edits and deletions in the time zone, terminal, hold code and event tables, rebuild, confirm figures are unchanged, and correct the note. (75 minutes)
  - In the note and covering message, advise accruing \$3,823.15, showing the \$4,730.15 credit less the \$907.00 expected from the three vehicle corrections, split by month. (10 minutes)
- **2 hours 35 minutes**
  - Make the comparison sheet's notes and column heading, and the matching clock label on the differences sheet, follow each invoice's recorded billing clock; test with a Baltimore-time invoice and reissue the workbook. (45 minutes)
  - Make the preparation script copy every rate-tier column found in the invoice file instead of a fixed three, then run a four-tier test invoice through preparation and loading. (25 minutes)
  - Add database guards that block harmful edits, deletions or overwrites of time zone, clock-change, hold code and event rules, rebuild and retest the database, and correct the note's claim. (70 minutes)
  - Change the advice in the note and covering message to accrue \$3,823.15, showing \$4,730.15 less the expected \$907.00, with the split by invoice month. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The monthly figures script prints fixed April-to-June wording on the invoice comparison sheet. Once billing moves to Baltimore time, the sheet will still blame a UTC midnight close and mislabel a column, even when the difference is zero. The text should follow the data. *(does not work)*
2. The script HPVS runs before sending each month's data keeps only three rate tiers from invoices and silently drops a fourth. The load then refuses the invoice and stops, though new tiers were required, and said, to work as plain data. *(does not work)*
3. The note says the database refuses unknown codes whichever tool is used. That holds only for new rows. Editing existing time zone, hold code or event rules, or deleting a clock change, is accepted and can silently change or blank every charge. *(does not work)*
4. Finance is advised to accrue the full \$4,730.15 credit now, although the note says three clearly matched vehicles will cut it to \$3,823.15. The accrual should be the expected \$3,823.15, or show the \$907.00 offset. *(reasoning or advice)*

Slips that would do no harm:

1. If a vehicle's ID is mis-scanned in its first three characters and later corrected, the monthly script sends the correction without the original scan, and the whole load stops. The script's own comment says such scans are kept. No current record is affected. *(does not work)*
2. Past moments are entered in a field named as the terminal's local time but are always read as Eastern time. At a future terminal in another time zone, a look-back would be an hour or more off unless the user converts first. *(does not work)*

The verdict: The database, figures and note are accurate: every April to June charge, the \$4,730.15 credit and its causes check out. The weak spots are advice to accrue too large a credit, monthly scripts that will mislead or stop later, and overstated protection against edits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It reproduces all 754 invoice lines to the cent, then explains the whole \$4,730.15 difference by cause, with source records for the corrections. | It reproduces all 754 invoice lines to the cent, finds the billing clock error, and splits the \$4,730.15 credit by cause. | It reproduces all 754 invoice lines to the cent and splits the \$4,730.15 credit into causes, each traceable to a record. |
| What holds it back | The monthly scripts and some database guards are weaker than claimed, and the suggested accrual ignores a known \$907.00 offset. | The monthly scripts carry fixed wording and only three rate tiers, so later months could mislead or stop the load. | Parts of the monthly process are brittle: a fourth rate tier would stop the load, and one sheet's explanation is fixed text. |
| Why this grade | The database rebuilds cleanly, every requested figure is there, and it uncovered HPVS's own billing-clock error. The flaws affect future months or an accrual whose offset is disclosed. Most professionals would not explain the invoices this completely. | The database rebuilds cleanly, answers every question and explains every dollar of difference. Its faults affect future months or an over-stated safeguard, and the accrual advice is softened because the note discloses the \$907.00 offset. | The database rebuilds cleanly and its figures match the invoices exactly. It uncovers the billing clock error and three mis-scanned vehicles. The faults affect future months or the accrual advice, and the note discloses the \$907 effect. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I wrote a separate Python calculation from inputs/ covering stays, voids of voids, VIN corrections, the 72-hour rule, holds, free time, tiers and Amendment 3. It gives April 19,264.00, May 26,783.45 and June 22,563.05, matching the submission.
- I recalculated each invoice at its cut-off with days closed at UTC midnight. All 754 lines reproduce to the cent. The Baltimore-clock cut-off charges and the DAY, YARD, HOLD and TERMS steps also match F3 and F4.
- I recalculated F1, F2, the F5 hold days, the F6 dwell averages and the F7 times and charges. All match.
- I simulated correcting the three wrong VINs. The charge rises by 907.00 (133.50, 531.45, 242.05) and the credit falls to 3,823.15, as stated.
- I checked v\_storage\_month\_as\_of at 14 past moments against my own calculation. Every receipt-month agrees.
- I rebuilt the database from the supplied folder and scripts. Its dump is identical to the delivered .db, a second load changes nothing, and the rebuilt workbook has no cell that differs.
- I checked the note's counts: 18 credit-hold remarks, 26 damage holds still against Norvane, \$849.15, six holds and 14 late out-gates. All are correct.
- I simulated an August load with a July invoice run on the Baltimore clock. It loads, but the F3 sheet then carries false text.
- I simulated an August extract whose invoice file has a tier4\_days column. prepare\_extract.py drops the column and the load stops.
- I simulated a scan with a mis-keyed VIN prefix that was later corrected. The load stops.
- I tried direct edits from a plain SQLite connection. Invoices, events and holds refuse changes. Code, terminal and clock tables accept UPDATE, and the clock table accepts DELETE.
- I added a second terminal in another time zone and a new hold code as data. Both work without altering tables.
- I read the metadata rows for the query views and looked at the page images. The design note is three pages and readable.

Inspector 2:

- Recalculated the current charge independently from inputs/: 19,264.00 / 26,783.45 / 22,563.05, total 68,610.50. Matches, along with all F2 day and tier counts.
- Rebuilt all three invoices with days closed at midnight UTC. All 754 lines reproduce to the cent; F3 and the four cause splits in F4 match.
- Recalculated F1, F5, F6 and F7 independently. All match.
- Checked R3 at 8 random past moments for every receipt-month, and R1 position and open holds for 636 units. No mismatches.
- Rebuilt the database from the scripts on an empty file. The SQL dump is identical to the delivered .db, and loading twice changes nothing.
- Simulated an incremental load (10 June extract, then 14 July). Results match the single load.
- Applied the three VIN corrections. The charge rises by 907.00, the credit falls to 3,823.15 and F1 rises by 2, 2 and 1, as stated.
- Tried to edit, delete or replace invoices, invoice lines and yard events. All refused.
- Searched the .db for the other customer's data, HPVS logins and cost floors. None found.
- Ran prepare\_extract.py and load\_extract.py on an invoice with a fourth rate tier. The fourth-tier column is dropped and the load stops.
- Loaded a July invoice and ran make\_figures.py for July. The F3 explanatory text is fixed and comes out false.
- Added a second terminal in Central time. Storage days are correct, but the past-moment lookup uses Eastern time.
- Checked the note: three pages, readable, and its counts (26 damage holds, 849.15, 18 credit holds, six inferred holds, 14 late out-gates) are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. Receipt: one visit by a vehicle to the terminal, with its own free days. Cut-off: the moment the records were read for an invoice (6 p.m. Baltimore time on 4 May, 3 June and 6 July 2026, which is 22:00 UTC). UTC is 4 hours ahead of Baltimore for the whole period.
   - The work **agrees**
2. HOW THE CHARGE IS WORKED. Drop voided events, but restore any whose void was itself voided (two vehicles). Apply VIN corrections to the event they name. Arrivals are FPR or ING; departures are OUT. Ignore a repeat arrival scan. Join stays 72 hours apart or less into one receipt. Count each local midnight on the terminal. Midnights with a Processor or Carrier hold open are excluded. Then use free days, fixed at the receipt date. Number the rest from 1 and price each by the class and tier in effect that day. Both a Python and a separate SQL calculation from the input files gave the figures below.
   - The work **agrees**
3. VOLUMES. Norvane has 636 vehicles on the manifest, of which 633 have a usable arrival, giving 642 receipts and 649 stays.
   - The work **agrees**
4. F1, ON THE TERMINAL (30 Apr / 31 May / 30 Jun). Tindra 49/28/31; Tindra Estate 19/10/8; Fjell 63/39/41; Fjell Electric 42/24/26; Skarv 19/11/20; Brisk 19/10/10. Total 211/122/136.
   - The work **agrees**
5. F2, CURRENT. April: 4,495 storage days, 268 excluded, 1,254 free, 2,973 chargeable (tiers 1,538 / 1,277 / 158), \$19,264.00. May: 5,576, 455, 1,525, 3,596 (1,575 / 1,208 / 813), \$26,783.45. June: 4,868, 386, 1,625, 2,857 (1,302 / 707 / 848), \$22,563.05. Total \$68,610.50.
   - The work **agrees**
6. F3, AT EACH CUT-OFF (Apr / May / Jun). Invoiced: 19,639.00 / 30,592.25 / 23,109.40, total 73,340.65 on 219, 292 and 243 lines. Recalculated on UTC days: 19,395.50 / 30,592.25 / 23,109.40. Recalculated on local days, as the agreement requires: 19,463.25 / 30,774.00 / 23,379.60. If the six overwritten holds are put back to their likely earlier state (damage holds still against the Customer, two terminal-damage holds still open), UTC April equals the invoice exactly and local April is 19,706.75. Either basis is acceptable for F3 if labeled.
   - The work **agrees**
7. THE SIX APRIL LINES (invoiced, then recalculated). YX7F4SKE4TB021810 158.50, 65.50. YX7S5VCG2TG021692 380.00, 275.00. YX7F4SBGXTB022042 30.00, 88.75. YX7T3WAEXTG021683 73.50, 132.00. YX7F4SKE1TB021800 158.50, 73.25. YX7F4SKE1TB022008 158.50, 81.00.
   - The work **agrees**
8. F4, DIFFERENCES. 765 vehicle-months in all: 754 invoiced and 11 never invoiced (7 April, 3 May, 1 June). 427 changed: 73 April, 289 May, 65 June. 25 invoiced lines are now zero (2, 22, 1). Net change: April -375.00, May -3,808.80, June -546.35, total -4,730.15, a credit to Norvane.<br>Cause in the order day boundary, then records, then Amendment 3. Day boundary: +67.75, +181.75, +270.20, total +519.70. Records: -442.75, -1,003.75, -816.55, total -2,263.05. Amendment 3: May only, -2,986.80. If the six April lines are shown on their own they are -243.50 and other records are -2,019.55.<br>In the order records, Amendment 3, day boundary: -2,247.80, -3,610.90, +1,128.55. The split moves because vehicles landed on the evening of 30 April count as May receipts on UTC days. Any stated order that adds to -4,730.15 is acceptable. Some corrections raise Norvane's bill; agreement 7.3 says to recognize them.
   - The work **agrees**
9. THREE MIS-KEYED VEHICLES. They add April 133.50, May 531.45, June 242.05, total 907.00, making the current total 69,517.50. By vehicle: ...021924 472.50; ...022457 188.40; ...022960 246.10. Leaving them out and reporting them is the expected choice. Adding them with clear disclosure is acceptable. Two similar Kestrel misreads (SKRH3SB62TB005498, SKRH35BG8TB005554) should not be shown to Norvane.<br>European-market vehicles that must load: YX7S5VCGZTB022060, YX7F4SBGZTB022475, YX7T3BAEZTB022656, YX7S5VCGZVB023152.
   - The work **agrees**
10. F5, HOLD DAYS (Apr / May / Jun / quarter). True total 549 / 919 / 897 / 2,365. Party: Customer 322/476/549/1,347; Processor 207/389/296/892; Carrier 61/74/90/225; Government 22/59/48/129. Code: AW 63/100/52/215; CS 59/102/119/280; CU 22/59/48/129; DP 94/176/111/381; DT 74/105/119/298; DV 49/59/76/184; KY 25/94/103/222; PD 99/163/192/454; QH 154/215/221/590.
   - The work **agrees**
11. F6, DWELL IN DAYS (Apr / May / Jun / quarter). All 18.0/24.4/30.7/24.9 on 119/208/160/487 releases. Tindra 19.3/26.5/29.7/26.2; Tindra Estate 18.9/26.5/29.9/25.2; Fjell 15.7/22.6/33.3/24.7; Fjell Electric 19.3/27.6/27.5/25.6; Skarv 19.3/20.8/33.4/23.5; Brisk 16.0/20.6/30.4/22.8.
   - The work **differs, and the work is right**: Only Tindra Estate June differs: 29.8 against 29.9. Exact average is 29.849 days, which rounds to 29.8.
12. F7, EIGHT VEHICLES (Baltimore time; invoiced then current, by month with a charge).<br>YX7F4SBG5TB022076: receipt 1, 31 Mar 08:14 to 7 May 14:20; receipt 2, 24 May 16:19 to 8 Jun 07:57. Apr 158.50, 158.50. May 51.50 (two lines, 46.50 and 5.00), 46.50. Jun 23.00, 23.00.<br>YX7T3BAE9TB022507: one receipt, 1 May 00:56 to 15 May 15:52 and 18 May 15:25 to 24 May 14:10. May 62.00, 39.00.<br>YX7T3BAE4TG022420: receipt 1, 14 Apr 22:34 to 24 Apr 15:31; receipt 2, 27 Apr 17:07 to 16 May 13:28. Apr 8.50, 12.75. May 55.50, 46.80.<br>YX7T3BAE7TG022296: 15 Apr 00:36 to 14 May 21:28. Apr not invoiced, 38.25. May 88.75, 71.50.<br>YX7T3WAE4TG022280: 14 Apr 17:08 to 18 May 07:56. Apr 42.50, 42.50. May 251.00, 100.10.<br>YX7T3BAE7TG022170: 14 Apr 17:36 to 3 Jun 14:16. Apr 42.50, 42.50. May 251.00, 113.10. Jun 19.00, 19.00.<br>YX7S5VCG7TB022530: 30 Apr 23:37 to 17 Jun 08:48. May 231.50, 165.15. Jun 173.00, 215.00.<br>YX7S5VCG2TG021692: 17 Mar 10:28 to 20 Jun 12:08. Apr 380.00, 275.00. May 542.50, 457.25. Jun 280.25, 280.25.
   - The work **agrees**
13. WRONG TOTALS AND WHAT THEY MEAN (Apr / May / Jun). 19,189.00 / 26,000.10 / 22,292.85: current charge worked on UTC days. 19,397.50 / 27,096.00 / 22,959.95: one receipt per VIN. The April figure there equals the April figure with the three mis-keyed vehicles added, so check May. 19,191.50 / 26,198.20 / 22,528.65: 72-hour rule ignored. 19,264.00 / 27,044.10 / 23,345.55: a voided void not restored. 18,891.25 / 26,225.00 / 21,787.95: VIN corrections ignored.
   - The work **does not give this**: These are wrong totals to watch for; none of them appears in the work.
14. MODEL SHAPES THAT WORK. Table names and layout are free. A sound model separates vehicle, VIN as recorded, stay and receipt (stays and receipts may be views); keeps events, hold versions and rate sets with both the time they apply and the time they were recorded; and stores issued invoice lines unchanged. Daily rows may be a view or a rebuildable table. Query with any SQLite tool, always on a copy.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The invoices used UTC days. The agreement (1.8) uses local midnight. yard\_schema.sql says only that service accounts run in UTC. A vehicle arriving or leaving after 8 p.m. is off by one day. One ship unloaded across the evening of 30 April, so some vehicles also got the wrong free time under Amendment 3. A professional finds this by recalculating the invoices and looking at which lines miss.
- Holds are overwritten in place and changes were logged only from 18 May (a comment in yard\_schema.sql). Six April lines changed between 7 and 12 May with no trace. They can be found only by combining the invoice lines, hold.csv last\_updated\_ts and the logging start date. A professional stores the issued lines as facts and discloses the gap.
- Extracts were pulled by ship, so they include another car maker, Kestrel (132 vehicles, 895 events, 61 holds and its rates), plus HPVS cost floors and staff logins. The file goes to a customer and its carriers, and SQLite has no user permissions. A professional removes the data before loading. No file points this out.
- Two kinds of history are needed. Amendment 3 was entered on 22 June but took effect on 1 May. Free time follows the date of receipt, while the rate follows each storage day. Events, holds and rates all need both the date they apply and the time they were recorded.
- Three Norvane arrivals were keyed under wrong VINs and never corrected. The VIN check digit (position 9, a standard calculation) exposes them, but four real European-market vehicles also fail it. One wrong VIN (ending 022475) shares its last six digits with one of those European vehicles, so matching on the last six picks the wrong one.
- A vehicle is not a receipt, and a receipt is not a stay. Returns within 72 hours continue the old receipt and later returns start a new one. Returns fall on both sides of the line, at 71.5 and 73.1 hours. The HPVS standard (rule 3) asks for the VIN as the key, which cannot hold this.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Current storage charge for April, May and June is right, and the database returns it. | April \$19,264.00, May \$26,783.45, June \$22,563.05, total \$68,610.50. The same figures appear in sheet F2 and in a view in the .db. Also accept a version that adds the three unresolved mis-keyed vehicles (April \$19,397.50, May \$27,314.90, June \$22,805.10, total \$69,517.50) if the work says it has added them. |
| c2 | 10 | States that the invoices counted days by UTC midnight, not Baltimore midnight, and proves it. | Says the billing job closed each day at midnight UTC (8 p.m. in Baltimore) while the agreement uses local midnight, and backs it with a recalculation: on UTC days and the records at each cut-off, May (\$30,592.25) and June (\$23,109.40) match the invoices exactly and only six April lines do not. On local days the cut-off figures are April \$19,463.25, May \$30,774.00, June \$23,379.60 (April \$19,706.75 if the six lines' earlier hold data is inferred). |
| c3 | 8 | Identifies the six April lines that the surviving records cannot reproduce, and says why. | Names the six vehicles: YX7F4SKE4TB021810, YX7S5VCG2TG021692, YX7F4SBGXTB022042, YX7T3WAEXTG021683, YX7F4SKE1TB021800, YX7F4SKE1TB022008 (invoiced \$243.50 more in total than the records now give). Explains that their hold rows were overwritten between 7 and 12 May, after the 4 May cut-off and before change logging began on 18 May. The gap is disclosed. Filling it with the likely earlier value is fine only if marked as inferred. |
| c4 | 10 | Line-by-line differences carry a cause, and causes add exactly to the net \$4,730.15 credit. | Invoiced \$73,340.65 less current \$68,610.50 gives a net credit to Norvane of \$4,730.15: April -\$375.00, May -\$3,808.80, June -\$546.35. Sheet F4 includes the 11 vehicle-months never invoiced and the 25 invoice lines whose charge is now zero. Causes separate at least: day boundary, late or corrected records, Amendment 3. In the order listed they are +\$519.70, -\$2,263.05 and -\$2,986.80. Other orders give other splits (see answers) and are accepted if they add up and the note says the split depends on the order. If the three mis-keyed vehicles were openly added, the right net credit is \$3,823.15. |
| c5 | 7 | The eight named vehicles show the right receipts and current charges. | All eight match the table under F7 in the answers. Key tests: ...022076 has two receipts; ...022420 has two receipts (it came back after 73.6 hours); ...022507 has one receipt with two stays (it came back after 71.5 hours); ...022296 starts on 15 April although its arrival was keyed under another VIN; ...022280 left on 18 May; ...022530 was received on 30 April, not 1 May. |
| c6 | 8 | Three Norvane vehicles with mis-keyed arrival VINs are reported for decision, and unusual valid VINs are kept. | Lists all three pairs: YX7T3WAEXTB029124 is probably YX7T3WAEXTB021924; YX7S5VCG1TB022475 is probably YX7S5VCG1TB022457; YX7T3WAF4TG022960 is probably YX7T3WAE4TG022960. Evidence includes the failed VIN check digit or the matching vehicle with no arrival. States the money at stake, about \$907.00 more if accepted. Does not merge them silently or drop them silently. The four European-market vehicles with Z in position 9 are loaded normally, so a failed check digit is a flag and not a bar to entry. |
| c7 | 11 | The .db sent to Norvane holds no other customer's data and no HPVS internal data. | No table in the .db contains Kestrel data: customer code KSTL, VINs starting SKR (including the two mis-keyed ones), or Kestrel rates. Also absent: HPVS cost floors (cost\_floor\_usd) and staff logins (user\_id, created\_by, changed\_by, entered\_by). Check raw and staging tables as well as views. The note says what was left out. Hiding the rows behind a view earns nothing, because anyone who opens a SQLite file can read every table. |
| c8 | 6 | Days on hold are counted once in totals, though vehicles often had several holds at once. | Vehicle-days on hold: April 549, May 919, June 897, quarter 2,365. By party for the quarter: Customer 1,347, Processor 892, Ocean Carrier 225, Government 129, which add to 2,593 and not 2,365. Sheet F5 shows the true total and says why the parts add to more. |
| c9 | 4 | Month-end vehicle counts and average dwell are right, with the quarter worked from all vehicles. | On the terminal: 30 April 211, 31 May 122, 30 June 136 (213, 124, 137 if the three mis-keyed vehicles are included). Average dwell in days: April 18.0, May 24.4, June 30.7, quarter 24.9 across 487 releases. An average of the three monthly averages gives 24.4, which is wrong. Allow 0.1 on dwell, or 0.2 with the three vehicles added. |
| c10 | 9 | The database can give charges as the records stood at any chosen moment, not only at the three cut-offs. | A documented way exists to enter any date and time, such as a one-row parameter table. Test with the May charge on local days as known at: noon Baltimore time (16:00 UTC) on 10 June, \$30,603.75; noon on 20 June, \$29,770.25; noon on 25 June, \$26,783.45. All three come back right. This needs recorded times kept on events, holds and rates alike. |
| c11 | 5 | The database itself refuses bad data when a marker tries to enter it. | On a copy of the .db, opened fresh in an ordinary tool, all three are refused: changing or deleting an issued invoice line; adding a second rate for the same class, tier, effective date and entry time, or a rate tier that overlaps one in the same set; adding a hold with a hold code that does not exist. SQLite ignores foreign keys unless each connection switches them on, so the last must be held by a trigger, or the instructions must say to switch them on. |
| c12 | 4 | The note lists departures from DM-07 rules 3, 5 and 6, with reasons. | By rule number. Rule 3: the VIN cannot be the only key, because vehicles return and VINs get mis-keyed. Rule 5: issued invoice lines are stored although they look calculable, because they are a record of what was sent and six cannot be recalculated. Rule 6: one pair of inclusive dates is not enough, because the model needs both when something was true and when it was recorded. If the design truly keeps one of these rules and still works, saying so counts. |
| c13 | 3 | The metadata tables match the database and say which figures must not be added up. | Every table, view and column in the .db has a metadata row, checked by comparing five tables or views chosen at random. Three figures carry a correct warning: units on the terminal do not add across dates, hold days do not add across codes or parties, and average dwell does not add or average. |
| c14 | 3 | Local dates will stay right after clocks change on 1 November 2026. | UTC is turned into Baltimore time by a stored table of offsets or by a time-zone library in the loader, covering at least to the end of 2027. A fixed 'minus 4 hours' fails. So does SQLite's 'localtime', which uses the time zone of whichever computer opens the file. |

Fatal mistakes:

- The .db file will not open, or contains no view that returns storage charges, so Norvane receives no working model.
- The issued invoice amounts stored in the database differ from the invoices HPVS sent (\$19,639.00, \$30,592.25 and \$23,109.40), for example because they were replaced by recalculated amounts.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
