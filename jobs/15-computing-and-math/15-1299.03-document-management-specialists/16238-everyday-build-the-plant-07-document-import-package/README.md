# Build the Plant 07 document import package

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › everyday assignment for O\*NET task 16238

> **O\*NET task:** Implement electronic document processing, retrieval, and distribution systems in collaboration with other information technology specialists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a scanning vendor's delivery of completed home files into a validated repository load file, a matching control file and a list of held documents. |
|:---|:---|
| Employer (invented) | Rubidoux Homes Corporation, Riverside, CA |
| To hand over | Pipe-delimited load file, control file and Excel holds list |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Crawford, Corvane Systems  
> **To:** Frank Young, Document Management, Rubidoux Homes (frank.young@rubidouxhomes.com)  
> **Cc:** Madison Guzman; Walter Watkins; Peter Mejia  
> **Date:** Monday, September 14, 2026, 8:12 AM  
> **Subject:** Plant 07 import package, need it by noon Wednesday
>
> Frank,
>
> Cajon Imaging finished the first Plant 07 delivery on Friday. Images are in staging. I have the production import window Thursday 9/17 at 9 pm and need the import package from you by noon Wednesday.
>
> Please send the three files in the spec:
>
> 1. `RHC07_20260917_01.txt`, the load file. Every document that can go in now.
> 2. `RHC07_20260917_01.ctl`, the control file.
> 3. `RHC07_20260917_01_holds.xlsx`, everything from the delivery that isn't in the load file, with the reason and who has to act. Peter and Walter will work straight from this, so make it easy to sort out whose is whose. Put the count tie-out on a second sheet.
>
> Build it to spec v1.3 and the rules we agreed on the 9/9 call. The job rejects the whole file if one line fails, and I don't get another window until October. If something isn't clean, hold it. Don't guess at it.
>
> Attached:
>
> - Import spec v1.3
> - Notes from the 9/9 call
> - Cajon's index and image manifest for the delivery
> - Madison's home master extract, with the retailer list on the second tab
> - Plant 07 class and distribution tables
> - The Plant 03 pilot load and control files. They posted clean, so use them for the layout
>
> You don't need to open the images. The manifest has the page counts, sizes and checksums.
>
> Thanks,  
> Latoya
>
> Latoya Crawford  
> Implementation Lead, Corvane Systems

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CIS\_P07\_index\_20260911.csv](inputs/CIS_P07_index_20260911.csv) · CSV table, 61 KB
- [CIS\_P07\_manifest\_20260911.csv](inputs/CIS_P07_manifest_20260911.csv) · CSV table, 65 KB
- [Corvane\_Bulk\_Import\_Spec\_RHC\_v1.3.pdf](inputs/Corvane_Bulk_Import_Spec_RHC_v1.3.pdf) · PDF, 9 KB
- [P07\_class\_and\_distribution\_tables.xlsx](inputs/P07_class_and_distribution_tables.xlsx) · Excel workbook, 8 KB
- [P07\_home\_master\_extract\_20260908.xlsx](inputs/P07_home_master_extract_20260908.xlsx) · Excel workbook, 22 KB
- [Pilot\_closeout\_notes\_20260909.docx](inputs/Pilot_closeout_notes_20260909.docx) · Word document, 38 KB
- [RHC03\_20260820\_01.ctl](inputs/RHC03_20260820_01.ctl) · CTL file, 1 KB
- [RHC03\_20260820\_01.txt](inputs/RHC03_20260820_01.txt) · text, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RHC07\_20260917\_01.ctl](output/RHC07_20260917_01.ctl) · CTL file, 1 KB
- [RHC07\_20260917\_01.txt](output/RHC07_20260917_01.txt) · text, 186 KB
- [RHC07\_20260917\_01\_holds.xlsx](output/RHC07_20260917_01_holds.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Latoya,
>
> The Plant 07 import package is ready for Thursday's window. 629 of the 684 delivered items are in the load file, 31 are on hold, and 24 are left out on purpose.
>
> I checked the finished load and control files against spec v1.3, the 9/9 rules and the pilot layout, and found no errors. I couldn't check staging or the repository tables from here. Please confirm the Plant 07 directory groups are set up there, because one missing group would reject the whole file.
>
> | | Items |
> |---|---|
> | Images in the manifest | 682 |
> | Index lines with no image | 2 |
> | **Delivered** | **684** |
> | On hold | 31 |
> | Left out on purpose (14 batch control sheets, 6 images replaced by rescans, 4 duplicates) | 24 |
> | **In the load file** | **629** |
>
> The load file has 4,640 pages and 299,629,204 bytes. NOTIFY is Y on 540 documents and N on 89.
>
> **Who has the holds** (the sheet is sorted by person and can be filtered)
> - **Walter, 18:**
>   - 6 are MISC.
>   - 5 have no document date.
>   - 4 match no home.
>   - 3 have a serial and an order number that belong to different homes.
> - **Peter, 11:**
>   - 4 have page counts that don't match.
>   - 3 are images with no index line.
>   - 2 are index lines with no image.
>   - 2 have dates later than the scan date.
> - **You, 2:** CIS07-000024 and CIS07-000527 are over 50 MB. Their index data passes every other check, so they can go to the large-object loader.
>
> **Please sort out the boxes now.** They are due back to Walter Tuesday, but Peter needs the paper for his 11 holds. Ten of those are in boxes 07-014 to 07-016 and one is in the loose filing. He should either check them before the boxes leave or arrange it with Walter.
>
> **How I applied the rules**
> - 12 documents had a missing, unreadable or unknown serial and were matched on order number (rule 2).
> - 9 undated data plate, compliance certificate and HUD label records took the completion date from the home master (rule 6). I counted compliance certificates and label log sheets in that group, since the class table puts them in the same classes.
> - Some of Walter's lines have a note marked "Clue, not confirmed". These are only pointers for checking the paper, and I didn't load anything based on them.
>
> I added an Answer column to the Holds sheet for Walter and Peter to fill in and return. Released items go into a later load.
>
> Files are in output/:
> - RHC07_20260917_01.txt
> - RHC07_20260917_01.ctl
> - RHC07_20260917_01_holds.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the load file from the source files and all 629 lines matched exactly. The control totals and checksum agree, and every item left out is listed with the right reason and person to act.
- **Nothing** (counts). I rebuilt the load file independently from the source lists and agreed rules, and it matched exactly. The control totals agree, and all 55 left-out items are listed with the right reason and person.
- **Nothing**. I rebuilt the load file independently from the source files and rules, and it matched exactly. The control totals agree, and every left-out item is listed with the right reason and person. It can be sent as is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The package is ready to import: the load file matches an independent rebuild from the source files exactly, and the control totals agree. The holds list accounts for all 55 items left out, with clear reasons, owners and actions. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 629 load lines match an independent rebuild from the source files exactly, and the control totals and file checksum agree. | All 629 load lines, the control totals and the file checksum match an independent rebuild from the source files and agreed rules. | All 629 load lines match an independent rebuild from the source files exactly, and the control totals and file checksum agree. |
| What holds it back | The holds list puts everyone on one wide sheet with small print, so Peter and Walter must filter to their own rows. | The holds sheet is wide and prints very small, and some rows repeat generic instructions. | Routine no-action items share one sheet with the holds, and the tie-out carries more tables than anyone needs. |
| Why this grade | One bad line would reject the whole file, and there are none. All 55 left-out items are listed with the right reason, owner and next step, plus useful clues marked as unconfirmed. Most professionals would slip somewhere. | One bad line would reject the whole import, and there are none. Every held item has the right reason and owner, useful clues are marked unconfirmed, and the counts tie out. Most professionals would slip somewhere. | One bad line would sink the whole import until October, and none was found. Every doubtful item is held with a named owner, a clear action and helpful clues. Most professionals would slip somewhere across 684 items. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the load file from the source lists and agreed rules, and it matched exactly. The control totals agree, and every item left out is listed with the right reason, person and action.
- **Nothing** (counts). Rebuilding the load file from the supplied records gave an identical result, line for line. The control totals and checksum agree, and every item left out is listed with a correct reason and person to act.
- **Nothing**. I rebuilt the load file independently from the source files and rules, and it matched exactly. The control totals agree, and every held or left-out item is listed with the right reason and person.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The package is ready to use. A separate rebuild from the source files matched the load file exactly, all control totals agree, and every held or left-out item is listed with the right reason and person. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 629 load lines match an independent rebuild from the source files and agreed rules, so the all-or-nothing import should pass. | All 629 load lines follow the spec and agreed rules exactly, so the all-or-nothing import should pass on its data. | All 629 load lines match an independent rebuild from the source files, field for field, with the correct sort order, totals and checksum. |
| What holds it back | Holds and no-action items share one long sheet, and some tie-out figures are typed in instead of calculated. | The 16-column holds sheet prints very small, and a few tie-out figures are typed in rather than calculated. | The holds sheet is wide and prints small, and a few tie-out figures, such as held bytes, are typed in rather than calculated. |
| Why this grade | One bad line would reject the whole import, and every line checked out. Each held item has the right reason, owner and next step. The message also warns about the boxes leaving before Peter can check them. | I rebuilt the load file from the source data and it matched line for line. Every held item has the right reason and owner, with useful clues. The message also warns about boxes leaving before Peter can check them. | One bad line would sink the whole import, and I found none. Every held item has the right reason and owner, and the message flags a clash over who needs the paper boxes. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the load file independently from the index, manifest, home master, class tables, spec v1.3 and the 9/9 rules: all 629 lines match the submission in every field, including sort order and REC\_NO
- File format: UTF-8 with no byte order mark, CR/LF after every line including the last, header and 18 fields correct
- Control file: 629 records, 4,640 pages, 299,629,204 bytes, all class counts, NOTIFY\_Y 540 and the SHA-256 of the load file all recomputed and correct
- Holds sheet: the 55 items match my own list exactly (31 Hold, 24 Not loaded), with the right reason and person on each
- As-keyed type, serial, order, date, batch, box and index page count compared with the CIS index for every holds line: no differences
- Clue notes for 000018, 000184, 000350, 000522, 000592 and 000669 checked against neighbouring index lines and home master dates: all true
- Tie-out sheet: item, page and byte totals, hold and not-loaded bytes, by-person, by-reason and by-batch counts all recomputed and correct; differences are zero
- Rescans (6) and duplicate checksums (4) traced: the right image is loaded and the right one left out
- Message claims checked: 12 matched on order number, 9 dated from the home master, 18/11/2 hold split, and Peter's 10 boxed plus 1 loose item are all correct
- Page images viewed: the sheets are readable, sorted by person and nothing is cut off; the filter is set on the full Holds range

Inspector 2:

- Rebuilt the whole load file in code from the index, manifest, home master and class tables using rules 1-10 and spec v1.3. All 629 lines match the submission in every field and in the same order.
- Load file format: header matches the pilot, CR/LF on all 630 lines, no BOM or quotation marks, no empty or over-length fields, and no double-loaded checksum or image over 50 MB.
- Control file: same names and order as the pilot, CR/LF line ends. Record count 629, pages 4,640, bytes 299,629,204, all 11 class counts, NOTIFY\_Y 540 and the SHA-256 of the load file all recompute correctly.
- Holds list: my own list of 31 holds and 24 left-out items matches the 55 rows exactly, with the right reason and owner on each. The vendor-keyed values agree with the index.
- Holds details: the 'Clue, not confirmed' notes I checked against the index and home master (neighbouring papers, ship dates, invoices, swapped digits) are true.
- Tie-out sheet: items, pages and bytes for delivered, held, not loaded and loaded all recompute, as do the by-reason and by-batch tables. Every difference is 0.
- Message: the counts by person and reason, 12 order-number matches, 9 completion-date fills, 540 Y / 89 N, and the box split for Peter's holds (10 in boxes, 1 loose) are all correct.
- Page images of the workbook: readable, sorted by person, with the filter and frozen header in place and no hidden columns or sheets.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The load file has 629 documents for 62 homes: 681 index lines, less 14 batch cover sheets, 6 images replaced by rescans, 4 duplicate images and 28 held index lines.
   - The work **agrees**
2. Control totals are PAGE\_TOTAL 4,640 and BYTE\_TOTAL 299,629,204, summed from the manifest for the 629 loaded files.
   - The work **agrees**
3. Class counts: BOL 85, COR 12, DPL 62, HBR 60, INS 50, INV 58, LBL 62, MCO 62, QAC 59, SVO 75, WRC 44.
   - The work **agrees**
4. NOTIFY is Y on 540 documents (53 homes shipped on or after 2025-09-17) and N on the other 89 (9 homes).
   - The work **agrees**
5. There are 31 holds: 6 MISC (148, 186, 291, 363, 657, 673), 5 with no date (124, 293, 522, 571, 643), 4 with no home match (184, 350, 592, 669), 3 serial/order conflicts (018, 455, 667), 4 page-count differences (105, 212, 298, 479), 2 dates after scan date (082, 677), 2 missing images (255, 473), 3 images with no index line (166, 383, 602), 2 over 50 MB (024, 527). Numbers are the last digits of CIS07-000nnn.pdf.
   - The work **agrees**
6. Holds by owner: Walter Watkins 18 (MISC, no date, no match, conflicts), Peter Mejia/CIS 11 (page counts, late dates, missing and unindexed images), Latoya Crawford 2 (over 50 MB).
   - The work **agrees**
7. Left out on purpose, 24 items: 14 batch cover sheets, 6 rescanned originals (122, 227, 251, 326, 405, 422) and 4 second copies (214, 394, 437, 454). Tie-out: 681 index lines + 3 unindexed images = 684 = 629 loaded + 31 held + 24 not loaded.
   - The work **agrees**
8. Fixed by rule and loaded: 12 documents matched on order number, 7 serials with letter O or I read as digits, 4 with an unknown order number ignored, and 9 data plate or HUD label records dated from the completion date. With rows in spec order, the finished load file has SHA-256 9d3a92703d4c90818d1b3d791a772467076b34dfb219847ca0beb6fcb3df9628.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [16238-everyday](../../../../grader-tests/16238-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
