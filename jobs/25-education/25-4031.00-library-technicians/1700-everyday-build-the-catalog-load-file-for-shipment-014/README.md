# Build the catalog load file for shipment 014

[All jobs](../../../README.md) › [Education](../../README.md) › [Library Technicians](../README.md) › everyday assignment for O\*NET task 1700

> **O\*NET task:** Retrieve information from central databases for storage in a library's computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the right union catalog record for each title in a school district book shipment, edit the records to local rules, and produce the load file and log. |
|:---|:---|
| Employer (invented) | Catawba Foothills Schools, Media Services, Hickory, NC |
| To hand over | MARC load file (.mrc) and Excel load log |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Fisher <mfisher@catawbafoothillsschools.org>  
> **To:** Bonnie Oliver <boliver@catawbafoothillsschools.org>  
> **Date:** Tuesday, August 11, 2026, 8:06 AM  
> **Subject:** MS-2026-014: records for the load
>
> Bonnie,
>
> Shipment 014 is unpacked and barcoded, 52 lines, 228 copies. I need the CUC records for it ready to go into the district catalog.
>
> Linh ran the batch search against CUC last night, so the pull is done. It has everything the search hit, so most titles have two or three records. Pick the right one for each title, clean it up, put our copies on it, and give me one load file for the whole shipment. Follow Rosemary's import profile, rev. 7.
>
> Attached:
>
> - Receiving list, with a Copies tab (barcode and school for each copy)
> - The CUC pull, as .mrc and as .mrk (same records in both)
> - CUC search report, which shows what each line hit
> - Catalog check, with what we may already own
> - Import profile
>
> Send me two files:
>
> 1. MS-2026-014_load.mrc
> 2. MS-2026-014_log.xlsx, the load log, with every receiving line on it
>
> Gabriel runs the loader Thursday night, so I want both by noon Thursday. Teachers are back the week after and the books need to be on the shelf and findable before students come on the 24th.
>
> Anything with no usable record goes on the log as a HOLD. Rosemary will work from that list to catalog those herself, so don't build records for them.
>
> Martha
>
> Martha Fisher  
> Supervisor, Media Services  
> Catawba Foothills Schools, Hickory, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CUC\_pull\_2026-08-10.mrc](inputs/CUC_pull_2026-08-10.mrc) · MRC file, 157 KB
- [CUC\_pull\_2026-08-10.mrk](inputs/CUC_pull_2026-08-10.mrk) · MRK file, 141 KB
- [CUC\_search\_report\_2026-08-10.txt](inputs/CUC_search_report_2026-08-10.txt) · text, 9 KB
- [Catalog\_Import\_Profile\_rev7.docx](inputs/Catalog_Import_Profile_rev7.docx) · Word document, 39 KB
- [MS-2026-014\_receiving.xlsx](inputs/MS-2026-014_receiving.xlsx) · Excel workbook, 15 KB
- [catalog\_check\_MS-2026-014.csv](inputs/catalog_check_MS-2026-014.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MS-2026-014\_load.mrc](output/MS-2026-014_load.mrc) · MRC file, 68 KB
- [MS-2026-014\_log.xlsx](output/MS-2026-014_log.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Martha,
>
> The load file and log for shipment 014 are ready for Gabriel. The file has 45 records carrying 217 copies. Another 11 copies are on hold, which accounts for all 228 received. I checked every barcode, school and price in the file against the receiving list, but I haven't run it through the district loader.
>
> **On HOLD for Rosemary (3 titles, 11 copies)**
> - **Line 17, *Code Your Own Cardboard Robot*, 3 copies:** the only print record is encoding level 3, which the profile says never to load.
> - **Line 35, *Math Talks Every Day*, 2nd ed., 1 copy:** CUC has only the e-book of this edition and the 2019 first edition in print.
> - **Line 48, *Trolleys, Mills and Main Street*, 7 copies:** CUC has nothing by ISBN or title.
>
> These won't be findable by the 24th unless Rosemary gets to them first. The log lists which schools are waiting on each one.
>
> **Loading, but Rosemary should look at them**
> - **Lines 20, 24 and 25** (*A Pocketful of Pine Cones*, *Chasing the Shadow*, *Thirteen Minutes to Midway*) have only prepublication records with no paging. They are marked RECHECK.
> - **Line 14, *Moth Girl*,** has a very thin record, but it was the only usable one.
> - **Line 40, *Ember Falling*,** is a prebind going onto a bib we already have. The loader doesn't change that bib, so a search on the prebound ISBN won't find it unless Rosemary adds it to bib 1036588. Title and barcode searches will still work.
>
> **What Gabriel should see**
> - Of the 45 records, 36 make new bibs, 6 add copies to bibs we have, and 3 replace brief bibs.
> - Lines 21 and 27 (*Under the Loom*) share one record, and so do lines 34 and 49 (*Biscuit Weather*). Each record is in the file once, with both lines' copies on it.
> - Lines 8 and 32 were not received, so they are on the log but not in the file.
>
> Several catalog check rows turned out to be a different edition, format or book, so those titles load as new. The log note says why for each.
>
> Files are in output/:
> - MS-2026-014_load.mrc
> - MS-2026-014_log.xlsx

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

- **Nothing**. Every title has the right catalog record, cleaned up as the district's rules ask. All 228 copies are accounted for with correct barcodes, schools and prices, and the three held titles are clearly explained. It can be loaded Thursday.
- **Nothing** (counts). Each title has the right catalog record, edited to the district's rules. All 228 copies are accounted for, 217 in the load file and 11 on hold with clear reasons. Gabriel can load it and Rosemary can work from the log.
- **Nothing**. I rebuilt every record from the source files under the library's rules, and all 45 records and 217 copies match. The log covers all 52 lines, explains the holds, and its totals agree with the 228 books received.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The load file and log are ready to use: the right record was chosen for every title, all 228 copies are accounted for with correct schools, prices and shelf labels, and the titles on hold are clearly explained. No mistakes were found.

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
| What it does best | Every title has the right catalog record, cleaned to the district's rules, with all 217 copies correctly barcoded, priced and labelled. | All 45 records are the right pick, cleaned to the profile, with all 217 copies carrying correct barcodes, schools, prices and call numbers. | All 45 records picked, all 217 copies, and the field edits follow the import profile, including the tricky prebinds, Spanish titles and shared records. |
| What holds it back | A few log notes are terse or coded, so a reader must know the import profile to follow them. | The notes are terse and leave some choices between competing records unexplained, though this costs the reader little. | Some ordinary choices between competing records carry no note, so a checker would have to reopen the source file to see why. |
| Why this grade | I checked every record and copy against the rules and found no errors, including the tricky prebound, Spanish and already-owned titles. Most experienced staff would slip somewhere across 52 lines. The file can be loaded as it stands. | I checked every record and copy against the rules and found no errors. The log explains holds, rechecks and near-matches clearly. Most people doing this by hand would slip somewhere; this can be loaded Thursday as is. | I checked the load file against the source records and receiving list and found no errors. Totals balance at 228 copies, holds are explained, and it can go to the loader as is. Most people would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every title uses the record the district's rules call for. All 217 loaded copies have the right barcode, school, price and call number. The log covers all 52 lines, and the three holds are justified and clearly explained.
- **Nothing** (counts). I checked every record choice, edit, barcode, school, price and call number against the source files and district rules. All agree, the copies add up to 228, and held titles are clearly explained.
- **Nothing**. I rechecked all 45 records against the source files. The right record was chosen for each title, and barcodes, schools, prices, call numbers and catalog matches all agree. The log accounts for all 228 copies and explains each hold.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The load file and log are ready to use: every title has the right catalog record, and all 228 copies are accounted for with correct barcodes, schools, prices and call numbers. The three unusable titles are held and explained. Nothing wrong was found.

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
| What it does best | Every title has the right catalog record, cleaned to the district's rules, with all 217 loaded copies matched to the correct school, barcode and price. | Every title has the right catalog record, cleaned to the district's rules, with all 217 copies carrying correct barcodes, schools, prices and call numbers. | Every record choice, field edit, barcode, price and call number follows the import profile, including the awkward prebinds, shared records and near-miss catalog matches. |
| What holds it back | The file was not run through the district loader, and some log notes are terse or explain routine choices. | The load file was not tested in the district loader, which the message openly says. | The file was not test-loaded, and the log's small, dense notes take some effort to read. |
| Why this grade | I checked the record choices, edits, call numbers and copies against the rules and found no errors. Most professionals would slip somewhere across 52 fiddly lines. The holds and follow-ups are also clearly explained. | I checked the file against the pull, receiving list and rules and found no errors, even on the tricky titles. Most professionals would slip somewhere across 52 lines. The holds and follow-ups are clearly explained. | I checked all 45 records and 228 copies against the rules and found no errors. Most experienced staff would slip somewhere in so many fiddly choices. The message also clearly flags holds and follow-ups. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Record choice: applied the rev. 7 rules (format, 020 \$a, 040 \$b, encoding level, DLC/pcc/005) by code to every line. All picks match, including the two-way ties on lines 44 and 45 and the 1st paperback edition on line 46.
- Holds: lines 17, 35 and 48 have no usable record in the pull. Lines 8 and 32 had nothing received. All are handled correctly.
- Record editing: rebuilt all 45 records from the pull under section 2 and compared them field by field with the load file. There were no missing or extra fields.
- Copies: checked all 217 852 fields for barcode, location, prefix, Dewey, letters, price, indicators and barcode order against the receiving list. No differences.
- Call numbers: recalculated every one, including Dewey cut to two places, De la Cruz, O'Dwyer, Ng, Ávila, biography subjects and the title entry. All are right, and titles we already own take the catalog's call number.
- 907 fields: recalculated the matches by ISBN. Six ADD and three OVL, with the right bib numbers. The non-matches are correctly loaded as new.
- Prebinds: lines 4, 37, 40, 43 and 46 each carry the added 020 with \$q (prebound).
- File structure: 45 valid MARC records, Leader/09 is a, UTF-8 reads cleanly, records are in line order, and shared records are sent once with both lines' copies.
- Log: all 52 lines and the required columns are present. Actions, copies, RECHECK flags and notes agree with the inputs. Totals are 45 records, 217 copies in the file, 11 on hold and 228 received.
- Message: its counts (36 new, 6 add, 3 replace), hold reasons and warnings all agree with the files.
- Page images of the log: both pages are readable, with no overlaps or cut-off text.

Inspector 2:

- Listed every CUC candidate for all 52 lines and applied the section 1 rules (format, 020 \$a, language, encoding level, then DLC / pcc / 005): all 47 lines given a CUC number have the correct record, and the HOLDs on 17, 35 and 48 are right.
- Parsed the .mrc at byte level: 45 records, with valid lengths, directories and terminators, UTF-8, Leader/09 a, in receiving line order.
- Rebuilt each edited record from the pull by the section 2 rules and compared field by field: no differences except the five prebound 020s the profile requires (lines 4, 37, 40, 43, 46).
- Checked 035 (NcCUC), removal of 001/003, 040 \$d NcHiCFS as last subfield, 6XX filtering and 9XX/856/029/037/049/590 deletions: all correct.
- Compared all 217 852 fields with the Copies tab and unit prices: barcode, school, price, barcode order, indicators and subfield order all match.
- Reworked the call numbers (Dewey cuts, BIO from 600, no-1XX title letters, two-letter NG, O'Dwyer as ODW, existing 978 PRU on line 47): all correct in both file and log.
- Tested each catalog check row against 020 \$a of the chosen record: 6 ADD and 3 OVL are right, the bib numbers are right, and the rejected rows are rightly rejected.
- Confirmed by check digit that the ISBN-10s on lines 1 and 18 are the same numbers as the ISBN-13s on the books.
- Checked the log: all 52 lines and required columns are present, ISBNs, titles, quantities and encoding levels match the sources, RECHECK is on the three level 8 lines only, and totals are 45 / 217 / 11 / 228.
- Checked the message's counts and statements (36 new, 6 add, 3 replace, shared records, holds, not-received lines) against the files: all true.
- Viewed both log page images: readable, nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The load file holds 45 bibliographic records and 217 copy fields (852). 11 copies are on HOLD, and 217 + 11 = 228 received. 52 lines less 2 not received, 3 on HOLD and 2 lines that share a record with another line = 45.
   - The work **agrees**
2. Lines 17 (only a level 3 vendor record and an e-book; 3 copies), 35 (only the 1st edition and an e-book of the 2nd; 1 copy) and 48 (no hits; 7 copies) are HOLD. Lines 8 and 32 are N/R (backordered). None of these five is in the load file.
   - The work **agrees**
3. CUC record chosen for each line (line->control number), by the profile's order of print format, ISBN in 020 \$a, English cataloging, encoding level, then DLC / pcc / latest 005: 1->28059069; 2->26766821; 3->36857098; 4->31478385; 5->26562811; 6->26181759; 7->38381654; 9->22095191; 10->36482003; 11->36907436; 12->23742675; 13->37241437; 14->38808440; 15->35228278; 16->35763089; 18->24446116; 19->37750856; 20->28988685; 21->23238224; 22->21932106; 23->26039199; 24->36384123; 25->31128195; 26->25334728; 27->23238224; 28->23432927; 29->22391454; 30->24645970; 31->26688730; 33->30815023; 34->33775472; 36->35820060; 37->26622240; 38->33964013; 39->32974385; 40->22289357; 41->28008216; 42->30666910; 43->28264566; 44->31724285; 45->26606037; 46->23684835; 47->30399387; 49->33775472; 50->37904977; 51->35966095; 52->34463183.
   - The work **agrees**
4. Lines 21 and 27 share record 23238224 (7 copies) and lines 34 and 49 share record 33775472 (5 copies). Each record goes in once with both lines' copies, each copy at its own line's price.
   - The work **agrees**
5. Six titles carry 907 with \$b ADD: line 1 (bib 1002865), 6 (1039417), 9 (1040233), 38 (1036120), 40 (1036588), 47 (1034902). Three carry \$b OVL: line 16 (1043776), 33 (1044015), 42 (1041350). The other 36 records are new and have no 907; other catalog check rows are a different edition, format, volume or author.
   - The work **agrees**
6. Lines 20, 24 and 25 have only a CIP (level 8) print record, so they load and are marked RECHECK. Lines 3 (level 4), 7 (level 4), 14 (level 7) and 18 (level 1) are the other picks below full level.
   - The work **agrees**
7. Prebind lines 4, 37, 40, 43 and 46 use the publisher's record found by title, with the prebinder's ISBN added as 020 \$a ... \$q (prebound). Line 46 is the 2025 first paperback record 23684835, not the 2024 hardcover; line 37 is Hollis, not the Marlowe adult novel.
   - The work **agrees**
8. Call numbers by line: 1 E BRA; 2 684.1 LAI; 3 FIC AVI; 4 E HAY; 5 940.54 HAR; 6 E VOL; 7 SPA E QUI; 9 GN KES; 10 551.21 DRU; 11 FIC BLU; 12 PRO 371.5 BEL; 13 GN KES; 14 GN SAT; 15 624.2 FAR; 16 E NAM; 18 597.85 YOU; 19 B CLE; 20 E ODW; 21 FIC TEA; 22 B CAR; 23 SPA E VOL; 24 523.78 TIL; 25 FIC RUS; 26 FIC ASH; 27 FIC TEA; 28 E OKA; 29 E DEL; 30 E WHI; 31 599.4 BEL; 33 FIC BOU; 34 E PEL; 36 FIC SOR; 37 FIC HOL; 38 FIC MCC; 39 E TRA; 40 FIC LIN; 41 PRO 372.41 HAR; 42 975.6 LOC; 43 513.26 MAR; 44 FIC IYE; 45 E NG; 46 FIC CAS; 47 978 PRU; 49 E PEL; 50 B BAN; 51 GN AMA; 52 612.2 OSE. Line 47 takes 978 PRU from the catalog, not 978.03 from the 082.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/1700-build-the-catalog-load-file-for-shipment-014/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/1700-prepare-january-worldcat-records-for-koha/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
