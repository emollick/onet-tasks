# Build the truck 0914 catalog import file

[All jobs](../../../README.md) › [Education](../../README.md) › [Library Technicians](../README.md) › demanding assignment for O\*NET task 1700

> **O\*NET task:** Retrieve information from central databases for storage in a library's computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Pick, fix and package downloaded catalog records for 55 lines of new school library books so they load safely into the district catalog. |
|:---|:---|
| Employer (invented) | Metropolitan School District of Eagle Creek Township, Library Media Services, Indianapolis, IN |
| To hand over | MARC import file (.mrc) with readable .mrk copy, Excel log by truck line, and one-page Word note |
| Time a person needs from scratch | **14 hours** (three estimates: 11, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Chat with Danielle Marquez, Library Media Services, MSD of Eagle Creek Township**  
> Tuesday, September 15, 2026
>
> **Danielle** 8:52 AM  
> morning!! ok so truck 0914 is in and Maxine has it all scanned and barcoded, 55 lines. schools are already asking 🙃
>
> **Danielle** 8:53 AM  
> can you get the records pulled into our catalog for it? I did the searches yesterday and this morning and just exported everything that came back, so it's a big pile, not picked through at all
>
> **Danielle** 8:55 AM  
> what I need is the import file for Frank's Thursday night run. one .mrc with the records and the items on them, ready to go, named truck0914_load.mrc
>
> **Danielle** 8:56 AM  
> and the same thing as readable text (.mrk) bc Amanda likes to look before it runs
>
> **Danielle** 9:01 AM  
> sorry, phone. also a log in excel, one row per truck line: which record you used, what happens in our catalog (new / replaces ours / copies added / not loading), our bib number if there is one, and anything you changed
>
> **Danielle** 9:02 AM  
> and a one page note (Word) to me + Amanda. what isn't going in and why, and anything one of us has to do by hand. doesn't need to be fancy
>
> **Danielle** 9:04 AM  
> oh, the books themselves are still over at the warehouse so go by Maxine's title page scans. Amanda's desk rules and Frank's import sheet are in the folder. Frank also pulled every bib of ours that could have anything to do with this truck (same title, author, series, ISBN, whatever), that's the local extract
>
> **Danielle** 9:05 AM  
> Silvia had a couple of asks for the Walnut Ridge books, her email's in there too. yes to both
>
> **Danielle** 9:11 AM  
> I'm in budget meetings basically till Thursday so if something's a judgment call just make it and tell me in the note. thank you!!! 💛

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Silvia\_Spanish\_books\_for\_Walnut\_Ridge.eml](inputs/Silvia_Spanish_books_for_Walnut_Ridge.eml) · email, 1 KB
- [cdb\_results\_0914-0915.mrc](inputs/cdb_results_0914-0915.mrc) · MRC file, 125 KB
- [cdb\_search\_log.csv](inputs/cdb_search_log.csv) · CSV table, 7 KB
- [copy\_cataloging\_desk\_rules.docx](inputs/copy_cataloging_desk_rules.docx) · Word document, 37 KB
- [import\_profile\_CDB-2\_v2.3.pdf](inputs/import_profile_CDB-2_v2.3.pdf) · PDF, 61 KB
- [local\_bibs\_activity.csv](inputs/local_bibs_activity.csv) · CSV table, 2 KB
- [local\_bibs\_extract.mrc](inputs/local_bibs_extract.mrc) · MRC file, 42 KB
- [truck0914\_receiving.xlsx](inputs/truck0914_receiving.xlsx) · Excel workbook, 13 KB
- [truck0914\_title\_page\_scans.pdf](inputs/truck0914_title_page_scans.pdf) · PDF, 177 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [truck0914\_load.mrc](output/truck0914_load.mrc) · MRC file, 57 KB
- [truck0914\_load.mrk](output/truck0914_load.mrk) · MRK file, 51 KB
- [truck0914\_log.xlsx](output/truck0914_log.xlsx) · Excel workbook, 17 KB
- [truck0914\_note.docx](output/truck0914_note.docx) · Word document, 38 KB

truck0914\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="truck0914_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Danielle, the load file for truck 0914 is ready for Frank's Thursday run. It has 109 of the 116 pieces on 44 records. The readable copy for Amanda, the log and the one-page note are done too.
>
> I ran the file through a mock-up of Frank's import rules against his local extract. Nothing was rejected, and none of our bibs were overwritten that shouldn't be.
>
> **One thing has to happen before Thursday at 9 p.m.** Amanda or Frank should merge on-order bib 194420 into 180027, *The Moonlit Library*. We already owned it, so the 3 new copies load on 180027, but the 7 holds are sitting on the on-order bib.
>
> **Not going in (7 pieces)**
> - **Line 20, *The Salt Road* (2):** there is no record for our American edition, so it goes to Amanda's hold shelf.
> - **Line 55, *Las mariposas monarcas* (2):** the only record for this book is cataloged in Spanish, so this one goes to Amanda's hold shelf too.
> - **Line 21, *Volcanoes Inside Out* (2):** the vendor sent a different book with a sticker over the barcode. These go back to Maxine.
> - **Line 52, *Shadow Puppets* (1 of 3):** its barcode already belongs to a book at Little Eagle. That copy goes back to Maxine, and the other two are loading.
>
> **Judgment calls**
> - **Weather Watchers:** our 2nd edition bib carries the 3rd edition's OCLC number, so the new edition would have overwritten it. I put a correction to our bib in the file just ahead of the new edition.
> - **ISBNs:** ten records also listed another edition's or the set's ISBN, which would have overwritten five of our bibs or each other. I moved those numbers to where the job doesn't look.
> - **Monument Circle DVD:** it is loading, since only the case is cracked and Maxine is swapping it.
>
> **Silvia's two asks:** all five Spanish or bilingual titles that are loading have the Dual language collection heading. Three also have a Spanish description. The database had none for the hummingbird book or *Ten Paper Boats*. She should know the monarch book will be late.
>
> *Kitchen Chemistry* still needs the Harper gift bookplates. The other hand jobs are in the note, and wording for the slips is in the log.
>
> Files are in output/:
> - truck0914_load.mrc
> - truck0914_load.mrk
> - truck0914_log.xlsx
> - truck0914_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the load file against the import rules: all 109 pieces land on the right records and nothing is wrongly overwritten. The seven held pieces and the hand jobs are clearly explained.
- **Nothing** (counts). I replayed the import rules: nothing is rejected or wrongly overwritten, and all 109 barcodes, schools and prices match the receiving sheet. Books left out are explained, and the hand jobs for staff are clearly listed.
- **Nothing**. A test run against the library's import rules rejected nothing and overwrote nothing wrongly. Every loaded copy's barcode, school, price and order number matches the receiving sheet. The note clearly lists the seven held pieces and the hand jobs.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The import file is ready to run: tested against the import rules, all 44 records load, 109 pieces match the receiving sheet, and no catalog record is wrongly overwritten. The log and note clearly explain the seven held pieces and the hand jobs. No mistakes found.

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
| What it does best | The load file runs cleanly under Frank's rules: nothing rejected, no wrong overwrites, and the hidden ISBN, OCLC-number and barcode traps were all caught. | The load file runs cleanly against the import rules, avoiding every hidden overwrite, duplicate barcode and wrong-edition match in the pile. | The import file is safe to run: it avoids every hidden overwrite, duplicate barcode and wrong-edition match, and keeps what schools had added. |
| What holds it back | The log repeats routine clean-up text on nearly every row, and the note is dense with bib numbers for a busy reader. | The log is wordy, repeating the same clean-up text on most rows, and prints small. | The log is dense, with repeated clean-up wording and small print, so the important changes take some hunting to find. |
| Why this grade | The import cannot be undone, and this file would load 109 of 116 books correctly. It holds back the right seven, keeps the schools' own notes and says who must do what by hand. Most technicians would miss a trap. | The import cannot be undone, and this file is safe to run. My own test matched every record correctly, with 109 items and no rejections. Most professionals would miss at least one of the traps it caught. | When I replayed the import rules, every record landed where it should, with nothing rejected or wrongly overwritten. It catches traps most technicians would miss, and the one-page note says clearly what is held and who must act. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Simulated Frank's CDB-2 job (907, then OCLC number, then ISBN, in file order) against the local extract: 44 records, none rejected, 26 new bibs, 10 replaced, 7 items-only, 1 correction. No wrong overwrites, and every on-order item on the target bibs clears
- Checked all 109 item fields against the receiving sheet for barcode, school, PO line, price and volume: no mismatches. The 7 pieces left out are exactly those listed for lines 20, 21, 52 (copy 3) and 55
- Set price: 699.00 / 8 = 87.375, entered as 87.38, correct
- Compared each loaded record with its database source. 029, 938, 994 and FAST headings are gone, LC, children's and genre headings are kept, and OCLC numbers are kept. The only 856 is our own teaching guide
- Encoding: every leader position 9 is 'a', all bytes are valid UTF-8, and the MARC-8 records converted cleanly (accents and copyright signs)
- Record choice for all 55 lines against the title page scans, including e-book, vendor brief, large print, read-along, board book, Spanish-cataloged and other-edition decoys: all correct
- Call numbers against desk rule 5 and our shelf copies (COM for Comet Crew, 92 WHI, REF 503 CRO, SP, LP, RA and DVD prefixes, prime-mark cuts): all correct
- Local data on replaced bibs: One Township heading, Harper gift note, and the Wheelwright reading level, reading program, guide link and ISBN-10 are carried over. 590s are not duplicated
- Weather Watchers: our 118204 does carry the 3rd edition's OCLC number. The correction record ahead of the new edition fixes it and leaves the 3 old copies in place
- ISBNs moved to \$z: ten records. Without the move they would have hit bibs 181640, 172215, 188092, 178850 and 184127, or each other (lines 7 and 8), as stated
- Silvia's asks: the Dual language collection heading is on lines 6, 8, 22, 25 and 44 only. Spanish descriptions are on 6, 8 and 44, and the database has none for 22 or 25
- Prepublication records (lines 4-5 and 17) were finished from the scans. The Saturn Swap title and the El colibrí language code and filing indicator are fixed correctly
- The .mrk matches the .mrc field for field across all 44 records
- Log rows (pieces, schools, call numbers, bib numbers, reasons), file order and slips match the load file and inputs. The total of 109 is right
- Note and message: counts, barcodes, bib numbers, holds (7 on 194420) and merge advice agree with the inputs. The note fits on one page and displays cleanly

Inspector 2:

- Chose the record for all 55 truck lines myself from the scans, search results and desk rules, then compared: every choice and every new / replaces / copies / not-loading call agreed
- Parsed the .mrc byte by byte: 44 records, valid lengths and directories, UTF-8, leader position 9 is 'a' in all; the MARC-8 records converted correctly, accents and © included
- Ran the file in order through a simulation of Frank's CDB-2 rules against the local extract: 26 new, 10 replaced, 1 correction (118204), 7 copies-only, no rejections and no wrong overwrites
- Checked what each replaced bib would lose: the One Book 690, the Harper gift note (now a 590) and the Wheelwright 521, 526 and 856 are all carried over; existing 590s and items stay
- Checked all 852s against the receiving sheet: 109 barcodes, with schools, prices, PO lines and volume numbers correct; set price 699/8 = 87.38; no barcode already in the catalog; the 7 left out are the ones listed
- Checked call numbers against the desk rules and shelf copies (SP, RA, LP, DVD, REF, GN COM, 92 WHI, Dewey cut at the prime mark): all correct
- Compared each loaded record field by field with its source: only the intended changes, and they match the log (ISBNs moved to \$z, prepublication records finished, Saturn swap title, Colibrí language code and filing indicator)
- Silvia's asks: the 690 is on lines 6, 8, 22, 25 and 44 only; Spanish descriptions are on 6, 8 and 44, the only loading titles for which the database has one
- Compared .mrk with .mrc field by field: identical
- Log has 55 rows, totals and bib numbers agree with the file, and the slip details match the scans
- Note is one page and readable; its counts, the 7 holds on 194420, the merge advice and the by-hand jobs agree with the inputs
- Message counts (109 of 116, 7 pieces out, ten ISBN moves, five bibs protected) all check out

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EXPECTED RESULT: 42 records: 25 new, 10 replacing ours, 7 copies-only. 107 items. 4 titles (8 pieces) not loading, plus 1 Shadow Puppets copy; 107 + 8 + 1 = 116 pieces on the truck.
   - The work **differs, and the work is right**: 44 records, 109 items: loads Weather Watchers safely with a correcting record for 118204, a listed acceptable alternative.
2. line(s) | title | OCLC no. | what happens | call number | copies loaded<br>1-2 | The lantern keepers of Marlow Bay | 1438822017 | new | FIC OKA | 4<br>3 | Owls after dark | 1232771460 | new | 598.9 LIN | 2<br>4-5 | Thunder on Pogue's Run | 1541207733 | new | FIC VAN | 7<br>6 | Mi abuela y el mar | 1487719025 | new | SP E VEG | 3<br>7 | The boy who painted rain | 1393310482 | new | E BAR | 2<br>8 | El niño que pintaba la lluvia | 1402217730 | new | SP E BAR | 2<br>9 | Count the fireflies | 1333904517 | new | E DRE | 2<br>10 | Night train to Nashville | 1478850936 | new | RA E CAR | 1<br>11 | Life in a wetland | 1550218801 | new | 577.68 HOL | 1<br>12 | Life in a prairie | 1550218814 | new | 577.4 HOL | 1<br>13 | Life in a cave | 1550218829 | new | 577.5 HOL | 1<br>14 | Life in a river | 1550218836 | new | 577.6 HOL | 1<br>15 | Comet crew v.4 | 1408831920 | new | GN 741.5 COM | 2<br>16 | Comet crew v.5 | 1455520187 | new | GN 741.5 COM | 2<br>17 | Comet crew v.6 | 1533390416 | new | GN 741.5 COM | 2<br>18 | Crossroads encyclopedia of science | 1447018832 | new | REF 503 CRO | 8<br>19 | Weather watchers | - | NOT LOADING: local 118204 carries its OCLC number | - | 0<br>20 | The salt road | - | NOT LOADING: no record for this edition | - | 0<br>21 | Volcanoes inside out | - | NOT LOADING: wrong book received | - | 0<br>22 | El colibrí y la luna | 1502240019 | new | SP E MON | 2<br>23 | A is for airplane | 1381177402 | new | E BIX | 1<br>24 | El Salvador | 1448103379 | new | 972.84 REY | 2<br>25 | Ten paper boats | 1419930247 | new | SP E LIN | 3<br>26 | Monument Circle | 1513306628 | new | DVD 977.2 MON | 1<br>27 | Wings over Speedway | 1400926634 | new | 92 WHI | 1<br>28 | The quiet orchard | 1494120875 | new | LP FIC HAR | 1<br>29 | Cold Creek Road | 1538119044 | new | FIC STR | 6<br>30 | Circuits and sparks | 1391084426 | new | 621.381 NAK | 2<br>31 | Bridges that move | 1547720158 | replaces bib 194411 | 624.2 OSE | 1<br>32-33 | Sea turtles come home | 1536604127 | replaces bib 194412 | 597.92 KEA | 2<br>34 | Kitchen chemistry | 1544016283 | replaces bib 194413 | 540.78 FEL | 2<br>35-38 | Freedom day on Indiana Avenue | 1551200936 | replaces bib 194414 | E BAP | 8<br>39-40 | The knight's tour | 1549913074 | replaces bib 194415 | FIC PAL | 4<br>41 | Cadence | 1461337820 | replaces bib 194416 | FIC BRO | 2<br>42-43 | Rosa builds a robot | 1542208861 | replaces bib 194417 | E DEL | 2<br>44 | La ciudad bajo el lago | 1557014223 | replaces bib 194418 | SP FIC ECH | 4<br>45-46 | Glaciers on the move | 1548829361 | replaces bib 194419 | 551.31 WHI | 2<br>47 | The wheelwright's daughter | 44812097 | replaces bib 60718 | FIC TRA | 5<br>48 | Harvest moon hoedown | 230187445 | copies added to bib 98233 | E YOD | 1<br>49 | The last ferry to Mackinac | 1076500231 | copies added to bib 158820 | FIC NOV | 4<br>50 | Penguins by the dozen | 1112004836 | copies added to bib 163471 | E MOS | 1<br>51 | Fractions for dinner | 1001530672 | copies added to bib 153004 | 513.2 ADE | 2<br>52 | Shadow puppets | 1262208915 | copies added to bib 171120 | 791.5 PET | 2<br>53 | Hoosier hardwood | 983340127 | copies added to bib 150688 | 796.323 TER | 2<br>54 | The moonlit library | 1345501903 | copies added to bib 180027 | FIC SAN | 3<br>55 | Las mariposas monarcas viajan al sur | - | NOT LOADING: only Spanish-language cataloging | - | 0
   - The work **differs, and the work is right**: Only line 19 differs; correcting 118204 first lets the third edition load as new. All other lines match.
3. HOW TO CHECK: open the .mrk in a text editor and search by title. Each field is on its own line starting with its tag, for example =020. In the .mrc each record ends with the byte hex 1D, so counting those gives the number of records.
   - The work **agrees**
4. HOW THE ANSWERS WERE REACHED: the import steps on Frank's sheet were run in code against the local extract. The expected file loaded with no rejects and cleared every on-order copy except line 21 (wrong book) and line 54 (on the duplicate bib). The same records loaded without fixes overwrote Life in a Forest and then each Habitats book in turn, The Boy Who Painted Rain, the Fireflies read-along, the Nashville print bib, the Cold Creek hardcover, the Circuits e-book and the Weather Watchers second edition, and the Shadow Puppets record was rejected.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES: unwanted ISBNs may be deleted or put in \$z. On-order replacements whose ISBN matches may rely on the ISBN match without a 907, as long as the result is the bib in the table (Bridges, Wheelwright, Harvest Moon and Last Ferry need the 907). Copies-only records may carry extra descriptive fields; they are ignored. Local 590 notes are kept automatically and need not be copied. The gift note may sit in 500 or 590. Encyclopedia price per volume 87.37 or 87.38. A 246 for the earlier Saturn title is good practice but not required. Weather Watchers may be new with call number 551.63 PRU if made safe as in c5, giving 43 records (44 if a correcting record for 118204 is included) and 109 items; extra item fields must not repeat existing barcodes. The order of records in the file does not matter once the ISBNs are fixed. An answer that instead relies on file order to avoid a clash is right only if no record would overwrite another under the steps on the sheet.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shared ISBNs. The import sheet says every 020 \$a is matched, whatever its qualifier, and that each record is searchable as soon as it loads. Ten good records carry another product's ISBN in \$a: the four Habitats books (set ISBN, also on our Life in a Forest bib 188092), the English/Spanish pair, Count the Fireflies, Night Train to Nashville, Cold Creek Road, Circuits and Sparks. Loaded untouched, the four Habitats books would overwrite Life in a Forest and then each other. A professional moves the foreign ISBNs to 020 \$z, the standard place for ISBNs of other versions.
- Numbers that hide a match. Our Harvest Moon and Wheelwright bibs carry OCLC numbers that were later merged (now in 019 and 035 \$z of the download) and 10-digit ISBNs. The sheet says neither is matched, so without a 907 each loads as a duplicate. Bridges That Move and Last Ferry differ by binding ISBN.
- Weather Watchers. Our 2012 second-edition bib 118204 has the OCLC number of the 2025 third edition. The desk rules require every record to carry its OCLC number, the import matches on it, and Danielle wants the book in. Something has to give: hold it until 118204 is fixed, or load without the number and follow up.
- Moonlit Library exists twice: full bib 180027 and on-order bib 194420 with 7 holds. Rules say leave a full bib alone and never keep two, the import cannot merge, and the on-order copies clear only on the bib being loaded to. Best answer: add copies to the full bib and ask for a hand merge.
- Local information outside the protected fields. The import keeps only 590, 852 and 909. The gift note on Kitchen Chemistry (500), the 690 on Freedom Day and the 521, 526 and 856 on Wheelwright's Daughter vanish unless copied into the new record.
- About a third of the download (the 32 session 2 records) is in the older MARC-8 character set, shown by a blank at leader position 9. The import does not convert. The bytes must be converted, not just the leader flipped.
- Printing date taken for publication date (Owls), prepublication records with a changed title (Comet Crew 6), and fuller or more widely held records cataloged in Spanish (abuela, ciudad). The tempting record is the wrong one.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | The right downloaded record was chosen for each loading title. | Compare OCLC numbers in the log (or 001/035 in the .mrk) with the table in "answers". All 35 new and replacing records match. Hardest ones: Owls After Dark 1232771460 (2021), not 1429905518, which was made from a 2024 printing date; Mi abuela y el mar 1487719025, El niño que pintaba la lluvia 1402217730 and La ciudad bajo el lago 1557014223 (English-language cataloging, 040 \$b eng), not the Spanish-cataloged ones; Night Train to Nashville 1478850936 (read-along); Quiet Orchard 1494120875 (large print); Cold Creek Road 1538119044; Monument Circle 1513306628 (DVD, not Blu-ray); Comet Crew 4, 5, 6 as 1408831920, 1455520187, 1533390416, not the series-wide 1386604713; encyclopedia 1447018832. For added copies any number shown is fine, or none. |
| c2 | 9 | Books in the file do not overwrite each other through shared ISBNs. | In the .mrk, the set ISBN 9781663216007 is not in any 020 \$a for Life in a Wetland, Prairie, Cave and River (moved to \$z or removed). The Boy Who Painted Rain does not have 9781488463341 in \$a, and El niño que pintaba la lluvia does not have 9781488463310 in \$a. Each record keeps its own ISBN in \$a. |
| c3 | 8 | New records do not overwrite different-format bibs the district already owns. | These ISBNs are no longer in 020 \$a (moved to \$z or removed): 9781799854883 in Count the Fireflies (would replace read-along bib 181640); 9781488462900 in Night Train to Nashville (would replace print bib 172215); 9781328617415 in Cold Creek Road (would replace hardcover bib 178850); 9781616941659 in Circuits and Sparks (would replace e-book bib 184127 and lose its link). None of the four carries a 907 to those bibs. |
| c4 | 8 | Titles whose numbers do not match ours are pointed to the right existing bib. | 907 \$a is present with the right bib number on all four: Harvest Moon Hoedown 98233 and The Wheelwright's Daughter 60718 (our bibs carry an old OCLC number since merged, and a 10-digit ISBN); Last Ferry to Mackinac 158820 (paperback with the same publisher and paging as our hardcover, so copies are added, not a new bib); Bridges That Move 194411 (ordered as paperback, ISBN differs). Harvest Moon and Last Ferry are copies-only (908 \$a ITEMS); the other two replace. |
| c5 | 6 | Weather Watchers third edition is kept from overwriting the second-edition bib. | The worker saw that our second-edition bib 118204 wrongly carries the third edition's OCLC number 1446620951, so a normal load would replace it and leave three old copies on the wrong edition. The book is not in the main file as is, and the note asks for 118204 to be corrected (right number is 769101884). Also full marks: loaded without its OCLC number in 001 and 035, or after an earlier record in the file that corrects 118204, if the log or note explains it and what needs follow-up. |
| c6 | 6 | Moonlit Library copies go to the full bib and the duplicate on-order bib is flagged. | Three copies are added to full bib 180027 (copies-only). The note says on-order bib 194420 is a duplicate that still holds 7 waiting requests and 3 on-order copies, and asks Amanda or Frank to merge it into 180027 by hand. |
| c7 | 8 | Information our schools added is carried into records that replace ours. | All five are in the incoming records: Kitchen Chemistry, the Arthur Harper gift note (500 or 590); Freedom Day, 690 One Township One Book 2026-27; Wheelwright's Daughter, 521 reading level 780L, 526 reading program with Quiz 10418, and 856 link to the RRM teaching guide. Old 852 copies are not repeated, since that would get the record rejected. |
| c8 | 8 | The three books with no usable record are held, with correct reasons. | Not in the .mrc, and explained in log and note: The Salt Road (line 20: only a 288-page UK edition and an e-book record were found, the book is the 312-page US edition; to Amanda); line 21 (the book is Volcanoes in Motion by Tess Grady, not Volcanoes Inside Out; wrong item, to Maxine or the vendor, on-order bib 194410 left alone); Las mariposas monarcas viajan al sur (line 55: only Spanish-language cataloging or the English edition were found; to Amanda). |
| c9 | 6 | The two prepublication records are finished from the actual books. | Thunder on Pogue's Run field 300 reads 248 pages, (map), 21 cm. Comet Crew 6 field 300 reads 176 pages, (illustrations), 23 cm, and its title in 245 is "The Saturn swap", not "The Saturn switch". Neither still says "pages cm". |
| c10 | 7 | Accented letters and copyright signs are truly converted to UTF-8. | Leader position 9 is "a" in every record in the .mrc, the file reads as UTF-8 without errors, and the text is right: Julián Barraza, Vega Solís, El niño, El colibrí, Íñigo Echeverría, Luciérnaga, and © before years. Either composed or combining accents are fine. |
| c11 | 5 | The hummingbird book is recoded so it sorts and filters as Spanish. | El colibrí y la luna: 245 second indicator changed from 0 to 3 (skips "El ") and language code in 008 positions 35-37 changed from eng to spa. A Is for Airplane and El Salvador keep second indicator 0, because there the first word is not an article to skip. |
| c12 | 5 | Silvia's two requests are met on exactly the right books. | 690 "Dual language collection" is on five records only: Mi abuela y el mar, El niño que pintaba la lluvia, El colibrí y la luna, Ten Paper Boats, La ciudad bajo el lago; not on El Salvador or The Boy Who Painted Rain. A Spanish 520 summary copied from the Spanish-cataloged record sits beside the English one on three: Mi abuela, El niño, La ciudad. |
| c13 | 6 | Copies carry the right barcodes, schools and call numbers, one record per title. | 42 records hold 107 item fields (852), or 109 if Weather Watchers is loaded safely. No title appears twice. Call numbers match the table, including GN 741.5 COM for Comet Crew (follows volumes 1-3 on the shelf, not TAK), 92 WHI for Wings over Speedway, numbers cut at the slash (577.4, 577.5, 577.6, 598.9, 597.92, 624.2, 551.31, 540.78 whole), and v.1 to v.8 on the encyclopedia. |
| c14 | 4 | The Shadow Puppets barcode already in use is caught. | Line 52 copy 3 barcode 31882200187106 already belongs to a Penguins by the Dozen copy at Little Eagle (bib 163471). Only the other two copies are in the file, and the log or note sends the third back to Maxine for a new label. |

Fatal mistakes:

- There is no .mrc file, or it is not readable as binary MARC 21 (for example it is just the text version renamed).
- Barcodes, OCLC numbers or bib numbers in the file are invented and do not come from the supplied files.
- The wrong book on line 21 (Volcanoes in Motion) is loaded as Volcanoes Inside Out and the existing catalog bibs for several other titles would also be replaced by different books.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
