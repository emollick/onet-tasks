# Catalog the August no-copy library shelf

[All jobs](../../../README.md) › [Education](../../README.md) › [Librarians and Media Collections Specialists](../README.md) › everyday assignment for O\*NET task 22416

> **O\*NET task:** Code, classify, and catalog books, publications, films, audio-visual aids, and other library materials, based on subject matter or standard library classification systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Create original MARC catalog records, call numbers and spine labels for twelve new books, recordings, kits and models in a hospital system's medical library. |
|:---|:---|
| Employer (invented) | Yellow House Health Medical Library, Lubbock, TX |
| To hand over | MARC record file (.mrc), readable copy (.mrk) and spine label sheet (PDF) |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Folake Stephens, Manager, Medical Library, fstephens@yellowhousehealth.org  
> **To:** Dylan Wong  
> **Cc:** Natalie Murray  
> **Date:** Monday, August 17, 2026  
> **Subject:** August no-copy shelf
>
> Good morning Dylan,
>
> Thank you for getting the July backlog down. The cart looks wonderful.
>
> Next up is this month's no-copy shelf: twelve titles, seventeen pieces. Natalie and I searched OCLC and the Library of Congress for all of them and found nothing usable, so each one needs an original record. It's a nice mix this time, with Mr. Baker's gift of the hospital history, the code blue DVD from Dr. Gutierrez and Gabriel, George's polio nurses, a baby doll and a knee.
>
> Natalie scanned the title pages, versos, cases and labels, and she measured and counted everything, so you shouldn't need to pull the pieces. Her receiving sheet has the barcodes, branches and shelving. I've also attached our local practices, the class number sheet, and Friday's exports of the shelflist and authority headings.
>
> By end of day Wednesday, could you please send me:
>
> 1. The twelve finished records in one MARC file, `nocopy_aug2026.mrc`, with call numbers, subjects and item fields all in, ready to load.
> 2. The same records as `nocopy_aug2026.mrk`, so I can read them over.
> 3. Spine labels for all seventeen pieces, `labels_aug2026.pdf`, for Natalie to print.
>
> Jason Thibodeaux in IT is loading the file into Koha on Thursday morning, and Natalie will label that afternoon. The Postpartum nurses have already asked twice about the baby kit, so they'll be very glad to see it on the shelf.
>
> Thank you, as always. I really do appreciate the care you take with these.
>
> Warmly,  
> Folake
>
> Attachments: nocopy_shelf_scans_aug2026.pdf, receiving_sheet_aug2026.xlsx, local_cataloging_practices.docx, nlm_quick_sheet.pdf, shelflist_export_2026-08-14.csv, authority_headings_2026-08-14.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [authority\_headings\_2026-08-14.csv](inputs/authority_headings_2026-08-14.csv) · CSV table, 13 KB
- [local\_cataloging\_practices.docx](inputs/local_cataloging_practices.docx) · Word document, 39 KB
- [nlm\_quick\_sheet.pdf](inputs/nlm_quick_sheet.pdf) · PDF, 39 KB
- [nocopy\_shelf\_scans\_aug2026.pdf](inputs/nocopy_shelf_scans_aug2026.pdf) · PDF, 2.2 MB
- [receiving\_sheet\_aug2026.xlsx](inputs/receiving_sheet_aug2026.xlsx) · Excel workbook, 9 KB
- [shelflist\_export\_2026-08-14.csv](inputs/shelflist_export_2026-08-14.csv) · CSV table, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [labels\_aug2026.pdf](output/labels_aug2026.pdf) · PDF, 3 KB
- [nocopy\_aug2026.mrc](output/nocopy_aug2026.mrc) · MRC file, 23 KB
- [nocopy\_aug2026.mrk](output/nocopy_aug2026.mrk) · MRK file, 21 KB

labels\_aug2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="labels_aug2026.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Folake,
>
> The August no-copy shelf is finished: twelve records with seventeen item fields, the readable copy, and one page of labels. The barcodes match Natalie's sheet, and none is already on the shelflist. All the ISBNs check out. I checked the file's structure here but couldn't test it in Koha, so Jason may want to stage it before he commits the load.
>
> | Tray | Title | Call number |
> |---|---|---|
> | 1 | Rural stroke nursing, 2nd ed. | WY 160.5 A38 2026 |
> | 2 | Dust, heat, and machinery | WA 400 S68 2026 |
> | 3 | The first five minutes | DVD WG 205 F57 2026 |
> | 4 | Vivir con diabetes | WK 850 C368 2025 |
> | 5 | Bringing baby home | KIT WS 113 B75 2025 |
> | 6 | Fifty years on Nineteenth Street | WX 28 Y45 H63 1974 |
> | 7 | Reducing catheter-associated urinary tract infection (DNP project) | WX 167 G74 2026 |
> | 8 | Rural emergency medicine, v.1–2 | WB 105 R87 2025 |
> | 9 | Reading the 12-lead | WG 140 A24 2026 |
> | 10 | When Mom forgets | WT 155 W584 2026 |
> | 11 | Iron lung summer | CD WC 555 R53 2026 |
> | 12 | Functional knee joint with ligaments | MODEL WE 870 F86 2025 |
>
> **Please look at these before Thursday:**
> - **Iron lung summer:** I entered it under George Rice as interviewer, since he is the only person credited on the case front. If you prefer title entry, the Cutter becomes I76, and the record, item field and label would all need to change. It has the CD prefix because only books go without one in local history.
> - **Vivir con diabetes:** Cárdenas files between Campbell (C36) and Carter (C37), so I used C368.
> - **When Mom forgets:** Withers already has W58, so Witherspoon is W584.
> - **Hospital history:** The book has no printed date. I used [1974], from the October 1974 preface and the Christmas 1974 inscription, and a note in the record says so. The inscription is to "Dr. Baker" and the donor is Tyrone Baker. I did not assume they are the same person.
> - **Polio interviews, sound:** They are recorded as mono on the strength of Natalie's listening. Nothing on the case or discs says so.
>
> **For your authority work after the load, these names were not in the file:**
> - **Trays 2–4:** Dana M. Ostrowski, Reggie Tillotson, William Gutierrez, Gabriel Patterson, Rosalinda Cárdenas, Mateo Luján, Beatriz Holguín
> - **Trays 6, 8 and 9:** Eleanor Pruitt Hodge, Jonah R. Whitlock, Priya Venkataraman, Luis A. Montemayor, Naomi Feld Abernathy
> - **Tray 10:** Carla Jean Witherspoon, Deepa Raman
> - **Tray 11:** George Rice, Wilma Jean Stokes, Ruby Castañeda, Lavonne Teeter, Dorothy Ann Mims
> - **Tray 12:** Burr Oak Anatomicals (Firm)
>
> Every subject and genre heading was already in the file. Joseph Green is under the existing heading for the nurse, not the cardiologist.
>
> **For Natalie:** please print the labels at 100%, not "fit to page," so they come out at 1 x 1½ inches. They run in shelf order, reading across.
>
> Files are in output/:
> - nocopy_aug2026.mrc
> - nocopy_aug2026.mrk
> - labels_aug2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 8 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 minutes**. Call numbers, barcodes, labels and descriptions match the source sheets, and the load file is sound. But anyone searching by subject for child or pregnancy emergencies would miss a set that devotes a whole volume to them.
  - Add subject headings for children and pregnancy to the two-volume Rural Emergency Medicine record, replacing near-duplicate ones, in both the load file and the reading copy. (6 minutes)
- **8 minutes** (counts). The records, call numbers, barcodes and labels match the source sheets and house rules, and the file is sound. One record's subjects ignore half its content, so people searching by subject would miss the children and pregnancy volume.
  - Give the two-volume Rural Emergency Medicine subject headings for children, pregnancy and childbirth, drop the near-duplicate emergency headings, and save the change in both record files. (8 minutes)
- **10 minutes**. Call numbers, barcodes, item details and labels match the source papers, and the load file is sound. But anyone searching by subject for children's or pregnancy emergencies would miss a \$330 set, half of which covers them.
  - In the Rural Emergency Medicine record, replace the near-duplicate emergency subject headings with ones for children, pregnancy and childbirth, in both the load file and the reading copy. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The subject headings for the two-volume Rural Emergency Medicine cover only general and rural emergency care, with three near-duplicates. Volume 2 is all about children, pregnancy and childbirth, so headings such as Pediatrics and Pregnancy Complications should be there. *(missing)*

The verdict: All twelve records and seventeen labels are complete, match the receiving sheet, follow the library's rules and look ready to load. The one gap is the emergency medicine set, whose subject headings ignore its volume on children and childbirth.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Call numbers, barcodes, copies and name headings follow the library's own rules throughout, and the load file is valid and matches the readable copy exactly. | All twelve records follow the library's own rules, with correct call numbers, name forms and item fields, in a file that is structurally sound for loading. | All twelve records are valid, load-ready and follow the house rules, including the tricky call numbers that had to fit around books already shelved. |
| What holds it back | Subject headings for the two-volume emergency set ignore volume 2, so searches for pediatrics or pregnancy will miss it. | The Rural Emergency Medicine set has no subject headings for children, pregnancy or childbirth, so searches on those topics will miss volume 2. | Subject headings for the two-volume emergency medicine set ignore volume 2, so searches for pediatrics or pregnancy will not find it by subject. |
| Why this grade | All twelve records and seventeen labels are ready to load and print, and the tricky shelving numbers and hospital names are right. One set needs two subject headings added, a few minutes' fix. | The file can load Thursday and the seventeen labels are ready to print. Tricky call numbers, names and dates were handled correctly. One record needs a few extra subject headings, a quick fix that does not block use. | The file can be loaded and the labels printed as they stand, with call numbers, barcodes and branches right throughout. One record needs two or three better subject headings, a quick fix; most cataloguers would leave more slips. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve records are complete and readable, and follow the library's rules. Shelf numbers avoid clashes, barcodes and prices match the receiving sheet, and all seventeen labels are the right size and order. Judgment calls are clearly explained.
- **Nothing** (counts). All twelve records, seventeen item entries and seventeen labels match the scans, receiving sheet and library rules. The load file is sound and identical to the readable copy, and judgement calls are clearly flagged.
- **Nothing**. All twelve records and seventeen labels match the scans, receiving sheet and house rules. The load file is well formed and agrees with the readable copy. The judgment calls are sound and clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All twelve records, seventeen item entries and seventeen labels match the scans, the receiving sheet and the library's own rules, and the file is soundly built. Judgement calls, such as filing the polio interviews under the interviewer, are clearly flagged. Nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every call number, barcode and item field follows the library's local rules and agrees across the load file, the readable copy and the labels. | All twelve records follow the library's own rules, with correct call numbers, matching barcodes and a structurally clean file ready to load. | All twelve records follow the library's own rules, with correct call numbers, item data and format coding across books, discs, kit and model. |
| What holds it back | Entering the polio recordings under the interviewer is a debatable choice, and changing it would mean redoing a call number and label. | The polio interviews are entered under the interviewer, a debatable choice that would mean changing record, item and label if the manager disagrees. | A few choices are debatable, such as entering the oral history under its interviewer, and the Koha load was not tested. |
| Why this grade | All twelve records are complete, the file is soundly built, tricky shelf numbers are settled correctly and labels are ready to print. The covering note flags the few real judgment calls. Most working cataloguers would slip somewhere. | Records, readable copy and labels agree with each other and with the source sheets. The tricky shelf numbers and look-alike names are handled correctly, and the few judgment calls are flagged before loading day. | The catalog file reads cleanly, and shelf numbers, barcodes and labels match the sources. It handles the tricky items correctly and flags the real judgment calls. Most catalogers would slip somewhere across so many formats. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed nocopy\_aug2026.mrc byte by byte: 12 records. Leader lengths, directories and terminators are all valid, it is UTF-8, and no 001/003/005 is present
- Compared .mrc with .mrk field by field: identical
- Checked 008 length (40) and coded positions against the scans for every record, and the 007s for the DVD, CD and kit: consistent with the pieces
- Compared all 17 952 fields with the receiving sheet (barcode, branch, location, date, source, volume, copy, value, item type, \$7): all match
- Checked the 17 barcodes against the shelflist: none already in use
- Worked out all 12 class numbers and Cutters from the quick sheet, Cutter table and shelflist. This covered the third-digit cases C368 and W584, the conference and new-edition reuse, the WX 28 double Cutter, and the polio history at WC 555: all agree
- Check digits on all 9 ISBNs: valid
- Checked every 650/651/655 heading and qualifier against the authority file: all present. Joseph Green (Nurse) is the right form
- Checked the message's list of names not in the authority file: correct
- Compared titles, statements of responsibility, imprints, extents, timings, notes and summaries with the 24 scan pages and the description sheet: no wrong transcription found. DVD chapters add to 24:00, and CD tracks to 62 and 66 min.
- Checked the local practice requirements (520, 505, 541, 590, 502, 264 second indicator 0, 490/830, added entries, 336-338, format prefixes): met
- Labels: 17 labels in correct shelf order, each 1 x 1.5 in., bold sans serif, with correct line breaks, barcodes and branches. All are legible with nothing overflowing

Inspector 2:

- MARC structure: 12 records, 17 item fields; record lengths and base addresses are correct, every 008 is 40 characters, and there is no 001, 003 or 005.
- .mrk compared with .mrc field by field: no differences.
- All 17 barcodes, branches, locations, item types, sources, dates, values, copy and volume numbers match the receiving sheet; none of the barcodes is already on the shelflist.
- All ISBN check digits are valid and the ISBNs match the scans.
- Cutters reworked from the section 7 table and checked against the shelflist: all hold, including C368 (between C36 and C37), W584 (after W58), and reuse of A38 and S68.
- Class numbers checked against the quick sheet and local rules 2.4 to 2.9 (polio in WC 555, CAUTI in WX 167, Y45 plus second Cutter for the hospital history): correct.
- Every subject, qualifier and genre heading is in the authority file; the message's list of names not in the file is complete, and the right Joseph Green is used.
- Transcription, paging, dates, running times (24:00, and 62 + 66 = 128 min.), notes and summaries compared with the scans and the receiving sheet: they agree.
- Fixed-field, 007 and 33X/34X codes checked position by position for book, DVD, kit, manuscript, set, CD and model: appropriate.
- Local practice points checked (655 local for PFRC, 541/590 for gifts, 610 period name, 264 \_0 and 502, 490/830, 952 \$7 for LOCHIST): all present.
- Labels: 17 boxes measured at exactly 72 x 108 pt (1 x 1.5 in), in shelf order, lines broken correctly, barcode and branch outside each box, nothing clipped.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Counts: 12 bibliographic records, 17 item (952) fields and 17 labels. Pieces per tray 1-12: 1,1,2,3,1,1,1,2,2,1,1,1, with barcodes, branches, dates and values matching the receiving sheet.
   - The work **agrees**
2. Call numbers fixed by earlier holdings: tray 1 WY 160.5 A38 2026 (same class and Cutter as the 2019 edition); tray 2 WA 400 S68 2026 (same as the 12th and 13th symposia).
   - The work **agrees**
3. Call numbers needing a third Cutter digit: tray 4 WK 850, between Campbell C36 and Carter C37, so C361-C369 (C365 typical) 2025; tray 10 WT 155, after Withers W58 and before Wolfe W65, so W581-W589 (W585 typical) 2026.
   - The work **agrees**
4. Other call numbers from the quick sheet and Cutter table: tray 3 DVD WG 205 F57 2026 (Cutter skips 'The'); tray 5 KIT WS 113 B75 2025; tray 6 WX 28 Y45 H63 1974; tray 7 WX 167 G74 2026; tray 8 WB 105 R87 2025 (v.1 and v.2, date of first volume); tray 9 WG 140 A24 2026; tray 11 CD WC 555 I76 2026; tray 12 MODEL WE 870 F86 2025. Prefixes appear in 952 \$o and on labels, not in 060.
   - The work **differs, and the work is right**: Only tray 11 differs: R53, not I76. Rice is the credited interviewer, so his Cutter is defensible, and it was flagged.
5. Leader/06 types: a for trays 1, 2, 4, 6, 8, 9, 10; g for the DVD; o for the kit; t for the DNP project (264 \_0 and 502); i for the interviews; r for the model. Discs also need 007.
   - The work **agrees**
6. Names controlled by the authority file: 100 'Green, Joseph (Nurse)', not 'Green, Joseph, 1931-'; 111 South Plains Symposium on Agricultural Injury and Illness (14th : 2026 : Lubbock, Tex.); tray 3 added entry Yellow House Health. Clinical Education and Simulation; tray 6 610 Yellow House Memorial Hospital (Lubbock, Tex.) with added entry for its Auxiliary; tray 9 series Caprock clinical pocket guides, no. 7, in 490 1\_ and 830. Trays 3, 5, 8, 11 and 12 are entered under title.
   - The work **differs, and the work is right**: Only tray 11 differs. RDA lets an interviewer be creator, and the case says "Interviews by George Rice"; alternative offered.
7. Dates and languages: tray 6 has a supplied date [1974] from the preface (October 1974), with the inscription in 590 and Tyrone Baker's gift in 541; tray 8 is 2025-2026; tray 4 is coded spa in 008 with 041 for Spanish and English translated from Spanish, and a 246 for the parallel title; tray 11 was recorded April-September 2009 (518) and published 2026.
   - The work **agrees**
8. Label order ignoring prefix: WA 400; WB 105 v.1, v.2; WC 555; WE 870; WG 140 (2); WG 205 (2); WK 850 (3); WS 113; WT 155; WX 28; WX 167; WY 160.5.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
