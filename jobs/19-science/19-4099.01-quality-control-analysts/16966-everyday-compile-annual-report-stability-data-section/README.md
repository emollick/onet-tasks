# Compile annual report stability data section

[All jobs](../../../README.md) › [Science](../../README.md) › [Quality Control Analysts](../README.md) › everyday assignment for O\*NET task 16966

> **O\*NET task:** Supply quality control data necessary for regulatory submissions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the complete stability data section of a generic hormone patch's FDA annual report from lab results, lot records and investigation summaries. |
|:---|:---|
| Employer (invented) | Sabal Ridge Transdermals, Inc., Miami, FL |
| To hand over | Word document (CTD section 3.2.P.8.3, ready to submit) |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Leilani,
>
> I move to Method Validation on Monday, so the stability section for ANDA 207318 Annual Report No. 11 (Estradiol Transdermal System) is now yours. I have not started the document. Agnieszka West in Regulatory Affairs needs it by Friday, 18 September 2026.
>
> Hand over one file: the complete 3.2.P.8.3 section in Word, named 32p83-stability-data-ar11.docx. It goes into the submission, so it must read as finished text and not as a working draft.
>
> In the folder:
>
> - Agnieszka's email of 8 September. Her format and content points are requirements.
> - The Annual Report No. 10 section as filed. Follow its layout, with her changes.
> - The LIMS export of 9 September, with every replicate. Take all values from here.
> - The stability register, for lot details and pull status.
> - SPEC-TDS-0417 Rev 07 and protocol PRT-STB-0417 Rev 05. Section 6 of the protocol has the reporting rules.
> - Reggie Ramirez's summaries of the three lab investigations closed in the period.
>
> Be exact about these:
>
> - The cutoff is LIMS approval on or before 13 August 2026. Do not go by pull date or test date.
> - Build every table from the initial time point, with data for all the lots the protocol says to report.
> - Calculate means from the individual units in LIMS, then round. Do not round first.
> - Each limit shown must be the one that applied to that pull.
> - The footnotes under each table must be true for that table. Last year's line "All results met the acceptance criteria" does not fit every lot this year.
> - Check every number against LIMS before you send it. Brian Clark audits the section cell by cell the following week.
>
> Do not put internal remarks in the document. If you need to tell Agnieszka something, put it in your message to her.
>
> Jason Chapman  
> QC Stability

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-09-08\_West\_AR11\_stability\_section.eml](inputs/2026-09-08_West_AR11_stability_section.eml) · email, 2 KB
- [32p83-stability-data-ar10.docx](inputs/32p83-stability-data-ar10.docx) · Word document, 48 KB
- [LIMS\_STB-RES-04\_EstradiolTDS\_09Sep2026.xlsx](inputs/LIMS_STB-RES-04_EstradiolTDS_09Sep2026.xlsx) · Excel workbook, 193 KB
- [LIR\_Summaries\_Stability\_AR11\_Period.pdf](inputs/LIR_Summaries_Stability_AR11_Period.pdf) · PDF, 45 KB
- [PRT-STB-0417\_Rev05\_Stability\_Protocol.pdf](inputs/PRT-STB-0417_Rev05_Stability_Protocol.pdf) · PDF, 44 KB
- [SPEC-TDS-0417\_Rev07.pdf](inputs/SPEC-TDS-0417_Rev07.pdf) · PDF, 44 KB
- [Stability\_Register\_EstradiolTDS.xlsx](inputs/Stability_Register_EstradiolTDS.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [32p83-stability-data-ar11.docx](output/32p83-stability-data-ar11.docx) · Word document, 52 KB

32p83-stability-data-ar11.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="32p83-stability-data-ar11.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="32p83-stability-data-ar11.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> The finished 3.2.P.8.3 section for Annual Report No. 11 is ready: 15 pages, with 10 lots in 11 data tables. I compared all 1,015 data-table entries (results, pull dates and spec revisions) with the 9 September LIMS export and found no differences. I also checked the Table 1 lot details against the stability register. As a check on rounding, I recalculated the No. 10 values for the lots still in this export, and they match what was filed.
>
> **Please check before filing**
> 1. **FAR-2025-03 (Lot SR230829, liner removal, 66 g/in):** Section 5.1 follows the LIR-25-061 summary, including cause, the two other lots and the CAPA. I did not have the Field Alert itself, so please compare the two.
> 2. **Conclusion:** It states the confirmed OOS, then says the data support the 24-month shelf life. That rests on the cause being limited to one liner lot, NF7-2304, which no other stability lot used. Please confirm that you and QA agree with this wording.
>
> **Scope**
> - **Included:** the 9-month results for SR240902, approved 15-Aug-2025, which No. 10 listed as pending.
> - **Left out:** SR230518. Its last results were approved 06-Aug-2025 and were reported in No. 10.
> - **Pending:** the 9-month results for SR250903 and SR250922. Both are now approved in LIMS, but after the cutoff.
> - **Pulled after the period closed:** SR251002 at 9 months, SR240711 at 24 months, and the new lot SR260713. I listed these separately in 5.2. You can delete that paragraph if you want only the pending results.
>
> **Differences from No. 10**
> - Each data table has an added row showing the specification revision for each pull. Where both revisions apply, the total degradation limits are shown by time point.
> - Probe tack appears only in tables with Rev 07 pulls.
> - SR250819 drug release at 6 months went to Level L2 and passed. It is reported with n = 12 and is not an OOS.
>
> **Not in the section**
> - **LIR-26-033:** an HPLC power loss on SR250903 at 6 months. No result was generated, and there was no OOS or retest. Brian may ask about it, since it is in Reggie's summaries.
> - **2026 annual lot for 0.1 mg/day:** it is not on study yet. The register plans it for November 2026, and the commitment to place one lot of each strength each year depends on it.
>
> I checked the layout in LibreOffice, not Word, so please look over the page breaks before you make the PDF.
>
> The file is `output/32p83-stability-data-ar11.docx`.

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

- **Nothing**. Every entry in the eleven data tables matches the laboratory records when recalculated. The right lots, cutoff date and limits are used, the failed result is described as investigated, and the requested format is followed.
- **Nothing** (counts). Every figure in the results tables matches the lab system, the cutoff and limits are applied correctly, and the failed and retested results are described as investigated. Format requests are met, so it can go to Regulatory Affairs.
- **Nothing**. Every figure in the lot data tables matches the laboratory records. The right lots, cutoff date and limits are used, the failed and repeated tests are reported accurately, and the requested layout is followed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The section is complete and accurate: recalculated table values match the laboratory records, and the right lots, cutoff and limits are used. The one confirmed failure is reported plainly and carried into the conclusion. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | Every assay, impurity, drug release and adhesion value I recalculated from the raw lab export matched, with the correct limit shown for each pull. | All 574 numeric table cells I recalculated from the lab export matched, with the right cutoff, limits and footnotes for each lot. | All 525 numeric table cells I recalculated from the LIMS replicates match, with the correct cutoff, specification revision and footnotes for each lot. |
| What holds it back | The discussion runs as dense paragraphs under plain-text subheadings, so individual events take some effort to find. | The discussion runs long and dense, repeating more investigation detail than the filing strictly needs, in unbroken paragraphs without sub-headings. | The discussion runs long, retelling nearly all of the investigation report in dense paragraphs where a tighter account would do. |
| Why this grade | It reports the right lots, respects the cutoff, handles the failed, invalidated and second-stage results correctly, and has true footnotes. About 550 recalculated values matched the lab data, where most professionals would slip somewhere. | Every recalculated figure matched the lab records. Late results were kept out, the failed and retested results were handled by the rules, and every requested change was made. Most professionals would slip somewhere across this many cells. | Every figure I rechecked matched the lab records, late results were kept out, the one failure and one retest are handled by the rules, and the document is ready to file. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every table figure matches the laboratory system export. The right lots and cutoff were used, limits fit each sample date, the failed result is reported as investigated, and the format follows the instructions.
- **Nothing** (counts). Every table figure matched the lab system when recalculated. The right batches and limits are shown, the failed result is reported as the investigation describes it, and the format follows the instructions. It can go forward as it stands.
- **Nothing**. All 1,015 table entries match the lab database on recalculation. The right lots, cutoff date and limits are used, the failed result is reported as investigated, and the layout follows Regulatory's instructions.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The section is complete and ready to file: every table entry matches the laboratory records, the right lots and limits are used, and the one failed result is reported plainly with its investigation and filing dates. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every mean and range I recalculated from the lab export matched, with the right lots, cutoff, limits and footnotes in each table. | Every assay, degradation, drug release and adhesion value I recalculated from the lab export matched, with the right lots, cutoff and limit shown for each pull. | The main test results, pull dates and limits I recalculated from the lab export matched, with the right lots, cutoff and specification revision applied throughout. |
| What holds it back | It adds an unrequested paragraph on samples pulled after the period closed, and the Word page breaks were not checked in Word itself. | The pending-results section adds a paragraph on samples pulled after the period closed, which the regulatory lead did not ask for and may delete. | Section 5.2 adds a paragraph on samples pulled after the period closed, which last year's format did not have and the regulator does not need. |
| Why this grade | The section can be filed nearly as it stands. The figures match the lab records, the failed result is reported faithfully, and the conclusion is true for this year. Most professionals would slip somewhere in so many table entries. | About 500 recalculated values showed no errors. The failed result, the invalidated test and the specification change are all handled correctly, and the message flags what needs checking. Most professionals would slip somewhere in this much data. | The recalculated table figures match the lab records, the failed result and the retest are reported correctly, and the footnotes and conclusion are true for this year. Most professionals would slip somewhere across roughly a thousand entries. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 11 data tables from LIMS replicates (approved on or before 13-Aug-2026, reportable statuses only) and compared 1,015 cells: no value differences; the only 5 mismatches were the correct footnote asterisks
- Lot selection by approval date: 10 lots in 11 tables is correct; SR230518 and SR260713 rightly left out; SR240902 9 M rightly included; SR250903 and SR250922 9 M rightly pending
- Table 1 against the stability register (strength, batch size, manufacture date, study, start, liner supplier): all 11 rows match
- Table 2 criteria, effective dates and lists of covered samples against SPEC-TDS-0417 Rev 07 and the LIMS Spec Rev field: match
- Limits by pull (total degradation products 2.0/1.5%, probe tack NR or NLT 200 g): correct for every time point
- All reportable results against criteria: only SR230829 24 M liner removal fails; only SR250819 6 M needed L2 and it passes with n = 12; the footnote pass statements are true for each table
- Section 5.1 against the LIR summaries (results, means, dates, FAR number and filing dates, cause, other lots, CAPA, 97.4/97.2% retest): all match
- Pending and post-period statements in 5.2, and the conclusion, against the register and LIMS: true
- Format: letter, landscape, Times New Roman, table text 9 pt, header rows repeat, each data table on its own page, no tracked changes, comments or highlighting
- Message claims: 15 pages, 1,015 entries, and Annual Report No. 10 values reproducing from LIMS (570 cells, 0 differences) all confirmed
- Page images viewed (1, 2, 4, 6, 8, 12, 14): no clipping or overlap

Inspector 2:

- Recalculated all 1,015 entries in Tables 3-13 from the LIMS replicates, averaging unrounded values and rounding half up, with the 13-Aug-2026 approval cutoff applied: 0 differences, and the count matches the message's claim.
- Lot selection by LIMS approval date: the 10 lots shown are correct. SR240902 9 M (approved 15-Aug-2025) is in. SR230518 (last approved 06-Aug-2025), SR260713, and the 9 M results for SR250903 and SR250922 are correctly out of the tables.
- Table 1 checked field by field against the stability register, including liner supplier and both SR251002 conditions: all match.
- Table 2 and the lists of samples covered by Rev 06 and Rev 07 checked against SPEC-TDS-0417 and the pull dates: correct. The total degradation and probe tack limits shown in each table match the revision in force at each pull.
- Total degradation products checked against the sum of the unrounded components, and largest unspecified (RRT) checked against both peaks: all correct.
- SR250819 6 M drug release: n = 12, 38.9% at 4 h was in the first six units, and the result meets USP &lt;724> Level L2. The table, footnote and discussion are right.
- SR230829 OOS and SR240806 invalidated assay compared with the LIR summaries (values, dates, FAR number and filing dates, liner lot, CAPA): all facts agree. Investigational and invalidated results are not tabulated.
- Footnotes checked table by table (OOS, retest, L2, shared initial, NT/NR, and the acceptance statement): true for each table.
- Pending results in 5.2 and the conclusion checked against LIMS and the register: dates and statements are correct.
- Message claim that the No. 10 values were recalculated: repeated for the lots in the export, 570 entries, 0 differences.
- Format: letter landscape, Times New Roman, 9 pt table text, repeating header rows, one data table per page, no comments, highlighting or tracked changes. It renders to 15 pages with nothing clipped or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ten lots are reported: SR230724, SR230829, SR240711, SR240806, SR240902, SR250819, SR250903, SR250922, SR251002 and SR260427. They need 11 data tables because SR251002 has both 25/60 and 40/75 (its single time zero serves both). SR230518 is out (last approval 06-Aug-2025, completed in AR No. 10) and SR260713 is out (first approval 08-Sep-2026).
   - The work **agrees**
2. Last time points tabulated by LIMS approval on or before 13-Aug-2026: SR230724 and SR230829 24 M; SR240711, SR240806 and SR240902 18 M; SR250819 9 M (approved 31-Jul-2026); SR250903, SR250922 and SR251002 6 M; SR260427 initial. The 9 M results for SR250903 (approved 19-Aug-2026) and SR250922 (03-Sep-2026) are stated as pending and their values are not shown.
   - The work **agrees**
3. Confirmed OOS: SR230829 at 24 M, release liner removal mean 66 g/in (range 61–71, n = 5) against NMT 60. LIR-25-061; FAR-2025-03, initial 04-Nov-2025 and final 19-Dec-2025. The ten investigational results (mean 65) are neither tabulated nor averaged in. It is the only confirmed OOS.
   - The work **agrees**
4. SR240806 at 18 M: assay is tabulated as 97.2% LC (retest 97.24). The original 87.71 was invalidated under LIR-26-021 (pipette P-118) and is covered by a footnote and the discussion, not the table.
   - The work **agrees**
5. SR250819 at 6 M: drug release went to USP &lt;724> L2 because one 4 h unit was 38.9%. All 12 units are reported: 4 h 30 (26–39), 24 h 60 (55–63), 96 h 88 (85–92). L2 is met (all units within 15.2–40.8% at 4 h), so it is a pass and not an OOS.
   - The work **agrees**
6. Total degradation products limit is NMT 2.0% (Rev 06) for pulls before 02-Feb-2026 and NMT 1.5% (Rev 07) from that date. Probe tack is reported only for Rev 07 pulls and marked NR earlier, e.g. 18 M means 294, 289 and 306 g for SR240711, SR240806 and SR240902. Pouch integrity and microbial limits are NT where the protocol does not schedule them.
   - The work **agrees**
7. S-009 commitment lot SR251002 (Kestrel KR-40 liner) met all criteria at both conditions through 6 M. At 40/75, 6 M: assay 98.3% LC, total degradation products 0.7%, liner removal 24 g/in (22–25), tack 321 g. At 25/60, 6 M: assay 100.0%, total 0.3%, liner removal 25 g/in (21–27).
   - The work **agrees**
8. The conclusion may support the 24-month shelf life but must state the exception: all reportable results met criteria except the SR230829 24 M liner removal result, traced to low silicone coat weight on liner lot NF7-2304, which no other stability lot used.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
