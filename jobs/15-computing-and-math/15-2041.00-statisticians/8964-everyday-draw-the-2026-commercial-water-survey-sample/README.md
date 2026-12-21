# Draw the 2026 commercial water survey sample

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8964

> **O\*NET task:** Apply sampling techniques, or use complete enumeration bases to determine and define groups to be surveyed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a list of eligible business sites from billing records, work out how many to survey in each group, draw the sample and document it. |
|:---|:---|
| Employer (invented) | Biscayne Regional Water & Sewer Authority, Miami, FL |
| To hand over | Contractor sample file and design workbook (Excel), with a two-page sampling statement (Word) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 19) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Malia Harvey <mharvey@brwsa-fl.org>  
> **To:** Dylan Ford <dford@brwsa-fl.org>  
> **Date:** Tuesday, July 14, 2026, 8:52 AM  
> **Subject:** FW: CII survey sample, due to Gulfstream July 24
>
> Dylan,
>
> This one is yours. Build the frame, size and draw the sample, and write it up. I want three files by end of day Monday, July 20:
>
> 1. The sample file for Gulfstream (.xlsx), in their layout exactly. They reject files that are nearly right.
> 2. The design workbook (.xlsx), with the four sheets listed in section 8 of the specification.
> 3. The sampling statement (.docx), two pages at most, ready to go into the permit file.
>
> Follow RS-2026-014 as written. The counts must agree across all three files, and the weights must add back to the frame in every stratum. I will rerun the draw from your workbook, so record the seed, the software and the random starts.
>
> Attached: the specification, Billy's billing extract and his field notes, the sector lookup, the 2021 results and Gulfstream's layout.
>
> Malia
>
> ---------- Forwarded message ----------  
> **From:** Ronald Wong <rwong@brwsa-fl.org>  
> **To:** Malia Harvey <mharvey@brwsa-fl.org>  
> **Cc:** Billy Nguyen <bnguyen@brwsa-fl.org>  
> **Date:** Monday, July 13, 2026, 4:37 PM  
> **Subject:** CII survey sample, due to Gulfstream July 24
>
> Malia,
>
> I signed the sampling specification on Friday. Jennifer Nichols at Gulfstream needs the sample file by July 24 to open the field on August 10, and that date does not move.
>
> Two things matter to me. The number of sites we issue has to stay inside the contract, and each sector has to have a margin of error I can quote. If a sector will miss 10 percent, the statement should say so plainly and give the figure. The water management district asked about exactly that in 2021.
>
> The statement goes into the permit file under my name, so it has to read clearly to their engineer.
>
> Ronald Wong  
> Director, Water Resources Planning  
> Biscayne Regional Water & Sewer Authority, Miami

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CII2021\_stratum\_results.xlsx](inputs/CII2021_stratum_results.xlsx) · Excel workbook, 8 KB
- [CII\_accounts\_extract\_20260706.csv](inputs/CII_accounts_extract_20260706.csv) · CSV table, 1.9 MB
- [CII\_extract\_field\_notes.txt](inputs/CII_extract_field_notes.txt) · text, 2 KB
- [CII\_sector\_lookup.xlsx](inputs/CII_sector_lookup.xlsx) · Excel workbook, 8 KB
- [GFR\_26-118\_sample\_file\_layout\_v2.pdf](inputs/GFR_26-118_sample_file_layout_v2.pdf) · PDF, 4 KB
- [RS-2026-014\_sampling\_specification.docx](inputs/RS-2026-014_sampling_specification.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GFR\_26-118\_SAMPLE\_v1.xlsx](output/GFR_26-118_SAMPLE_v1.xlsx) · Excel workbook, 126 KB
- [RS-2026-014\_design\_workbook.xlsx](output/RS-2026-014_design_workbook.xlsx) · Excel workbook, 1.1 MB
- [RS-2026-014\_sampling\_statement.docx](output/RS-2026-014_sampling_statement.docx) · Word document, 41 KB

RS-2026-014\_sampling\_statement.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RS-2026-014_sampling_statement.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RS-2026-014_sampling_statement.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Malia,
>
> The sample file, design workbook and sampling statement are ready. We issue 1,398 of the 5,283 sites in the frame, 102 under the contract limit of 1,500. The counts agree across all three files, and the weights add back to the frame in all 28 strata.
>
> **Expected margins at 95 percent confidence**
>
> | Sector | Frame | Issued | Expected margin |
> |---|---|---|---|
> | Food service | 1,426 | 377 | ±9.9% |
> | Hospitals and residential care | 107 | 107 | ±6.4% |
> | Industrial | 474 | 168 | ±9.9% |
> | Schools, worship and public institutions | 322 | 144 | ±9.6% |
> | Lodging | 414 | 179 | ±9.6% |
> | **Laundries and vehicle wash** | **95** | **95** | **±11.5%** |
> | Office, retail and other commercial | 2,445 | 328 | ±9.9% |
> | All sectors | 5,283 | 1,398 | ±4.3% |
>
> **For Ronald**
> - **Laundries and vehicle wash will miss 10 percent.** The statement says so in its opening paragraph and again in section 4.
> - **More sample cannot fix it.** Every site in that sector is already issued. If 24 of its 42 class 3 sites respond, rather than the 21 we expect, the margin drops to just under 10 percent. That makes those sites the best place for extra follow-up.
> - **The statement needs his signature and the date.** I left both blank.
>
> **For your review**
> - **Industrial class 3 (IND-3) is issued in full.** It needed 107 sites and has 97, so I recalculated classes 1 and 2 as section 5 requires. Its sites carry CERT_FLAG Y and will get eight call attempts. In all, 372 sites are flagged Y.
> - **Sort ties:** the specification gives no rule for sites with the same district, ZIP and annual use. I broke those ties by PREM_ID.
> - **Laundries and hospitals margins:** I rounded expected completes down, as section 5 does for any class issued in full. Without rounding, laundries would be ±11.2%, still a miss.
> - **Gaps in the contact data:** 75 issued sites have no phone on file, and 20 of those have no contact name either. Language was blank for 232, sent as E per Gulfstream's layout.
>
> **Rerunning the draw:** the seed, software version, 14 random starts and steps are on the Allocation sheet, blocks D and E. The last column of the Frame sheet repeats the selection by formula. I also rebuilt the frame and draw separately from the raw extract and got the same 1,398 sites.
>
> I checked the sample file against every field rule and load check in Gulfstream's layout. It has no account numbers, premise numbers or water use. The workbook has all three, so it should stay internal.
>
> Files are in output/:
> - GFR_26-118_SAMPLE_v1.xlsx
> - RS-2026-014_design_workbook.xlsx
> - RS-2026-014_sampling_statement.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the site list and reran the draw; both matched exactly, and the contractor's file meets its layout. One sentence wrongly says a second industrial group was increased, but the tables are right and no decision depends on it.
- **Nothing** (counts). The site list, counts, weights and error margins hold up, and the random selection repeats exactly. One sentence wrongly says a small industrial group was also increased, but the tables are right and no decision depends on it.
- **Nothing**. The site list, sample, weights and contractor file match the source records and the required layout. One sentence wrongly says two industrial groups were enlarged instead of one, but the table beside it is right and no decision changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The sampling statement says industrial classes 1 and 2 were both raised to make up for class 3 running out of sites. Only class 2 was raised, from 20 to 34 sites; class 1 stayed at 23. The tables are correct. *(fact or figure)*

The verdict: The sample, weights and margins are correct, the three files agree, the draw can be repeated exactly, and the contractor file fits the required layout. The only fault is one sentence in the statement that wrongly says industrial class 1 was increased.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The draw can be rerun exactly from the workbook, and counts, weights and margins agree across all three files. | Frame, allocation, draw and weights agree across all three files, and the workbook lets the manager rerun the draw exactly. | The draw can be rerun exactly from the workbook, and counts and weights agree across all three files in every stratum. |
| What holds it back | One sentence in the signed statement wrongly says industrial class 1 was raised, when only class 2 was. | The statement wrongly says industrial class 1 was raised along with class 2, a sentence to fix before the director signs. | The signed statement wrongly says industrial class 1 was raised along with class 2, which needs a one-line fix before filing. |
| Why this grade | All three files follow the specification, stay under the contract limit and agree with each other. The statement plainly says laundries will miss the target, at 11.5 percent. The only confirmed error is one harmless sentence. | All three files are ready to use, with matching counts and a sample file that meets the contractor's layout. The one sector missing its target is stated plainly. The only slip is one harmless sentence. | All three files follow the specification, agree with each other and can be used now. The statement plainly says laundries will miss the target, at 11.5 percent. The only error is one harmless sentence about industrial classes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rebuilding the site list and sample from the raw records gave identical results, and the contractor file passes every layout rule. One sentence wrongly says industrial class 1 was raised; every count, weight and margin is right.
- **Nothing** (counts). The sample repeats exactly from the recorded seed, the counts agree, the contractor file meets the layout, and the expected miss is stated plainly. One loose phrase about industrial class 1 changes no number or decision.
- **Nothing**. The contractor file fits the required layout, counts and weights agree everywhere, and the laundries shortfall is stated plainly. One sentence wrongly says two industrial groups were raised, not one, but every published figure is right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The sampling statement says industrial classes 1 and 2 were both raised to make up for the shortfall in class 3. Only class 2 was raised, from 20 to 34 sites; class 1 stayed at 23. The counts, weights and margins are still correct. *(fact or figure)*

The verdict: The survey list, sample sizes, random draw, weights and contractor file all hold up when rebuilt from the raw billing data, and the one sector that misses its target is plainly disclosed. One sentence in the permit statement wrongly says industrial class 1 was increased.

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
| What it does best | All three files agree, the contractor layout is met exactly, and the draw can be rerun from the recorded seed, random starts and live formulas. | The frame, sample sizes, draw and weights are all correct, agree across three files, and can be rerun from live formulas and recorded random starts. | The draw can be rerun exactly, with counts, weights and margins agreeing across all three files and formula checks built in. |
| What holds it back | The permit statement wrongly says industrial class 1 was raised along with class 2, a wording slip that needs correcting before signature. | The statement wrongly says industrial class 1 was raised along with class 2, a small wording error in a document the director will sign. | The permit statement wrongly says industrial class 1 was raised along with class 2, a small wording error in a signed document. |
| Why this grade | Every tricky rule was followed, the counts reconcile, and the one sector that misses its precision target is plainly reported. Only one sentence needs fixing. Most professionals would slip somewhere in the frame, reallocation or file layout. | All three files can be used as they stand. The sample fits the contractor's strict layout, the laundries shortfall is stated plainly with its figure, and the draw can be repeated. The only error is one harmless sentence. | Every tricky rule in the specification was followed, the contractor file meets the layout, and the one sector missing its target is stated plainly. Only one harmless wording slip was found; most professionals would leave more to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the frame from the raw extract: every step count matches (10,587 rows, 10,198, 8,675, 7,968 and 7,334 accounts, then 6,013, 5,917, 5,715, 5,573 and 5,283 sites), and so do all the removal breakdowns
- Recomputed sector, size class, annual use and lead account for all 5,283 sites: no differences from the Frame sheet
- Re-solved the Neyman allocation, including the IND-3 take-all and second pass: completes, sites issued and margins match in all 28 strata and overall (1,398 issued, 4.3%)
- Checked the 2021 means, standard deviations, issued and completed counts behind the allocation against the inputs: they match
- Reran the draw in Python with seed 20260714: all 14 random numbers and starts match, and the same 1,398 sites are selected
- Base weights add back to the frame in all 28 strata, and probability times weight equals 1 on every row
- Recalculated the workbook in LibreOffice: no value changed and every check cell shows OK
- Checked the contractor file against the layout: field order, lengths, text format, ID order, required fields, phones, language default, duplicates and confidential data are all correct, and every field matches the source
- Checked the message's figures (laundries at 24 responses gives 9.97%, unrounded gives 11.2%, 372 flagged Y, 75 with no phone, 20 with neither, 232 with blank language): all correct
- Sampling statement: two pages, readable, tables agree with the workbook; one sentence about industrial class 1 is wrong

Inspector 2:

- Rebuilt the frame from the raw extract: every step count matches (10,198 / 8,675 / 7,968 / 7,334 / 7,238 / 7,020 accounts; 6,013 / 5,917 / 5,715 / 5,573 / 5,283 sites), and all 28 stratum counts match
- Compared all 5,283 Frame rows with my own frame on stratum, use, lead account, name, address, contact and language: no differences
- Checked the allocation: Neyman completes, minimum of 10, yields, IND-3 issued in full and the second pass follow section 5; 1,398 issued is correct
- Checked the margins by sector and overall, including the LWV alternatives (11.2% unrounded, just under 10% with 24 class 3 completes): all correct
- Ran Python random with seed 20260714: it returns the 14 recorded random numbers, and redrawing gives the same 1,398 sites
- Summed the base weights: they add back to the frame count in all 28 strata
- Checked the Gulfstream file: field names, order, lengths, text format, ID order, required fields, CERT\_FLAG (372 Y), duplicates, and no formulas, filters or billing data. All pass, and every value matches the extract
- Recalculated the design workbook in LibreOffice: no value changed and all checks read OK
- Checked the sampling statement's tables against the workbook, and its length: figures agree and it is two pages
- Checked the statement's wording against the Allocation sheet: one sentence about industrial class 1 is wrong

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Frame reconciliation: 10,587 rows; 10,198 accounts (contact 1); 8,675 after rate class CM/IN/GV; 7,968 active; 7,334 after service type W/WS/IRR (6,013 premises); 5,917 sites with a W or WS account; 5,715 open by 6/30/2025; 5,573 after dropping sector OUT; 5,283 sites in the final frame with use of 12 kgal or more.
   - The work **agrees**
2. Frame sites by size class 1/2/3/4: LOD 92/114/171/37 (414); FDS 610/646/168/2 (1,426); OFF 1,673/550/213/9 (2,445); IND 236/127/97/14 (474); INS 84/131/96/11 (322); HLT 19/31/44/13 (107); LWV 13/37/42/3 (95).
   - The work **agrees**
3. HLT (107) and LWV (95) have fewer than 150 sites, so they are complete enumerations, all 202 sites issued at weight 1. All 89 class 4 sites across the seven sectors are certainty.
   - The work **agrees**
4. Planned completes for classes 1/2/3 (Neyman with fpc, z = 1.96, 10 percent of sector total, rounded up, minimum 10): LOD 10/10/57; FDS 24/73/69; OFF 23/45/78; INS 10/16/54; IND 10/17/50 after recalculation.
   - The work **agrees**
5. IND class 3 first needs 56 completes, or 107 sites at a 52.5 percent yield, but has 97. All 97 are issued for 50 completes, and IND classes 1 and 2 are recalculated to 10 (minimum; 6.85 calculated) and 17.
   - The work **agrees**
6. Sites issued by class 1/2/3/4: LOD 20/19/103/37 (179); FDS 61/166/148/2 (377); OFF 60/101/158/9 (328); IND 23/34/97/14 (168); INS 19/28/86/11 (144); HLT 107; LWV 95. Total 1,398, inside the 1,500 contract limit.
   - The work **agrees**
7. Expected 95 percent margins on sector total PCI use, using rounded completes: LOD 9.7%, FDS 9.9%, OFF 9.9%, IND 9.9%, INS 9.6%, HLT about 6.2%, LWV about 11.2% (misses 10 percent even with every site issued); all sectors combined about 4.3%.
   - The work **differs, and the work is right**: Lodging is 9.649%, so 9.6. Hospitals 6.4 and laundries 11.5 use completes rounded down, as disclosed; 6.2 and 11.2 are unrounded.
8. Base weights (frame sites over issued) are 4.600/6.000/1.660 for LOD 1-3, 10.000/3.892/1.135 for FDS, 27.883/5.446/1.348 for OFF, 10.261/3.735/1.000 for IND, 4.421/4.679/1.116 for INS, and 1 elsewhere. They sum to 5,283. Individual sites drawn depend on the software's random generator.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/8964-draw-the-2026-commercial-water-survey-sample/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/8964-draw-the-2026-woodland-owner-survey-sample/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
