# Enter spring stream survey data into BIOMON

[All jobs](../../../README.md) › [Science](../../README.md) › [Biological Technicians](../README.md) › everyday assignment for O\*NET task 20981

> **O\*NET task:** Input data into databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Key 22 handwritten field and bench sheets from a spring stream insect survey into a database load workbook, with correct codes, current names, unit conversions and control totals. |
|:---|:---|
| Employer (invented) | Chesapeake Fall Line Water Authority, Baltimore, MD |
| To hand over | Excel database load workbook (BIO-2026-SP-01.xlsx) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CHESAPEAKE FALL LINE WATER AUTHORITY**  
> Environmental Laboratory, Watershed Monitoring Group
>
> **MEMO**
>
> **To:** Samir Alvarez  
> **From:** Tammy Montgomery  
> **Cc:** Laura Huang  
> **Date:** Monday, June 8, 2026  
> **Re:** Spring bugs into BIOMON
>
> Samir,
>
> Jin finished the last of the spring bench sheets on Wednesday, so the whole set is ready to go into the database. Can you take it this week?
>
> You've got two scans: the field sheets (11 pages) and the bench sheets (11 pages). Everything on them goes into Laura's load template: visits, water quality, habitat, samples and taxa. This is the first spring batch of the year, so close it out as 01. The lookup tables are current as of last week and Laura's entry guide is in there too. She did a new rev in February, so give it a skim even if you know the old one.
>
> Two things so they don't throw you. Herring Run got rained out on April 1 and the crew went back on the 14th, so there are two field sheets for it. Minebank is this year's field duplicate, so that one visit has two samples.
>
> Jin still writes some of the old genus names. He knows. Just follow the guide on those.
>
> What I need back is the filled-in template, one .xlsx, named the way the guide says. Please check your entries against the sheets before you send it. Gerald does the second-person check on Thursday afternoon, so get it to me by noon Thursday, June 11. Laura loads it Friday morning, and the index scores for the stormwater permit report run off whatever is in there.
>
> No need for a write-up. If something on a sheet needs explaining, the comments columns are the place for it.
>
> Thanks, and sorry about Olga's Fahrenheit.
>
> Tammy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BIOMON\_entry\_guide\_rev4.pdf](inputs/BIOMON_entry_guide_rev4.pdf) · PDF, 9 KB
- [BIOMON\_load\_template\_v4.xlsx](inputs/BIOMON_load_template_v4.xlsx) · Excel workbook, 10 KB
- [BIOMON\_lookups.xlsx](inputs/BIOMON_lookups.xlsx) · Excel workbook, 18 KB
- [bench\_sheets\_spring2026.pdf](inputs/bench_sheets_spring2026.pdf) · PDF, 419 KB
- [field\_sheets\_spring2026.pdf](inputs/field_sheets_spring2026.pdf) · PDF, 446 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BIO-2026-SP-01.xlsx](output/BIO-2026-SP-01.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Tammy,
>
> The spring batch is filled in and ready for Gerald: `BIO-2026-SP-01.xlsx`. It has 11 visits, 10 water quality rows, 10 habitat rows, 11 samples and 223 taxa rows, for 1,106 organisms.
>
> I checked every entry against the scans. All 11 bench sheets add up to the totals written on them, and the tallies match the counts. I can't run Laura's loader here, so it hasn't been test-loaded.
>
> **Please confirm**
> - **Entry date:** I put June 8, the date of your memo. If you want a different date, change ENTRY_DATE on the BATCH tab.
>
> **Where the entry differs from the sheet**
> - **Maidens Choice habitat:** Juan's sheet total is 94, but his thirteen scores add to 84. I entered 84 and put the 94 in the comments, as the guide says. The scores are all legible, but he may want to confirm that none of them was written down wrong.
> - **Gwynns Falls at Villa Nova:** both sheets use the old station code, GF-7. It's entered as GWN-070, with a comment.
>
> **Worth knowing for the index scores**
> - **Dead Run:** there is no dissolved oxygen because the meter membrane was torn. Both readings are blank and the row is flagged M.
> - **Moores Run:** the whole tray was picked and gave only 60 organisms. Jin's note is in the sample comments.
> - **Jin's old names:** these are entered under the current names, with his name and count in the comments. Where he had both the old and current name in one sample (Tubificidae with Naididae, Ceratopsyche with Hydropsyche), the two lines are added into one row. Those samples have fewer rows than bench lines.
> - **Minebank duplicate:** Heptageniidae counts toward richness in B26-009, because nothing finer in that family was found in that sample.
>
> Olga's Fahrenheit and the YSI-3 conductivity readings are converted. The verified-by fields are blank for Gerald.
>
> Samir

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

- **Nothing**. Every entry agrees with the handwritten sheets, old names and units are converted as the guide asks, and all totals add up. It is ready for the planned second-person check and loading.
- **Nothing** (counts). The entries match the handwritten sheets, old names and units are converted as the guide asks, and all totals agree. It can go straight to the planned second-person check and then be loaded.
- **Nothing**. The entries match the handwritten sheets. Old names, Fahrenheit and unit conversions, corrections and the rained-out visit follow the guide, and all totals agree. It can go straight to the planned second-person check and loading.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The completed database file matches every field and bench sheet, with old names, unit conversions, corrections and the wrong habitat total handled as the entry guide requires. All totals reconcile, no errors were found, and it is ready for the second-person check.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 223 taxa rows, conversions, merged old names and richness flags match the handwritten sheets and the entry guide, with control totals that tie. | All 223 taxa rows reconcile to the bench sheet totals, with retired names merged, units converted and richness flags set as the guide requires. | All 223 taxa rows match the handwritten sheets, with old names merged, richness flags set correctly and every control total reconciling. |
| What holds it back | nothing | nothing | Comments are sparse in places; Fahrenheit and meter unit conversions and the struck-through pH are not noted for the second-person checker. |
| Why this grade | Every entry I compared with the scans was right, including the easily missed traps: Fahrenheit, meter units, a mis-added habitat total, retired names and double-counting flags. Most people keying this much would leave a slip or two. | Every trap in the handwritten sheets was handled correctly: old names, Fahrenheit, a wrong habitat total, a rained-out visit and struck-out values. The file should load first time, where most technicians would leave a slip or two. | The file is ready to load. Handwritten corrections, unit conversions, renamed species, the rained-out visit and a mis-added habitat total were all handled by the guide, without the few keying slips most people would leave. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The entries match the scanned sheets, totals balance, old names and units are converted as the guide requires, and oddities are noted in comments. It can go straight to Gerald's planned check and then be loaded.
- **Nothing** (counts). The entries I compared match the handwritten sheets, the totals add up, and old names, units and the wrong habitat total were handled as the guide says. It can go straight to the planned second-person check.
- **Nothing**. The entries match the scanned sheets, old names and units are converted as the guide says, and all totals agree. Oddities are noted in the comments. It can go straight to Gerald's planned check.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Every visit, reading, score and organism count matches the scanned sheets, and unit conversions, renamed species, merged rows and richness flags follow the entry guide. Nothing is wrong; the assumed entry date is openly flagged for confirmation.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 223 taxa rows match the bench sheets, with retired names merged, counts reconciled and richness flags set correctly sample by sample. | Every sheet is keyed correctly, with old names merged, units converted, richness flags right and all control totals matching. | All 223 organism rows match the handwritten sheets, with old names, merged lines and richness flags handled exactly as the guide requires. |
| What holds it back | The entry date is assumed from the memo date, so Tammy has to confirm it before loading. | The entry date is assumed from the memo date, and the cover message runs longer than the requester wanted. | The entry date is assumed from the memo date, so Samir must confirm or change it before the file is loaded. |
| Why this grade | Hundreds of handwritten entries were keyed without an error I could find, and every trap in the sheets was handled by the guide. Most technicians would slip somewhere. The short note flags what the checker needs. | Hundreds of handwritten entries were copied without an error I could find, and the tricky rules were followed. Most experienced technicians would slip somewhere in a batch this size, and one slip can bounce the load. | Every figure I compared with the scans was right, including corrected readings, unit conversions and a mis-added total. Most experienced people keying this much handwriting would leave a slip or two for the second checker. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 11 field sheets and compared every SITE\_VISIT, WATER\_QUALITY and HABITAT value with the scan: no differences. This included the F to C and mS to µS conversions, the struck-through pH at HER-030, and the missing DO at DED-010.
- Added up the thirteen habitat scores on every row: all match HAB\_TOTAL. MCR-010 does sum to 84 against 94 on the sheet, and the comment says so.
- Checked sample headers against both sets of sheets (grids, sorter, ID, dates, rep, square feet): all match, and square feet add to 20 on every row.
- Transcribed all 11 bench sheets independently: my counts match the written totals, 1,106 organisms in all.
- Compared my transcription with BENTHIC\_TAXA by code after merging retired names: 223 rows expected and 223 found, with no differences in taxon, stage or count.
- Worked out DISTINCT\_TAXON from guide section 6.2 for every row: no differences.
- Checked taxon IDs and names against the lookup: all exact and current, no duplicate keys, and every retired bench name and count is in COMMENTS.
- Checked BATCH control totals, file name, tab names, column order and date/time text formats against the guide and template: all correct, and the verified-by fields are blank.
- Checked the statements in message.md against the files: they hold, and the assumed entry date is openly flagged for confirmation.

Inspector 2:

- Keyed all 11 bench sheets independently from the scans (stage, tally, count). Every sheet adds to its written total, 1,106 organisms in all.
- Applied the guide rules by code (retired names merged, worms, snails and crustaceans staged U, midge subtotal and n/c shells left out) and compared with BENTHIC\_TAXA. All 223 rows match on ID, name, stage and count, with no extras, gaps or duplicate keys.
- Judged DISTINCT\_TAXON for each sample on its own, including Heptageniidae Y in B26-009, Hydropsychidae Y in B26-007, Empididae P as N in B26-010 and the Cricotopus/Orthocladius group as N. Every flag matches.
- Checked that every retired name and its count is in COMMENTS (Stenonema, Ceratopsyche, Tubificidae, Physella, Dugesia, Asellus). All are there.
- Compared SITE\_VISIT with the 11 field sheets: codes, dates, 24-hour times, crew, weather, flow, NS/HF for April 1, and GF-7 entered as GWN-070. All correct.
- Recalculated the Fahrenheit conversions: 47, 55, 49, 51 and 61 F give 8.3, 12.8, 9.4, 10.6 and 16.1 C. All correct.
- Checked WATER\_QUALITY: mS converted to whole microsiemens, corrected pH 7.41 used, Dead Run DO left blank with M and a reason. All correct.
- Re-added all ten sets of habitat scores. Totals are right, and Maidens Choice is 84 with the sheet's 94 noted in COMMENTS.
- Checked BENTHIC\_SAMPLE: square feet add to 20, grids, sorters, identifiers, dates, reps and totals all match the sheets.
- Checked the BATCH control totals (11, 10, 10, 11, 223, 1106), batch ID, file name and blank verified-by fields. All correct.
- Compared the workbook with the template: tabs, headers, column order and dropdowns are unchanged, and comments are under 250 characters. Dates and times are stored as text in the guide's written format, which I did not count as an error.
- Checked the claims in the message against the files. All hold, and the assumed entry date is disclosed.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Checked every field and bench sheet against the workbook: all 11 visits, readings, habitat scores, sample figures, 223 taxon rows and 1,106 organisms match, totals reconcile, names are current and keys/codes are valid. The two open questions are already flagged in the comments and message for others to confirm.
- **Muse Ember (Meta): nothing**. The template is complete and correctly keyed from all 22 sheets: conversions, retired names, distinct-taxon flags, habitat and sample totals all validate. It is ready for Gerald's second-person check and Laura's load as handed in.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Control totals on BATCH: BATCH\_ID BIO-2026-SP-01; SITE\_VISIT 11 rows, WATER\_QUALITY 10, HABITAT 10, BENTHIC\_SAMPLE 11, BENTHIC\_TAXA 223; SUM\_COUNT 1106. Verified-by fields stay blank. The 230 bench lines become 223 rows because seven pairs merge.
   - The work **agrees**
2. TOTAL\_ORGANISMS by sample, B26-001 to B26-011: 105, 105, 110, 101, 110, 101, 101, 109, 104, 100, 60. Each matches the bench sheet total once the 'Midges to slides' subtotal is left out, and the struck 19 on B26-005 Naididae is keyed as 21.
   - The work **agrees**
3. Retired names go to current taxa with the bench name in COMMENTS: Stenonema to Maccaffertium, Ceratopsyche to Hydropsyche, Tubificidae to Naididae, Physella to Physa, Dugesia to Girardia, Asellus to Caecidotea. Merged rows: B26-002 Hydropsyche 11 and Naididae 5; B26-004 Naididae 15; B26-006 Naididae 22; B26-008 Hydropsyche 7; B26-009 Hydropsyche 7 and Naididae 8.
   - The work **agrees**
4. DISTINCT\_TAXON is Y on 196 rows and N on 27. Y rows by sample, 001 to 011: 26, 21, 17, 20, 16, 16, 15, 20, 19, 16, 10. Family-level entries that stay Y because nothing finer is present include Baetidae in B26-004, Hydropsychidae and Ceratopogonidae in B26-007, and Heptageniidae in B26-009. Heptageniidae in B26-001 and Hydropsychidae in B26-003 and B26-008 are N.
   - The work **agrees**
5. Station GF-7 is entered as GWN-070 from FORMER\_ID in the station lookup, giving VISIT\_ID GWN-070\_20260319.
   - The work **agrees**
6. Unit conversions: SPCOND\_USCM 742 (GWN-070), 915 (SLB-010), 688 (MBR-020), 796 (HER-030, 14 April); AIR\_TEMP\_C 8.3, 12.8, 9.4 (HER-030, 1 April), 10.6 and 16.1 from 47, 55, 49, 51 and 61 F. Afternoon start times are 13:20 (JNF-020) and 12:45 (SLB-010).
   - The work **agrees**
7. HER-030\_20260401 is NS with reason HF and has a SITE\_VISIT row only. HER-030\_20260414 is a separate sampled visit, with pH 7.41 (the correction, not the struck 7.91). MBR-020\_20260409 carries two samples: B26-008 as REP 1 and B26-009 as REP 2.
   - The work **agrees**
8. MCR-010 HAB\_TOTAL is 84, the sum of the thirteen scores; the sheet's 94 goes in COMMENTS. Other totals: 174, 134, 118, 101, 93, 104, 151, 106, 60. DED-010 has DO\_MGL and DO\_PCT blank, WQ\_QUAL M, and the torn membrane noted in COMMENTS.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
