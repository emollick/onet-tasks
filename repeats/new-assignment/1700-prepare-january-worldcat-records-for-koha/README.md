# Prepare January WorldCat records for Koha load

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 1700 of [Library Technicians](../../../jobs/25-education/25-4031.00-library-technicians/README.md)

> **O\*NET task:** Retrieve information from central databases for storage in a library's computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/25-education/25-4031.00-library-technicians/1700-everyday-build-the-catalog-load-file-for-shipment-014/README.md).

| What was asked | Choose, clean up and itemize downloaded WorldCat catalog records for 36 newly received titles, producing a library-system load file and a list of titles needing original cataloging. |
|:---|:---|
| Employer (invented) | Whetstone College of Nursing & Health Sciences (college library), Columbus, OH |
| To hand over | MARC load file (.mrc) and Excel needs-cataloging list |
| Time a person needs from scratch | **7.5 hours** (three estimates: 6.5, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Knight <fknight@whetstonecollege.edu>  
> **To:** Isabella Butler <ibutler@whetstonecollege.edu>  
> **Cc:** Jin Bradley; Layla Hall  
> **Date:** Monday, January 12, 2026, 8:52 AM  
> **Subject:** January books: records for Wednesday's Koha load
>
> Good morning Isabella,
>
> Hope you stayed warm! The January shipments are all sitting on the cart by my door (two boxes from Harrow & Lyle plus a couple of gifts) and I'd love to get them into Koha this week. Classes start the 20th and Jose has already asked me twice about his med-surg reserves.
>
> I did the WorldCat searching on Friday, by ISBN and then by title where that came up thin, and saved everything that came back into one file. So there's more in there than we need: e-books, old editions, the usual. Could you pick the right record for each title, clean them up, put our items on, and get the load file ready for Jin? He's running it Wednesday the 14th first thing, so end of day tomorrow would be perfect.
>
> Two things back, please:
>
> - the load file (.mrc) for Jin
> - the needs-cataloging list (.xlsx) for Layla, for anything we can't load
>
> What you've got:
>
> - my Connexion save file, .mrc, and the same records as .mrk because I like being able to read them
> - Samir's receiving list. He had every piece in his hands when he typed it, so you can trust it for paging, size, barcodes and where things are going
> - TS-04, our copy cataloging procedure. You know most of it, but the 952 subfields are in there and I can never remember them either
>
> 36 titles, 48 barcodes, if you want something to count against.
>
> Oh, and no need to do spine labels, Layla will run those out of Koha after the load. Thank you thank you!
>
> Frances
>
> Frances Knight  
> Head of Technical Services, Whetstone College Library  
> Whetstone College of Nursing & Health Sciences, Columbus, Ohio

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TS-04\_copy\_cataloging\_and\_load.docx](inputs/TS-04_copy_cataloging_and_load.docx) · Word document, 39 KB
- [connexion\_save\_2026-01-09.mrc](inputs/connexion_save_2026-01-09.mrc) · MRC file, 82 KB
- [connexion\_save\_2026-01-09.mrk](inputs/connexion_save_2026-01-09.mrk) · MRK file, 73 KB
- [receiving\_list\_2026-01.xlsx](inputs/receiving_list_2026-01.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_2026-01-14.mrc](output/load_2026-01-14.mrc) · MRC file, 43 KB
- [needs\_cataloging\_2026-01-14.xlsx](output/needs_cataloging_2026-01-14.xlsx) · Excel workbook, 7 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Good morning Frances,
>
> The load file for Jin and the needs-cataloging list for Layla are ready. Together they account for all 36 titles and 48 barcodes.
>
> | | Titles | Barcodes |
> |---|---|---|
> | Load file | 30 | 41 |
> | Needs-cataloging list | 6 | 7 |
>
> Jin should see 30 records and 41 items when he stages the file. I checked every record against Samir's list, and confirmed the file reads back cleanly, but I have not test-loaded it in Koha.
>
> **Reserves**
> - Jose's med-surg book is in the load, all three copies (two Main, one Grove City).
> - **Dosage calculations** (Rourke, 9th ed.) is the one Reserve title that can't load. It's for Prof. Pruitt's NURS 2300, one copy at each branch. The only record was a level M vendor stub, so it's at the top of Layla's list. Prof. Pruitt may want a heads-up, with classes starting the 20th.
>
> **The other five on Layla's list**
> - **Nursing informatics** (Raghavan): only the e-book record came back. It points to a print record, OCLC 1480873749, that wasn't in your file. If you can pull that one today and it checks out, it might still make Wednesday's load.
> - **Operating room nursing** (Duquette): the record matches our copy, but it has no NLM number and its LC number is in class R. It only needs a number from Layla.
> - **Evidence-based practice** (Tolliver): we have the 5th edition, and only 4th edition records came back.
> - **Infusion therapy** (Keller): the only record is cataloged in German.
> - **Caps and lamps** (Tilden, alumni gift): nothing was found, and there is no ISBN.
>
> **Changes and choices to know about**
> - **Nursing leadership** (Boateng): the CIP record said 2025, but Samir's note says © 2026. I changed the year to 2026 in the 264, 008 and 050, and the call number is WY 105 B63 2026.
> - I finished three other CIP records from Samir's list: Pediatric nursing care, Wound/ostomy, and Laboratory and diagnostic tests.
> - **Critical care** is one record with two items, ending in v.1 and v.2.
>
> Files are in output/:
> - load_2026-01-14.mrc
> - needs_cataloging_2026-01-14.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 48 barcodes are accounted for: 41 in the load file, 7 on the follow-up list. The right records were chosen, and prices, locations and call numbers match the receiving list and the library's procedure.
- **Nothing** (counts). All 36 titles and 48 barcodes are accounted for: 30 clean records carrying 41 items, and six titles listed for Layla with correct reasons. Record choices, call numbers, prices and locations match the receiving list and procedure.
- **Nothing**. All 36 titles and 48 barcodes are accounted for. The right records were chosen and cleaned by the library's rules, prices, locations and call numbers match, and the six titles held back have clear, correct reasons.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The load file has the right record, call number and item details for all 30 loadable titles and 41 barcodes. The needs-cataloging list correctly explains the other six, with Reserve first. Checked against the receiving list and procedure, nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | Every one of the 30 loaded records is the right one, with correct cleanup, call numbers, prices and barcodes for all 41 items. | Every one of the 30 loaded titles uses the right record, with correct cleanup, call numbers and item details for all 41 barcodes. | Every record choice, cleanup edit, call number and item field matches the procedure and receiving list, so the file can load as it stands. |
| What holds it back | No short note gives Jin the record and item counts or tells Frances which records were corrected. | It gives no short summary of title and item counts for Frances or Jin to check the load against. | No short cover note gives Jin or Frances the record and item counts or says which titles were held back. |
| Why this grade | I checked every record and item against the receiving list and the library's procedure and found no errors. The six unusable titles are correctly held back with clear reasons. Most technicians would slip somewhere in work this detailed. | I checked all 48 barcodes against the receiving list and procedure and found no errors. The six unusable titles are correctly held back with clear reasons. Most technicians would slip somewhere in work this detailed. | All 36 titles and 48 barcodes are accounted for. I checked the 30 loaded records field by field and found no errors. The held-back list gives clear reasons and useful leads. Most technicians would slip somewhere in this much detail. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed load\_2026-01-14.mrc at byte level: 30 valid MARC 21 records, UTF-8, leader and directory intact, 41 items. With 6 titles / 7 barcodes on the list this makes 36 titles / 48 barcodes, none missing or doubled.
- Compared all 58 WorldCat candidates with the receiving list and the TS-04 order of preference: all 30 chosen records are the right ones. No e-books, old editions, UK edition, non-English cataloging or level 3/M records were loaded.
- Compared each loaded record field by field with the save file: only the changes TS-04 calls for were made. 001/003/035 are untouched; 029, 072, 263, 856, 938 and 994 are gone; FAST, BISAC and RVM headings are gone; LCSH, MeSH and lcgft are kept.
- 020 fields: every e-book ISBN is in \$z, and print ISBN-13s and ISBN-10s stay in \$a.
- Four CIP records (lines 13-14, 15, 28, 34): 300 and 008 illustration code match the receiving list, and the encoding level is still 8. The Boateng year is corrected to 2026 in 264, 008 Date 1, 050 and the call number.
- Worked out every Cutter again from the TS-04 table, including title main entries and initial vowels: all call numbers are correct. The LC ones (QA, HD, PE) are used as they stand, and the set has v.1 and v.2.
- Checked all 41 952 fields by script against the receiving list (branch, shelf, date, source, net and list price, copy, barcode, item type, \$7 for Ref, subfield order): no differences.
- 942 scheme and item type: correct on all 30 records, including KIT for the flash cards and DVD for the video.
- 590 and the missing \$g on the gift book (line 47): correct.
- Needs-cataloging list: all 6 titles belong there. Barcodes, ISBNs, OCLC numbers, editions, reasons and the 776 \$w print-record lead match the files, the Reserve title is first, and the page image is readable.

Inspector 2:

- Record choice: picked a record for all 36 titles under TS-04 section 1 and compared. All 30 loaded OCLC numbers match, with no e-book, old edition, UK edition, non-English or level 3/M record among them.
- Counts: 30 records with 41 items in the load file, plus 6 titles with 7 barcodes on the list, gives 36 titles and 48 barcodes. None are missing or duplicated.
- 952 fields: checked every subfield and its order by script against the receiving list (branch, shelf, date, source, net and list price, barcode, copy, item type, \$7 for Ref, no \$g on the gift). No differences.
- Call numbers: worked out every Cutter from the TS-04 table and checked that NLM accession numbers were skipped. Ready-made 060s, LC numbers for non-R titles, 2026 for Boateng and v.1/v.2 on the set are all correct.
- Clean-up: compared each record field by field with the save file. 029, 072, 263, 856, 938, 994 and unwanted 6XX are gone, e-book ISBNs are in \$z, LCSH, MeSH and lcgft are kept, and nothing else changed.
- CIP records (Halloran, Boateng, Baptiste, Fenwick): 300 and 008 illustration codes match the receiving list, encoding level is still 8, and the Boateng year is corrected in 264, 008, 050 and the call number.
- 942 and 590: one 942 per record with the right scheme and type (KIT for the flash cards, DVD for the disc). The gift note is on the Albright record only.
- File structure: record lengths, directories, terminators, UTF-8 and the Unicode flag are valid in all 30 records, accented names are intact, and file names follow TS-04.
- Needs-cataloging list: all six titles belong there, the Reserve title is first, all required columns are present, and the details, OCLC numbers and reasons match the source files. The page image is readable with nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Counts: 36 titles / 48 barcodes split into 30 titles with 41 items (952 fields) in load\_2026-01-14.mrc and 6 titles with 7 barcodes on needs\_cataloging\_2026-01-14.xlsx. The save file holds 58 candidate records.
   - The work **agrees**
2. Record and call number per loaded title (receiving list line: 001, 952 \$o; line 31/32 adds v.1 and v.2): line 1/2/3: on1485873616, WY 150 D74 2025; line 4: on1501672318, QZ 140 H37 2025; line 5/6: on1520587792, QV 4 D45 2025; line 7: on1508443881, WY 157.3 O84 2025; line 8/9/10: on1514882945, WY 18.2 C37 2025; line 13/14: on1492245183, WY 159 H35 2025; line 15: on1516679693, WY 105 B63 2026; line 16: on1498037111, WF 145 J36 2025; line 18/19: on1474947265, WY 160 V37 2025; line 20: on1480318310, QA276.12 .M67 2025; line 21/22: on1465559906, W 15 S67 2025; line 23/24: on1465936133, QV 39 B43 2025; line 25/26: on1504807218, WG 140 L56 2025; line 27: on1422547777, WY 100.4 H43 2024; line 28: on1534759331, WY 161 B37 2025; line 29: on1443780019, WY 85 M37 2024; line 30: on1499890151, WY 107 Y36 2025; line 31/32: on1510882656, WY 154 C66 2025; line 33: on1536819980, WY 152 W56 2025; line 34: on1534662054, QY 4 F46 2025; line 35: on1470658172, W 83.1 I23 2025; line 36: on1526451022, WY 20.5 G87 2025; line 37: on1434342137, WY 18 T74 2024; line 38: on1509063710, WY 108 N86 2025; line 39: on1436052811, WD 220 P48 2024; line 41: on1538663003, HD57.7 .E45 2025; line 42: on1463957494, WB 400 F47 2025; line 43: on1525424936, WY 152.3 P35 2025; line 45: on1402279726, QS 17 K69 2024; line 47: on1427754376, PE1408 .A43 2024. Follows from matching ISBN/edition/publisher/paging/format, then PCC, then full member, then CIP.
   - The work **agrees**
3. Needs-cataloging list: Dosage calculations (lines 11-12, Reserve, so listed first; only on1522081894, ELvl M, no subjects); Nursing informatics and the connected patient (line 17; only e-book on1532138949); Evidence-based practice for nurses 5th ed. (line 40; only 4th ed. print on1260948741 and 4th ed. e-book on1307465655); Infusion therapy for nurses (line 44; only German-language cataloging on1488569011); Operating room nursing (line 46; on1470562057 fits but has no 060 and an R-class 050, RD32.3); Caps and lamps (line 48, gift; nothing in the save file).
   - The work **agrees**
4. Four CIP records (ELvl 8) are the best available and need the 300 completed, 008 illustrations set to a, 263 deleted: Pediatric nursing care (xxvi, 986 pages, color illustrations, 28 cm), Nursing leadership and management (xxiv, 556 pages, illustrations, 26 cm), Wound, ostomy, and continence care (xiv, 472 pages, color illustrations, 23 cm), Laboratory and diagnostic tests (xxxii, 1408 pages, illustrations, 24 cm).
   - The work **agrees**
5. Nursing leadership and management: the CIP says 2025, the book 2026, so 264 \$c, 008 Date 1 and 050 \$b become 2026 and the call number is WY 105 B63 2026. The 250 is unchanged.
   - The work **agrees**
6. Clean-up: no 029, 072, 263, 856, 938 or 994 remains; 6XX only second indicator 0 or 2, plus 655 \_7 \$2 lcgft on two records (NCLEX-RN review, Atlas of human anatomy). Nine loaded records have an e-book ISBN moved from 020 \$a to \$z. One 590, 'Gift of Edward Edwards.', on The college writer's sourcebook.
   - The work **agrees**
7. Item totals: MAIN 31, GRVC 10; STACKS 27, RESV 8, REF 3, MEDIA 3; item types BK 27, RSV 8, REF 3, KIT 2, DVD 1; \$7 1 on the three Ref items only; \$e HLM 40, GIFT 1 (no \$g on the gift). Sum of \$v is 3657.35 and of \$g 3110.89.
   - The work **agrees**
8. 942: 27 records nlm and 3 lcc (Elementary statistics without fear, When teams go quiet, The college writer's sourcebook); \$c BK 28, DVD 1, KIT 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
