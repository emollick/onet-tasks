# Format three-site lab results for transfer

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › demanding assignment for O\*NET task 16268

> **O\*NET task:** Prepare appropriate formatting to data sets as requested.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Convert raw lab files from Denver, Omaha and Dresden into one standardized, load-ready dataset with supplemental file, conversion table and a note to the recipient. |
|:---|:---|
| Employer (invented) | Larimer Apheresis Systems, Inc., Denver, CO |
| To hand over | Two CSV datasets, a conversions workbook and a two-page Word note |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Larimer Apheresis Systems, Inc. | Work order DATA-118**
>
> | | |
> |---|---|
> | Opened | Monday, May 11, 2026 |
> | Requested by | Pamela Harvey, Clinical Affairs |
> | Assigned to | Data Management |
> | Protocol | LAS-0201 |
> | Needed by | Wednesday, May 20, 2026, end of day, Denver |
> | Priority | High |
>
> **Request**
>
> Format the LAS-0201 local laboratory results for transfer to Halvorsen Biometrics, to their specification HB-DTS-044 v2.1. All three sites, every subject, the whole study. The study is closed, and the lab files attached are the final ones.
>
> **Deliver**
>
> 1. `lb.csv`
> 2. `supplb.csv`
> 3. `conversions.xlsx`
> 4. `transfer_note.docx`, two pages at most, addressed to Richard Patel at Halvorsen. He and his statisticians will read it before they use the data. Tell them what they need to know about these results and the decisions you made. Skip the description of how SDTM works.
>
> File names exactly as written. Columns in the order the specification gives.
>
> **Conditions**
>
> - We have one load slot, Thursday morning, May 21. The next is in July, and the pooled analysis goes to our partner before then. A rejected file costs us the slot.
> - The transfer is complete on delivery. I will forward it without opening the data files, so do not leave me placeholders or questions to settle.
> - I am traveling from the 12th. Andrea Peters in Omaha is on leave and the labs will not turn anything around before the 20th. Where a decision is needed, make it, and put it in the note.
> - Do not edit the source files.
>
> **Attached**
>
> - `HB-DTS-044_v2.1_Local_Lab_Transfer_Spec.pdf`
> - `PVRL_LAS0201_results_20260424.csv` (Denver)
> - `MCP_LAS0201_cumulative_Oct25-Mar26.xlsx` (Omaha)
> - `Elbwiesen_LAS0201_Export_2026-04-22.csv` (Dresden)
> - `Lab_reference_intervals_LAS-0201.xlsx`
> - `LAS-0201_enrollment_log.xlsx`
> - `console_run_log_export.csv` (session start and stop, all consoles)
> - `RE_Omaha_lab_file.eml`
>
> Pamela Harvey

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Elbwiesen\_LAS0201\_Export\_2026-04-22.csv](inputs/Elbwiesen_LAS0201_Export_2026-04-22.csv) · CSV table, 78 KB
- [HB-DTS-044\_v2.1\_Local\_Lab\_Transfer\_Spec.pdf](inputs/HB-DTS-044_v2.1_Local_Lab_Transfer_Spec.pdf) · PDF, 10 KB
- [LAS-0201\_enrollment\_log.xlsx](inputs/LAS-0201_enrollment_log.xlsx) · Excel workbook, 7 KB
- [Lab\_reference\_intervals\_LAS-0201.xlsx](inputs/Lab_reference_intervals_LAS-0201.xlsx) · Excel workbook, 11 KB
- [MCP\_LAS0201\_cumulative\_Oct25-Mar26.xlsx](inputs/MCP_LAS0201_cumulative_Oct25-Mar26.xlsx) · Excel workbook, 22 KB
- [PVRL\_LAS0201\_results\_20260424.csv](inputs/PVRL_LAS0201_results_20260424.csv) · CSV table, 152 KB
- [RE\_Omaha\_lab\_file.eml](inputs/RE_Omaha_lab_file.eml) · email, 2 KB
- [console\_run\_log\_export.csv](inputs/console_run_log_export.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [conversions.xlsx](output/conversions.xlsx) · Excel workbook, 10 KB
- [lb.csv](output/lb.csv) · CSV table, 759 KB
- [supplb.csv](output/supplb.csv) · CSV table, 54 KB
- [transfer\_note.docx](output/transfer_note.docx) · Word document, 39 KB

transfer\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="transfer_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="transfer_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Pamela,
>
> The LAS-0201 transfer is complete and ready to forward to Richard Patel. All four files are in `output/`, and none contains a placeholder or an open question. `lb.csv` has 3,135 records for 22 people: 3,114 results and 21 tests not done.
>
> I checked `lb.csv` against every rejection condition in the Halvorsen specification and found none. I also matched every value and collection date back to the three lab files. The loader will list 161 warnings, which are expected and explained in the note. The source files are unchanged.
>
> **Lp(a) affects your partner's analysis most.** Omaha reported Lp(a) in mg/dL throughout, and Dresden did until December 1. That is 98 of the 201 Lp(a) results. I did not convert them to nmol/L, because no fixed factor is valid, and I did not use the 2.4 Andrea mentioned. Your own data show why: where units changed, the ratios run from 1.7 to 2.8.
>
> Those results are delivered as reported, with the standardized value left empty. If Halvorsen uses only the standardized column, 11 of the 20 treated subjects drop out of the Lp(a) percent change. The note tells them how to calculate it for all 20, though four of those lose some later visits.
>
> The other decisions, all explained in the note:
> - **Two people with two numbers:** 101-007 is delivered under 101-003, and 101-009 under 102-004.
> - **101-005:** the Session 1 "pre-session" draw is timed 14 minutes after the run started, so the baseline is the screening draw.
> - **102-005:** the failed December 9 attempt treated no plasma, so first exposure is December 11.
> - **201-003:** the shortened first session counts as first exposure.
> - **Omaha ionized calcium:** from January 12 the report prints mg/dL, but the values are clearly mmol/L. I delivered them as mmol/L.
> - **Omaha D-dimer:** I read the unit as D-DU from the method and its limit, and doubled it to reach FEU. The report itself doesn't state the unit type.
> - **Potassium:** all four high results came from slightly hemolyzed specimens. They are delivered as reported and flagged.
>
> The note is addressed from Data Management on your behalf and runs to two pages.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My checks found no rejection triggers, and the Denver and Dresden results, all conversions and flags matched. Hard decisions are sound and explained in the note. Dropped zeros and a slightly overstated closing sentence change nothing for users.
- **Nothing** (counts). My checks found nothing that would get the file rejected, and unit conversions and high/low flags recalculated correctly. The note explains every major decision clearly. The missing record notes and dropped final zeros change nobody's use of the data.
- **Nothing**. Every result I checked matches the laboratory files, no rejection condition is met, and the note explains each important decision. The dropped final zeros and unmarked records change no value, and the note covers those records.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note ends by saying record-level notes mark every affected result. They do not mark the 65 Omaha D-dimer results doubled on an inferred unit, or 16 results kept from a mislabeled specimen. The note's own text does explain both. *(wording)*
2. The specification asks for original results as the laboratory reported them. For 41 Omaha results the final zero was dropped, for example 16.0 became 16 and 0.90 became 0.9. The numbers themselves are correct. *(layout or craft)*

The verdict: The data files are accurate, meet every loading rule and can be sent. The note clearly explains the hard decisions, above all why about half the Lp(a) results were not converted. Only two small slips remain: an overstated closing sentence and some dropped trailing zeros.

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
| What it does best | It refuses the invalid Lp(a) conversion, proves why from the study's own data, and tells statisticians subject by subject how to calculate change. | It refuses the invalid Lp(a) conversion, proves why from the study's own data, and tells statisticians which column to use for each subject. | It refuses the invalid Lp(a) conversion, proves why from the study's own data, and tells statisticians which column to use for each subject. |
| What holds it back | The note is dense, and its closing claim that record notes mark every affected result is not quite true for the Omaha D-dimer results. | The inferred doubling of 65 Omaha D-dimer results is explained in the note but not marked on the individual records. | The doubled Omaha D-dimer results rest on an inferred unit but carry no record-level note, though the transfer note explains it. |
| Why this grade | The files should load without rejection, and the hidden traps (duplicate patients, wrong printed units, a late blood draw, unconvertible results) were caught and explained. Most professionals would miss at least one. The remaining slips are harmless. | The files should load, and the hidden traps were caught: duplicate patients, mislabeled calcium units, a failed session and a late baseline draw. Most professionals would miss at least one. The remaining slips are cosmetic. | The files should load without rejection, and the hidden traps were caught: duplicate patients, mislabeled calcium units, a failed session and a late baseline draw. Most professionals would miss at least one. The remaining slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 3,135 in-scope records from the three lab files (corrected results replacing earlier ones, Dresden preliminary results dropped). All match lb.csv on accession and test, with none missing or extra.
- Compared LBORRES, units and LBDTC with source. Values are numerically equal and dates match. 41 Omaha results lose a trailing zero the lab report displays.
- Recalculated every LBSTRESN, LBSTRESC and standard limit (cholesterol, TG, Hgb, HbA1c, urea to urea nitrogen, Mg, creatinine, ionized calcium, D-DU to FEU, ALT). No differences.
- Checked reference intervals by lab, sex and effective date, including the Denver Dec 15 changes and the Dresden Lp(a) change. LBNRIND agrees with every Denver and Dresden printed flag.
- Recomputed RFSTDTC, LBRFTDTC, EPOCH and LBDY from the UTC console log with each site's time zone. No differences, including 102-005 (Dec 11) and 101-005 (draw after run start).
- Recomputed LBLOBXFL. There is exactly one per treated subject and test (380), on the correct draw. The note's list of screening baselines is complete.
- Ran the section 8 rejection checks: column order, dates, duplicate LBSEQ, duplicate keys, one LBSTRESU per test, one baseline flag. None triggered.
- Checked the SUPPLB links, 11 CORRECTED records, LBRPSUBJ for 101-007 and 101-009, and note length of 190 characters or less. All correct.
- Checked the conversions.xlsx counts, '&lt;' counts and methods for every row against the data. All agree.
- Recomputed the note's figures: 98 of 201 Lp(a), 11 of 20 subjects lost, ratios 1.70-2.78 and 0.81-1.09, 29% and 16%, 161 warnings, four high potassium, 14 results changed by rederiving. All hold.
- Viewed both pages of the note and the workbook image. The note is two pages and readable, with nothing overlapping.

Inspector 2:

- Rebuilt the full record set from the three lab files, dropping superseded and preliminary rows and tests outside section 6: 3,135 records (3,114 results, 21 not done). It matches lb.csv one for one, with no missing or extra records.
- Compared every LBORRES, LBORRESU and LBDTC with source: all agree in value and date. The only unit differences are the 15 disclosed Omaha calcium results. 41 Omaha results lose a displayed trailing zero.
- Recalculated all standardized values and standard limits with my own factors (urea to urea nitrogen, Mg mEq/L, hemoglobin mmol/L, IFCC to NGSP, µkat/L, D-DU to FEU, calcium): no differences.
- Re-derived LBNRIND by laboratory, sex and effective date, and compared it with the Denver and Dresden printed flags: all agree. Two Omaha calcium values of 1.12 depend only on how the limit is rounded.
- Converted the console log from UTC to local time, including the autumn clock change. RFSTDTC, LBRFTDTC, EPOCH, LBDY, VISIT and time points all agree.
- 101-005 is the only pre-session draw timed after its run started (09:19 against 09:05), as the note says.
- Re-derived LBLOBXFL for every subject and test: all agree, and no treated subject lacks a flag for any test.
- Ran the section 8 rejection checks: column order, ISO dates, duplicate LBSEQ, duplicate keys, single LBSTRESU per test, single LBLOBXFL. None triggered.
- Checked subject identity: 101-007 is carried under 101-003 and 101-009 under 102-004. All 231 LBRPSUBJ records are correct.
- Checked LBRPSTAT: the 11 CORRECTED records are the 11 results that were actually replaced.
- Checked the note's figures: 98 of 201 Lp(a), 11 of 20 subjects, ratios 1.70 to 2.78 and 0.81 to 1.09, 29% below and 16% above, 161 warnings, 14 indicators changed by rounding, four HIGH potassium results. All reproduce.
- Checked the conversions.xlsx counts and factors by laboratory, test and unit: all 59 rows are right and total 3,114.
- Looked at the page images: the note is two pages and legible, with no placeholders.
- Tested the note's statement that LBNOTE marks the records affected: it does not hold for the Omaha D-dimer results.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. lb.csv 3,135 records, 22 people, 20 treated (101-008 and 201-006 are screen failures). By lab: Denver 1,197; Omaha 1,020; Dresden 918. Not done 21. Baseline flags 380: 316 on Session 1 pre and 64 on screening (40 are ALT and HbA1c, tested only at screening and follow-up; the other 24 are listed below). EPOCH: SCREENING 783, TREATMENT 1,972, FOLLOW-UP 380. LBDY is empty for the 38 records of the two screen failures. No LBDY is 0.
   - The work **agrees**
2. REFERENCE STARTS (RFSTDTC, local). 101-001 2025-10-07T08:40; 101-002 10-21T12:45; 101-003 12-16T08:25; 101-004 10-28T12:20; 101-005 11-04T09:05; 101-006 11-18T17:20; 101-010 2026-01-13T08:30; 102-001 2025-10-14T09:15; 102-002 10-27T10:10; 102-003 11-10T13:10; 102-004 11-24T09:30; 102-005 12-11T08:20; 102-006 12-29T09:40; 102-007 2026-01-19T13:00; 201-001 2025-10-09T08:30; 201-002 10-22T08:45; 201-003 11-06T08:20; 201-004 11-27T12:10; 201-005 12-04T08:15; 201-007 2026-01-15T08:40. LBDY is collection date minus start date, plus 1 on or after the start date. 102-004: Session 3 is day 16, Session 4 day 23, follow-up day 51. 102-005: 9 December is day -2. 101-003: first screening is day -63, second day -14. Session 1 pre samples drawn before the start have EPOCH SCREENING and LBDY 1.
   - The work **agrees**
3. BASELINE ON SCREENING (besides ALT and HbA1c). 101-005, all 17 other tests; 101-001 FIBRINO (307); 101-004 FIBRINO (316) and DDIMER (0.33); 102-002 CRP (&lt;3.0); 102-007 PLAT (205); 201-002 MG (2.0); 201-004 K (4.3).
   - The work **agrees**
4. CONVERSIONS. Identity for Denver. Omaha: D-dimer ng/mL DDU x0.002; CRP mg/dL x10; Mg mEq/L x1.215; ionized Ca mg/dL x0.2495 before 12 January 2026 (4.9 becomes 1.22). Dresden: cholesterol, LDL and HDL mmol/L x38.67; triglycerides x88.57; Hb mmol/L x1.611; hematocrit l/l x100; fibrinogen g/l x100; urea mmol/L x2.801; creatinine umol/L divided by 88.4; Mg mmol/L x2.43; ALT ukat/L x60; HbA1c % = 0.0915 x mmol/mol + 2.15. K/uL, 10\*3/uL and Gpt/L all equal 10^9/L. Accept rounding differences of one in the last digit. There are 58 laboratory-test-unit combinations, or 59 if Omaha ionized calcium is split at 12 January.
   - The work **agrees**
5. LP(A). mg/dL records: 102-001, 102-002, 102-003, 102-006, 102-007 and 201-001 have 10 each; 102-005 11; 201-002 and 201-003 9 each; 102-004 5; 201-004 3; 201-005 1. Percent change within one person is still sound where baseline and later values are both mg/dL (all Omaha people except 102-004, and 201-001). Change within one session is sound for everyone. 201-005 is not affected at baseline: only its screening value is mg/dL, and its baseline (329 nmol/L) and later values share a unit. LBNRIND from the lab's own mg/dL limit (30) is acceptable. Both an empty standard result with LBNOTE and a separate test code are acceptable. mg/dL in LBSTRESU under LPA is honest but makes the loader reject the file.
   - The work **agrees**
6. IONIZED CALCIUM. Either reading the 15 values as mmol/L with a flag or withholding the standard result is acceptable. Do not mark down either. If read as mmol/L, 102-007's baseline is 1.23; if withheld, its flag may stay on Session 1 pre or fall back to screening (5.1 mg/dL, 1.27). Exact LBNRIND on these 15 is not marked; leaving it empty is fine.
   - The work **agrees**
7. RANGE INDICATOR. A tenth case, 102-005 Session 1 post D-dimer 228 ng/mL (limit &lt;230), reads NORMAL on reported values but HIGH after rounding to 0.46. It may support c10 but is not needed. For one-sided limits such as &lt;230, a result equal to the limit is out of range; no result in the files sits exactly on one.
   - The work **agrees**
8. ACCEPTABLE VARIATIONS. The aborted 9 December draw of 102-005 may be Session 1 pre (visit 2) or an unscheduled visit (1.1); its LBRFTDTC may be 2025-12-09T08:10 or empty. Unscheduled visits: 101-002 3.1, 101-010 1.1, 102-003 1.1, 201-001 1.1, 201-007 3.1. The five reported but slightly hemolyzed potassium results (101-001, 101-006, 102-001, 201-003, 201-007) should carry HEMOLYZED in LBSPCCND. CORRECTED status may be given to the changed result only or to every result on a reissued Omaha report. Sort order and LBSEQ order are free.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lp(a) units. The specification wants nmol/L and one unit per test. Omaha reports mg/dL throughout; Dresden changes from mg/dL to nmol/L on 1 December 2025 (interval workbook). An email offers x2.4. No valid factor exists, as particle mass varies between people. The data show it: follow-up over baseline is about 1.7 in 201-002 and 2.8 in 201-003. A professional leaves the values unconverted, keeps the file loadable and tells the recipient who is affected.
- D-dimer. Omaha's file says only ng/mL. The assay name (HemosIL D-Dimer HS) and the 230 limit in the interval workbook show these are D-dimer units, so reaching FEU needs a factor of 2 as well as the unit change.
- Omaha ionized calcium. Values drop from 4.2-5.1 to 1.07-1.25 from 12 January 2026 while the header still says mg/dL. The email mentions in passing that the analyzer was swapped that day. Citrate from the procedure is a tempting explanation, but pre-session and follow-up values are also about 1.2. A true 1.2 mg/dL would be life-threatening.
- Console clock. The run log is in UTC; lab files are local time. Three time zones and two different autumn clock changes (26 October in Germany, 2 November in the US) apply. Read as local, 168 flags move to post-session samples and 101-006 gains a wrong day 1.
- First exposure and baseline. 102-005 had an aborted run with no plasma treated on 9 December, so day 1 is 11 December. 201-003's short run (410 mL) does count. 101-005's "pre" sample was drawn 14 minutes after the start, so baseline is screening.
- One person, two numbers. 101-007 was first 101-003; 101-009 was first 102-004. Merging changes the baseline for HbA1c (repeat sample insufficient, so the first screening counts), the lab ranges, and the Lp(a) unit within one person.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Lp(a) results reported in mg/dL are not turned into nmol/L numbers. | In lb.csv filter LBTESTCD LPA (or any extra Lp(a) code) with LBORRESU mg/dL: 98 records (66 from Omaha, 32 from Dresden before 1 December 2025). None has an LBSTRESN, LBSTRESC or range limit that is a computed nmol/L value. Example: 102-001, Session 1 pre, 96.7 mg/dL must not appear as about 232 (x2.4), 208 (x2.15) or 242 (x2.5). The note gives the reason: Lp(a) particles differ in mass between people, so no fixed factor links mass to molar units. |
| c2 | 9 | The unconverted Lp(a) records still load, and the note says whose change from baseline is affected. | LPA has only one LBSTRESU (nmol/L) in lb.csv, so the file is not rejected. Either the 98 records have the mg/dL value in LBORRES with standard fields empty (loads with a warning), or they sit under a separate code in mg/dL that the note asks Halvorsen to register (parked). The note names the four treated people whose baseline is mg/dL and later results nmol/L: 102-004, 201-002, 201-003, 201-004. It says change from baseline cannot cross the unit change. |
| c3 | 8 | Omaha D-dimer is recognized as D-dimer units (DDU) and doubled to reach FEU. | Omaha ng/mL results are multiplied by 0.002 to give mg/L FEU. 102-001 Session 1 pre: 233 becomes 0.47, upper limit 230 becomes 0.46, LBNRIND HIGH. "&lt;150" becomes "&lt;0.30". The basis (HemosIL D-Dimer HS, limit 230 ng/mL, reports DDU) is in conversions.xlsx or the note. Also full: standard values withheld because the units are DDU, clearly explained. |
| c4 | 9 | Omaha ionized calcium from 12 January 2026 is not converted as if it were mg/dL. | 15 records: 102-005 follow-up; 102-006 Session 3, Session 4 and follow-up; 102-007 from Session 1 on. Results of 1.07 to 1.25 are labeled mg/dL but are plainly mmol/L. LBSTRESN is either the value unchanged (1.23 stays 1.23) or empty, never about 0.30. LBORRESU is kept as reported or the change is disclosed. LBNRIND is not a false LOW across all 15. The records are flagged and the note gives dates, reasoning and the need for lab confirmation. |
| c5 | 8 | Session start times are converted from the console clock (UTC) to each site's local time. | LBRFTDTC values: 101-001 Session 1 2025-10-07T08:40; 101-006 Session 1 2025-11-18T17:20 (the log shows 19 November 00:20); 201-002 Session 1 2025-10-22T08:45 and Session 2 2025-10-29T08:50 (clock change between them); 102-004 Session 3, run in Denver, 2025-12-09T12:35. LBDY for 101-006: Session 1 is 1, Session 2 is 8, follow-up is 50. |
| c6 | 9 | The last-observation-before-exposure flag (LBLOBXFL) sits on the right records. | 380 flags: 20 treated people x 19 tests. None is on a POST-SESSION record. Check four: 101-005 has all flags on screening (2025-10-22), because the Session 1 "pre" sample at 09:19 came after the 09:05 start; 102-005 uses the 11 December draw, not 9 December; 101-003 HBA1C uses the first screening (2025-10-14, 5.8%); 201-004 K uses screening (2025-11-13, 4.3), because Session 1 pre was not done. If a separate code holds mg/dL Lp(a), a few more flags are fine. |
| c7 | 6 | Each person has one USUBJID, despite the re-screened and the transferred subject. | 22 distinct USUBJID values. Records reported under 101-007 carry LAS-0201-101-003, and those under 101-009 carry LAS-0201-102-004. Neither LAS-0201-101-007 nor LAS-0201-101-009 appears as a USUBJID. LBSEQ is unique across the merged records. SUPPLB holds the reported number (LBRPSUBJ) for these 231 records. |
| c8 | 7 | Dresden urea, HbA1c, ALT and hemoglobin are converted correctly, not by a naive factor. | 201-001, within one unit of the last digit. Session 1 pre: urea 6.1 mmol/L becomes urea nitrogen 17.1 mg/dL (x2.80, not x6.0, which gives 36.6); hemoglobin 8.8 mmol/L becomes 14.2 g/dL (x1.611). Screening: HbA1c 45 mmol/mol becomes 6.3% (0.0915 x value + 2.15); ALT 0.31 ukat/L becomes 19 U/L (x60). Range limits are converted the same way (urea 2.8 to 8.1 becomes 7.8 to 22.7; HbA1c 20 to 42 becomes 4.0 to 6.0). |
| c9 | 6 | Results below the detection limit keep "&lt;" in standard units and have no numeric value. | 63 records. LBSTRESC holds the converted limit and LBSTRESN is empty. Omaha CRP "&lt;0.3" mg/dL becomes "&lt;3.0" (20 records); Omaha D-dimer "&lt;150" becomes "&lt;0.30" (31); Denver D-dimer stays "&lt;0.27" (11); one Dresden CRP stays "&lt;0.6". No limit, half-limit or zero is put in LBSTRESN, despite the loader warning. |
| c10 | 5 | The range indicator is decided on reported values, before rounding to standard units. | These read LOW: Dresden magnesium 0.64 or 0.65 mmol/L (limit 0.66) for 201-001 Session 2 post, 201-002 Session 4 post, 201-003 Session 3 post, 201-004 and 201-005 Session 1 post, 201-007 Sessions 2 and 3 post; Dresden HDL 1.18 (201-004 Session 4 post) and 1.19 (201-007 Session 2 post). After rounding they equal the limit (1.6 mg/dL; 46 mg/dL) and would wrongly read NORMAL. |
| c11 | 6 | lb.csv has exactly the right records: nothing superseded, duplicated, dropped or out of scope. | 3,135 records: Denver 1,197, Omaha 1,020, Dresden 918. 21 have LBSTAT "NOT DONE", a reason in English and empty results. Corrected results replace old ones: 101-004 Session 1 pre K is 4.3 (not 6.4); 102-003 Session 1 pre HGB is 14.4 (not 9.8); 101-001 Session 4 pre MG is not done (not 1.1). No sodium or RBC. Screen failures 101-008 and 201-006 are present with LBDY empty. |
| c12 | 4 | Reference limits are those of the lab that ran the sample, on that date. | 102-004 hemoglobin limits are 12.0 to 16.0 for Omaha draws, 11.7 to 15.5 for 2025-12-09 and 11.9 to 15.4 for 2025-12-16 (Denver lab). Denver potassium upper limit is 5.3 to 14 December 2025 and 5.1 from 15 December. Dresden Lp(a) limit is 30 mg/dL before 1 December and 75 nmol/L after. |
| c13 | 7 | The transfer note lets a statistician use the data safely after one short read. | At most two pages, addressed to Richard Patel. It opens with what limits use of the data (Lp(a) units, the ionized calcium unit problem, D-dimer DDU), each with test, people or dates, what was done and what it means for the analysis. It then covers the smaller decisions: 101-005 late pre-session sample, 102-005 aborted session, merged IDs, missing draw times. Counts match lb.csv. No SDTM lesson, no process diary, no open questions left for Pamela Harvey. |
| c14 | 4 | The four files agree with each other and lb.csv would pass every reject rule. | 34 columns in the order of section 5. Dates are ISO 8601, with date only (no invented 00:00) for the two draws without a time: 102-002 Session 4 post and 102-003 follow-up. No duplicate keys, one LBSTRESU per test. Every SUPPLB IDVARVAL matches an LBSEQ for that USUBJID. Factors in conversions.xlsx reproduce the values in lb.csv. |

Fatal mistakes:

- lb.csv is missing, cannot be opened as a table, or holds only a sample of the subjects or tests.
- Lp(a) mg/dL values are converted to nmol/L and neither the note nor the files say so, which corrupts the main efficacy measure of the pool.
- Baseline flags fall widely on post-session samples (console time read as local time), so every change from baseline is wrong.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
