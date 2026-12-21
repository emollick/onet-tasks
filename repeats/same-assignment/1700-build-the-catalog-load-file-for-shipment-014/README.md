# Build the catalog load file for shipment 014

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 1700 of [Library Technicians](../../../jobs/25-education/25-4031.00-library-technicians/README.md)

> **O\*NET task:** Retrieve information from central databases for storage in a library's computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/25-education/25-4031.00-library-technicians/1700-everyday-build-the-catalog-load-file-for-shipment-014/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Choose the right union catalog record for each title in a school district book shipment, edit the records to local rules, and produce the load file and log. |
|:---|:---|
| Employer (invented) | Catawba Foothills Schools, Media Services, Hickory, NC |
| To hand over | MARC load file (.mrc) and Excel load log |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

Covering note. The graders did not see it.

> Martha,
>
> The load file and log for MS-2026-014 are ready for Gabriel. The file has 45 records and 217 copies. Another 11 copies are on hold, which accounts for all 228 received. I checked the file by script against the Copies tab and profile rev. 7, but it hasn't been through Gabriel's loader.
>
> **On hold for Rosemary (3 titles, 11 copies).** These won't be findable on the 24th unless she gets to them first:
> - **Line 17, *Code Your Own Cardboard Robot*, 3 copies:** CUC has only the vendor's level 3 record and an e-book record.
> - **Line 35, *Math Talks Every Day*, 2nd ed., 1 copy:** CUC has only the 2nd edition e-book and the 2019 1st edition in print.
> - **Line 48, *Trolleys, Mills and Main Street*, 7 copies:** CUC had no hits by ISBN or title.
>
> **Why 45 records for 52 lines.** Besides the three holds:
> - Lines 8 and 32 were backordered and nothing came.
> - *Under the Loom* (lines 21 and 27) and *Biscuit Weather* (lines 34 and 49) each came in two bindings that share one CUC record. Each is sent once with all its copies.
>
> **Titles we already own.**
> - Copies on lines 1, 6, 9, 38, 40 and 47 attach to our existing bibs.
> - Lines 16, 33 and 42 replace our brief bibs.
> - The other catalog check rows were a different edition, volume, format or book, so those titles load as new bibs. Line 35 is on hold.
>
> **For Rosemary after the load:**
> - **Lines 20, 24 and 25** are marked RECHECK. Only prepublication (CIP) records were usable, so they have no paging.
> - **Line 14, *Moth Girl*,** has a thin record with one subject heading. The full record was cataloged in Spanish, so I couldn't use it.
> - **Line 40, *Ember Falling*,** attaches to our existing bib, and the loader doesn't change that bib. The prebind ISBN won't be searchable unless she adds it by hand.
>
> The files are in output/:
> - MS-2026-014_load.mrc
> - MS-2026-014_log.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every title has the right catalog record, cleaned up as the rules require. All 217 copies carry the correct barcode, school, price and shelf label. The log covers all 52 lines, explains the three holds, and its totals agree.
- **Nothing** (counts). Every title has the right record, cleaned up as the district's rules ask. All 228 copies are accounted for with correct barcodes, schools and prices, and the three held titles are explained. It can go to the loader.
- **Nothing**. Each title has the right catalog record, cleaned as the rules require. All 228 copies are accounted for, with matching barcodes, schools and prices. The three titles without a usable record are held with clear reasons.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Ready to load: every title has the right catalog record, cleaned as the district's rules require, with all 217 copies carrying the correct school, call number, barcode and price. The log covers all 52 lines and explains the three holds. No mistakes were found.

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
| What it does best | All 45 records are the right choice, cleaned to the profile, with all 217 copies carrying correct barcodes, schools, prices and call numbers. | Every title got the right catalog record, cleaned exactly to the profile, with all 217 copies carrying correct barcodes, schools, prices and call numbers. | Every title got the right catalog record, and all 217 copies in the file carry the correct school, price and call number. |
| What holds it back | Some routine choices, such as picking one of two full records, go unexplained in the log on several lines. | Some log notes are terse or spell out routine choices, so the few items needing Rosemary's attention do not stand out as strongly as they could. | Some notes are terse, and a few record choices between competing full records are not explained in the log. |
| Why this grade | I checked every record against the source files and rules and found no errors, traps included. The file can be loaded Thursday as is, and the log clearly explains holds, rechecks and near-matches. Most professionals would slip somewhere. | I rechecked all 45 records and 228 copies against the rules and found no errors. Most experienced staff would slip on at least one trap in this detailed job; this file can be loaded as is. | I checked the file against the import rules and found no errors in record choice, cleanup, copies or totals. Most experienced technicians would slip on at least one of the many traps here. It can be loaded as is. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Record choice: checked all 52 lines against the CUC candidates (020 \$a, format, edition, 040 \$b, encoding level, DLC, then pcc, then latest 005). All 45 picks and the 3 HOLDs follow the profile.
- File structure: parsed the .mrc at byte level. 45 records; lengths, directories, UTF-8 and Leader/09 are valid, and records run in receiving-line order.
- Field edits: compared every loaded record with its source record. Only the fields the profile names were removed or added. 035, 040 \$d, the prebound 020s and the sears/lcgft headings are right.
- Copies: matched all 217 of the 852 fields to the Copies tab and unit prices. Barcodes, locations, order, prices and first indicators all agree. The 11 missing barcodes are the HOLD copies on lines 17, 35 and 48.
- Call numbers: worked out again from the 1XX, title, 600 and 082 fields, and from the catalog for titles already owned. All agree, including 978 PRU, B CLE, FIC BLU, E NG and E ODW.
- 907 fields: tested all 18 catalog-check rows against 020 \$a. ADD on lines 1, 6, 9, 38, 40 and 47 and OVL on lines 16, 33 and 42 are right. The other rows are not matches.
- Log: all 52 rows agree with the receiving list and the load file. RECHECK is on lines 20, 24 and 25 only, and the factual notes hold against the pull.
- Totals: 45 records, 217 copies in the file plus 11 on hold equals 228 received.
- Log page images: both pages are readable, with nothing cut off or overlapping.

Inspector 2:

- Parsed the load file byte by byte (leader lengths, directory, terminators, UTF-8, Leader/09): 45 valid MARC records, no structural errors
- Re-picked the CUC record for all 52 lines using the profile rules (format, 020 \$a, 040 \$b, encoding level, DLC/pcc/005 tie-breaks): every pick and all three HOLDs agree
- Rebuilt every output record from the CUC pull using section 2 edits and compared field by field: identical, including 035, 040 \$d, deleted 029/037/049/59X/852/856/9XX, and 6XX filtering
- Rebuilt all 852s from the receiving list and Copies tab (barcode, location, prefix, Dewey, letters, price, indicators, order): 217 copies, no duplicate barcodes. The only difference was line 47, where using the catalog's 978 PRU is correct
- Checked merged lines 21/27 and 34/49: each record is sent once at the lower line, with each line's own price on its copies
- Checked 907s against the catalog check by ISBN in 020 \$a, including the ISBN-10 on line 1 and the prebind on line 40: ADD and OVL are correct, and the false title matches are correctly NEW
- Checked prebind lines 4, 37, 40, 43 and 46: right publisher's edition chosen, prebind ISBN added with \$q (prebound)
- Compared all 52 log rows for ISBN, title, CUC number, level, action, bib number, call number, copies and RECHECK: no differences
- Checked the log totals: 45 records, 217 copies in file + 11 on hold = 228 received, which matches the receiving list
- Read the log notes against the CUC pull, catalog check and receiving list: no false statement found
- Viewed both log page images: all text is readable, nothing cut off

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
