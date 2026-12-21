# Draw the 2026 commercial water survey sample

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 8964 of [Statisticians](../../../jobs/15-computing-and-math/15-2041.00-statisticians/README.md)

> **O\*NET task:** Apply sampling techniques, or use complete enumeration bases to determine and define groups to be surveyed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-2041.00-statisticians/8964-everyday-draw-the-2026-commercial-water-survey-sample/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Build a list of eligible business sites from billing records, work out how many to survey in each group, draw the sample and document it. |
|:---|:---|
| Employer (invented) | Biscayne Regional Water & Sewer Authority, Miami, FL |
| To hand over | Contractor sample file and design workbook (Excel), with a two-page sampling statement (Word) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 19) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [BRWSA\_CII2026\_design\_workbook.xlsx](output/BRWSA_CII2026_design_workbook.xlsx) · Excel workbook, 745 KB
- [BRWSA\_CII2026\_sampling\_statement.docx](output/BRWSA_CII2026_sampling_statement.docx) · Word document, 41 KB
- [GFR\_26-118\_SAMPLE\_v1.xlsx](output/GFR_26-118_SAMPLE_v1.xlsx) · Excel workbook, 126 KB

BRWSA\_CII2026\_sampling\_statement.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BRWSA_CII2026_sampling_statement.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BRWSA_CII2026_sampling_statement.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Malia,
>
> The sample file, design workbook and sampling statement are done. The frame is 5,283 sites and we issue 1,398, which is 102 under the contract limit of 1,500. The counts agree across all three files, and the weights add back to the frame in all 28 strata.
>
> **One sector misses 10 percent.** Laundries and vehicle wash is expected at ±11.5 percent. All 95 of its sites are already issued, so the unused 102 cannot help; only better response can. If 24 of its 42 class 3 sites complete, rather than the 21 expected at the 2021 rate, it comes just inside 10 percent. The statement says this in its opening paragraph and again under Table 3.
>
> | Sector | Frame | Issued | Expected margin |
> |---|---|---|---|
> | Lodging | 414 | 179 | ±9.6% |
> | Food service | 1,426 | 377 | ±9.9% |
> | Office, retail and other commercial | 2,445 | 328 | ±9.9% |
> | Industrial, wholesale and warehousing | 474 | 168 | ±9.9% |
> | Schools, worship and public institutions | 322 | 144 | ±9.6% |
> | Hospitals and residential care | 107 | 107 | ±6.4% |
> | **Laundries and vehicle wash** | **95** | **95** | **±11.5%** |
> | All sectors | 5,283 | 1,398 | ±4.3% |
>
> These margins assume 2021 variability and response, and every class 4 site responding. Four sectors have almost no slack, so a small drop in response would push them over 10 percent.
>
> **Points to check**
> - **IND-3 is issued in full.** It needed 107 sites and has 97, so I issued all of them and recalculated IND-1 and IND-2. Gulfstream's layout makes those sites CERT_FLAG Y, with eight call attempts. In all, 372 sites are flagged Y.
> - **Changes of hands.** Step 6 removes 202 sites with no current water account opened by June 30, 2025. At least 16 have a closed account at the same premise, so they look like existing premises with a new customer. I followed the specification as written.
> - **Missing contacts.** In the sample file, 79 sites have no phone and 279 have no contact name. The layout allows blanks.
> - **My choices where the specification is silent.** Ties in the draw order are broken by PREM_ID. Within a stratum and ZIP, SAMPLE_IDs follow site name, so they reveal nothing about water use.
>
> **Rerunning the draw.** The seed, software versions, random starts and a short Python script are on the Allocation sheet. I ran that script from the finished workbook and it returned the same 1,398 sites. The Frame sheet also repeats the selection with worksheet formulas.
>
> The workbook holds premise and account numbers, so it should stay internal. The statement is two pages, with Ronald's signature and date lines left blank.
>
> Files are in output/:
> - GFR_26-118_SAMPLE_v1.xlsx
> - BRWSA_CII2026_design_workbook.xlsx
> - BRWSA_CII2026_sampling_statement.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the site list from the billing data and reran the draw; both matched exactly. Counts agree across all three files, the contractor's layout is followed, and the statement plainly reports the one sector missing its target.
- **Nothing** (counts). Rebuilding the list and rerunning the draw gave the same 1,398 sites. Counts agree across all three files, the contractor's layout is met, and the two-page statement plainly says which sector misses 10 percent.
- **Nothing**. Rebuilding the site list and rerunning the draw gave the same 5,283 sites and 1,398 selections. The contractor file fits its layout, all three files agree, and the statement plainly reports the one sector that misses.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The three files agree with each other and with the billing records, and the sample can be redrawn exactly from the workbook. The statement says plainly that laundries and vehicle wash will miss the 10 percent target, at 11.5 percent. No mistakes were found.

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
| What it does best | The sample is correct, all three files agree, and the workbook holds live formulas plus code to repeat the draw exactly. | Counts, weights and margins agree across all three files, and the draw can be repeated from the workbook by code or by worksheet formula. | Frame, sample size, draw and weights follow the specification exactly, agree across all three files, and can be rerun from the workbook. |
| What holds it back | The Allocation sheet is very wide and dense, so a reviewer must work to follow it. | The Allocation sheet is very wide and dense, with 35 columns, so a reviewer must work to follow it. | The Allocation sheet is very wide and dense, so a reviewer must work to follow it. |
| Why this grade | The contractor file fits the required layout, counts and weights reconcile everywhere, and the draw can be repeated. The two-page statement says plainly that laundries will miss the target, at 11.5 percent. Most professionals would leave some slip. | It follows the specification exactly, including the awkward recalculation for industrial sites. The contractor file meets every layout rule. The two-page statement says plainly that laundries will miss the target, at 11.5 percent. Few professionals would deliver this so cleanly. | Counts match the billing data where I rebuilt them, the contractor file meets the layout rules, and the two-page statement plainly says which sector misses the 10 percent target and why. Most professionals would leave a slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the frame from the billing extract in the section 3 order: every row, account and site count matches the Reconciliation sheet and Table 1 (10,587 rows; 10,198; 8,675; 7,968; 7,334 accounts; 6,013; 5,917; 5,715; 5,573; 5,283 sites)
- Compared all 5,283 Frame rows with my own build: no differences in stratum, annual use, lead account, district, ZIP, name, address, NAICS or account count
- Checked the Reconciliation notes (3 net credits, 927 kgal, 138 and 4 OUT sites, 16 sites with closed accounts, 5,103 and 180 by sector source, no lead ties): all correct
- Compared the 2021 inputs in Allocation with the results file: all 28 strata match
- Recalculated the Neyman allocation with fpc, minimum of 10, yield inflation and the IND-3 cap with recalculation: all completes and issued counts match, 1,398 issued against a ceiling of 1,500
- Recalculated expected margins: LOD 9.6, FDS 9.9, OFF 9.9, IND 9.9, INS 9.6, HLT 6.4, LWV 11.5, overall 4.3 percent; all match the statement
- Tested the claim that 24 class 3 completes would bring laundries inside 10 percent: 23 gives 10.4 percent and 24 gives 9.97 percent, so it holds
- Reran the draw with seed 20260714 in NumPy 2.5.3, both with my own code and with the code printed in the workbook: the same 1,398 sites and the same random starts
- Recalculated the workbook in LibreOffice: no value changed, and all agreement checks show OK
- Base weights add back to the frame count in all 28 strata, 5,283 in total
- Contractor file against the layout: file and sheet name, field names and order, lengths, text format, ID sequence and sort order, CERT\_FLAG, ten-digit phones, leading-zero ZIPs and blank language sent as E all pass
- Contractor file has no blank required fields, suspected duplicates, formulas, filters or fills, and no account, premise or use data
- Contractor file contents against the lead account in the extract: no differences in any field over 1,398 rows
- Sampling statement: two pages, all topics in section 8 covered, the missed laundries target stated plainly with its figure, tables readable and in agreement with the workbook

Inspector 2:

- Rebuilt the frame from the raw extract in spec order: 10,198 / 8,675 / 7,968 / 7,334 accounts, then 6,013 / 5,917 / 5,715 / 5,573 / 5,283 sites. All match the workbook and statement.
- Compared all 5,283 Frame rows with my own frame on stratum, annual use, lead account, name, address, district and sequence number: no differences.
- Checked the side counts in the Reconciliation notes (rate class, status and service type splits, 138/4 OUT, 5,103/180 NAICS, 16 premises with a closed account, 3 net credits, 927 kgal): all correct.
- Recalculated the Neyman allocation with fpc, the minimum of 10, yields, and the IND-3 take-all with recalculation: 1,398 issued and 729 completes, matching in every stratum.
- Recalculated the margins: LOD 9.6, FDS 9.9, OFF 9.9, IND 9.9, INS 9.6, HLT 6.4, LWV 11.5, overall 4.3 percent. All match the statement.
- Tested the statement's claim that 24 LWV class 3 completes would bring the sector inside 10 percent: 23 gives 10.44 and 24 gives 9.97, so it is right.
- Reran the draw independently with seed 20260714 in NumPy 2.5.3: same random numbers, same starts and the same 1,398 sites.
- Ran the Python code printed in the Allocation sheet against the workbook: it reports the same set as Selected.
- Recalculated the whole workbook in LibreOffice: no cell changed, no error values, all agreement checks OK.
- Checked weights and probabilities for every selected site: correct, and they sum to the frame count in all 28 strata.
- Checked the contractor file's sheet name, field names and order, text format, lengths, required fields, ID sequence, sort order and CERT\_FLAG: all meet the layout.
- Compared every contractor field with the lead account record (name, address, contact, phone, mailing address, language default E): no mismatches.
- Looked in the contractor file for suspected duplicates and for account, premise or water-use data: none found.
- Checked the statement's table totals, its two-page length and its page images: totals add up, the text is legible, and all topics required by section 8 are covered.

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
   - The work **differs, and the work is right**: Whole completes rounded down, per the specification, give HLT 6.4% and LWV 11.5%; LOD is 9.649%, so 9.6%.
8. Base weights (frame sites over issued) are 4.600/6.000/1.660 for LOD 1-3, 10.000/3.892/1.135 for FDS, 27.883/5.446/1.348 for OFF, 10.261/3.735/1.000 for IND, 4.421/4.679/1.116 for INS, and 1 elsewhere. They sum to 5,283. Individual sites drawn depend on the software's random generator.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
