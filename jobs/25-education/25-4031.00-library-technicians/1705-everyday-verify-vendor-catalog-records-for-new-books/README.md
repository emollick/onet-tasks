# Verify vendor catalog records for new books

[All jobs](../../../README.md) › [Education](../../README.md) › [Library Technicians](../README.md) › everyday assignment for O\*NET task 1705

> **O\*NET task:** Verify bibliographical data for materials, including author, title, publisher, publication date, and edition.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 24 vendor catalog records against scanned title pages, correct author, title, edition, publisher and date errors, and log every result for the society's library. |
|:---|:---|
| Employer (invented) | Klingle Valley Horticultural Society, Washington, DC |
| To hand over | Corrected MARC record file (.mrk) and completed verification log (Excel) |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Pruitt <dpruitt@klinglevalleyhort.org>  
> **To:** Kavita Olson <kolson@klinglevalleyhort.org>  
> **Cc:** Edward Gibson; Sandra Hunt  
> **Date:** Tuesday, January 13, 2026, 8:52 AM  
> **Subject:** Batch 2026-01A: verification of vendor records
>
> Dear Ms. Olson,
>
> The first Bexley shipment of the year has been received, 24 titles in all. Please verify the vendor's bibliographic records for this batch against the books and correct them where they differ, following TS-07.
>
> As the books are already with the bindery clerk for jacketing, Ms. Hunt has scanned the title page and verso of each one. Please work from the scans. The binding we received for each title is shown on her receiving list, together with the edition that was ordered.
>
> I would be grateful for two files by the end of the day on Thursday, January 15:
>
> 1. The corrected records as a MarcEdit file (.mrk), ready to load. Mr. Gibson will load them on Friday morning and complete the cataloging from there.
> 2. The completed verification log (.xlsx) on form TS-07L. Ms. Hunt will use it to take up any referred titles with Bexley, and I will review it before the load.
>
> The following are attached:
>
> - KVHS_2026-01A_brief.mrk, the vendor's records
> - KVHS_2026-01A_title_page_scans.pdf, one sheet per title, in receiving list order
> - Receiving_list_2026-01A.xlsx
> - Name_authority_extract_2026-01A.txt, run from our catalog yesterday
> - TS-07_Verifying_vendor_records.docx, the current procedure
> - TS-07L_Verification_log_form.xlsx, the blank form
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Denise Pruitt  
> Head Librarian  
> Klingle Valley Horticultural Society  
> Washington, DC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KVHS\_2026-01A\_brief.mrk](inputs/KVHS_2026-01A_brief.mrk) · MRK file, 10 KB
- [KVHS\_2026-01A\_title\_page\_scans.pdf](inputs/KVHS_2026-01A_title_page_scans.pdf) · PDF, 2.2 MB
- [Name\_authority\_extract\_2026-01A.txt](inputs/Name_authority_extract_2026-01A.txt) · text, 2 KB
- [Receiving\_list\_2026-01A.xlsx](inputs/Receiving_list_2026-01A.xlsx) · Excel workbook, 7 KB
- [TS-07L\_Verification\_log\_form.xlsx](inputs/TS-07L_Verification_log_form.xlsx) · Excel workbook, 7 KB
- [TS-07\_Verifying\_vendor\_records.docx](inputs/TS-07_Verifying_vendor_records.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KVHS\_2026-01A\_log.xlsx](output/KVHS_2026-01A_log.xlsx) · Excel workbook, 10 KB
- [KVHS\_2026-01A\_verified.mrk](output/KVHS_2026-01A_verified.mrk) · MRK file, 9 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Pruitt,
>
> Batch 2026-01A is verified, and the load file and log are ready for your review. Of the 24 titles, 6 agreed with the book, 16 were corrected, and 2 are referred. The load file therefore holds 22 records, in the vendor's order.
>
> **Please have the two referred books pulled from jacketing now,** in case they are to go back to Bexley (invoice 77-41093):
>
> | Seq | Title | Barcode | Ordered | Received |
> |---|---|---|---|---|
> | 5 | Vollmer, *Diseases of woody ornamentals* | 31842000077188 | 5th ed., 2025, to replace our 4th | 4th ed., 2018, the edition we already have |
> | 20 | Kessler, *Integrated pest management for public gardens* | 31842000077337 | 2nd ed., 2019, specified by Education for the certificate course | 3rd ed., 2025 |
>
> For Ms. Hunt, the ISBNs and PO lines for both are in the log remarks. Education may want a say on whether the newer Kessler edition would serve.
>
> **Points to check in your review**
> - **Averill, *Old roses* (seq 13):** The book is a 2023 Cobblestone Editions reprint, but the vendor described the 1934 London original. I corrected the record and did not refer it, because the order note says the original is already in Special Collections.
> - **Names matched to our authority file:** Three headings turned on identifying the right person.
>   - Seq 1: the photographer Daniel Reyes, not Daniel R. Reyes (1933-2010).
>   - Seq 15: Elizabeth Ostrander is now entered under Keane.
>   - Seq 19: Mai-Linh Nguyen, not Mai Nguyen.
>
> **For Mr. Gibson**
> - **Lachance (seq 21):** The text is in French and English, but the 008 language code still reads "eng". TS-07 does not allow me to change that position, so I have left it for him.
> - **Names with no heading on file:** Those I added or corrected are Thomas Oakes, Claire Denholm and Inés Córdova. They are entered as on the title page.
>
> On the form, I entered K. Olson under "Verified by", since the request was addressed to her. "Date completed" is blank and needs to be filled in. I checked the file's structure, but it has not been opened in MarcEdit itself.
>
> Files are in output/:
> - KVHS_2026-01A_verified.mrk
> - KVHS_2026-01A_log.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 22 records to be loaded match the scanned books and house rules. The two wrong editions are held back and clearly explained. The blank completion date changes nothing anyone does with the files.
- **Nothing** (counts). I compared every record with its book scan and the library's rules, and all are right. The two wrong editions are held back and clearly explained. The blank completion date on the log changes nothing anyone will do.
- **Nothing**. Every record matches the scanned book pages and house rules, and the two wrong editions are held back and clearly explained. The blank completion date on the log changes nothing anyone does with it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Date completed" box at the top of the verification log is blank, though the completed form was requested. It should show the date the checking was finished. *(missing)*

The verdict: All 22 corrected or confirmed records match the scanned books and the library's rules, and the two wrong editions are properly held back and explained. The log matches the load file; its only flaw is an unfilled completion date.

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
| What it does best | Every vendor error across 24 titles was caught and corrected to the house procedure, including easily missed dates, name headings and two wrong editions. | Every vendor error across 24 titles was caught and corrected to the library's own rules, with both wrong-edition books held out of the load file. | Every planted or real vendor error across 24 titles is caught and corrected to the library's own procedure, with the two wrong editions properly held back. |
| What holds it back | The "Date completed" box on the verification log was left blank. | The "Date completed" box on the verification log was left blank, so the form is not quite finished. | The "Date completed" box on the log form was left blank. |
| Why this grade | Checked against the scans, all 22 loaded records match the books and the two wrong editions are held back with clear ordered-versus-received notes. Most technicians would miss something in this batch; here only a date box is empty. | Checked against the book scans, the records are right, including traps such as similar author names, reprint dates and distributors. The file can be loaded as is. Most technicians would miss one or two; only a date box is blank. | I checked the records against the scanned pages and found no errors. The file can be loaded as it stands, and the log explains each change clearly. Most technicians would miss one or two of these traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every record matches the scanned book and the library's rules. The two wrong editions were caught and held back, and the log explains each change. Only the completion date is blank, filled in at sign-off.
- **Nothing** (counts). I compared every record with the scanned pages, name file and procedure, and all agree. The two wrong editions are held out and clearly explained. Only the form's completion date is blank, and the message says so.
- **Nothing**. All 22 loaded records match the scanned books and the library's own rules. The two wrong editions were caught and held out, with details to take up with the vendor. Only the completion date is blank, filled in at sign-off.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 22 records in the load file match the scanned title pages and follow the library's procedure. The two wrong editions are held back and clearly explained, and the log matches the records line by line. Nothing was found wrong.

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
| What it does best | Every vendor error I could find against the scans was caught and corrected, and the two wrong editions were properly held back. | Every record matches the scanned book and house procedure, including the easily missed name, date, imprint and reprint traps. | Every record I checked against the scans matches the book and the house rules, including the tricky names, dates, reprint and indicators. |
| What holds it back | The completion date is left blank and the load file was never opened in MarcEdit, though the message says so. | The completion date is left blank and the load file was not opened in MarcEdit, so small checks remain. | The completion date on the log is left blank and the load file was not opened in MarcEdit, so small checks remain. |
| Why this grade | All 24 titles check out against the scans, including traps over dates, names, imprints and a reprint. Most experienced technicians would miss one or two. The files are ready to load, and the message flags what needs action. | I checked all 24 titles against the scans and found no errors. Both wrong editions were caught and held back, the log is complete, and the message tells each colleague what to do. Most technicians would miss something. | All 24 books were handled correctly: the two wrong editions were held back, and the other records were passed or fixed by the rules. Most experienced technicians would miss at least one of the many small traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 24 title page/verso scans and worked out the expected fields under TS-07, then compared them with the load file: all 22 records match (names, titles, editions, imprints, dates, series, ISBNs).
- Result codes: 6 V, 16 C and 2 R (seq 5 and 20) agree with the scans, the receiving list and the message.
- Load file structure by script: 22 records in vendor order, UTF-8 with CRLF line ends, every 008 is 40 characters, every record has \$dDKVH, LDR/001/003/949 unchanged, no prohibited fields added.
- 008 date type, dates and place code checked against 264 for every record, including the reprint (r20231934 meu), copyright-only (t20252025) and split-date (t20252024) cases: all correct.
- ISBN check digits and bindings checked against the versos and the receiving list: all correct, including the hardcover ISBN replacing the ebook ISBN at seq 24.
- Headings checked against the authority extract (Reyes, Hartwell, Keane, Shimizu, Nguyen, Lachance, Raman and others): all correct.
- Log compared with the actual vendor-to-verified differences by script: every changed field is logged with exact before and after text; seq, barcode and bib numbers match the receiving list.
- Referral lines: editions, dates, ISBNs, PO lines and barcodes in the log and message match the scans and the receiving list.
- Page images of the log: text is readable and the form layout is kept. 'Date completed' is blank, and the message says so.

Inspector 2:

- Read all 24 title page and verso scans and worked out each record under TS-07 before comparing: all 22 loaded records match in 020, 100/700/710, 245, 250, 264 and 490.
- Edition check against the receiving list: only seq 5 (4th received, 5th ordered) and seq 20 (3rd received, 2nd ordered) need referral. Both are left out of the load file and logged correctly.
- Name headings against the authority extract: Reyes (Photographer), Hartwell J. R., Keane, Shimizu, Nguyen Mai-Linh, Lachance, Raman and the others are all correct. Names not on file are entered as on the title page.
- Dates and 008/06-17: printing date (seq 3), copyright date only (11, 23), differing dates (22), reprint (13), distributor (9), imprint (18) and later editions (14, 16) all follow section 3 and agree with 264.
- File structure by script: 22 records in vendor order, UTF-8, CRLF line endings as in the vendor file, every 008 is 40 characters, every ISBN check digit is valid, \$dDKVH is in every 040, and no prohibited fields were added.
- Log against the two .mrk files by script: every changed field (other than 008 and 040) is logged, and the vendor and corrected readings match the files exactly.
- Log barcodes, bib numbers and sequence match the receiving list. ISBNs and PO lines in the referral remarks match the scans, vendor records and receiving list.
- Message claims: the counts of 6 V, 16 C and 2 R, the referral table, the Lachance language code note, the list of names not on file and the blank completion date are all true.
- Log page images: text is readable, nothing is cut off, and the form layout is kept.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Results by receiving-list number: 6 Verified (2, 7, 12, 14, 22, 23); 16 Corrected (1, 3, 4, 6, 8, 9, 10, 11, 13, 15, 16, 17, 18, 19, 21, 24); 2 Referred (5, 20). The load file holds 22 records in vendor-file order, each with \$dDKVH added to 040.
   - The work **agrees**
2. Referred and left out of the load file: seq 5, Diseases of Woody Ornamentals (kvh00048243), 5th ed. 2025 ordered but 4th ed. 2018 received; seq 20, Integrated Pest Management for Public Gardens (kvh00048242), 2nd ed. 2019 ordered but 3rd ed. 2025 received.
   - The work **agrees**
3. Dates: seq 3 is 2021, not 2024 (2024 is a second printing), 008 s2021; seq 16 gains 250 'Second edition.' and 2024 instead of 2013, 008 s2024; seq 11 has a copyright date only, so 264 \_1 \$c[2025], 264 \_4 \$c©2025, 008 t20252025, and 245 second indicator 2.
   - The work **agrees**
4. Publisher: seq 9 is Norwich : Fenland Botanic Press, 2024 (008 s2024, enk), not the distributor Prairie State 2025, and the title is spelled 'naturalising'; seq 18 is Berkeley : Larkspur Books (cau), not its parent Halden & Moore; seq 13 is the reprint, Portland, Maine : Cobblestone Editions, 2023, 008 r20231934 meu, with 'with a new introduction by Judith Falk' in 245 \$c and no 700.
   - The work **agrees**
5. Authors, from title page and authority file: seq 4 Hartwell, J. R. (James Robert), 1951- (title corrected to 'Hellebores'); seq 8 Shimizu, Haruo, 1948-; seq 15 Keane, Elizabeth Ostrander; seq 19 Nguyen, Mai-Linh, 1979-; seq 21 Lachance, Geneviève, 1968-. 245 \$c is changed to match the title page in each.
   - The work **agrees**
6. Other contributors: seq 6 is an edited collection, so 100 is removed, 245 is 00 with 'edited by Priya Raman and Thomas Oakes', and both are in 700 as editor; seq 8 gains translator Claire Denholm in \$c and 700; seq 1 gains photographer Daniel Reyes in \$c and 700 as 'Reyes, Daniel\$c(Photographer)'.
   - The work **agrees**
7. Titles: seq 1 subtitle is 'bark, berry, and structure for the cold months'; seq 17 is 'The trees of Washington.\$nVolume 2,\$pStreet and park plantings' with Inés Córdova accented in \$c and 700; seq 21 is 'Vivaces indigènes du Nord-Est =\$bNative perennials of the Northeast', Montréal : Éditions du Mont-Vert.
   - The work **agrees**
8. Numbers: seq 24 ISBN is 9781955140201 (hardcover), replacing the ebook ISBN 9781955140225; seq 10 series number is 14, not 12.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
