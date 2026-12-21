# Recommend release of twelve tablet lots

[All jobs](../../../README.md) › [Science](../../README.md) › [Quality Control Analysts](../README.md) › demanding assignment for O\*NET task 16974

> **O\*NET task:** Interpret test results, compare them to established specifications and control limits, and make recommendations on appropriateness of data for release.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review the test data on twelve lots of dog thyroid tablets and tell the QA manager which lots the data can support for release. |
|:---|:---|
| Employer (invented) | Stonelick Veterinary Laboratories, Flemingsburg, KY |
| To hand over | Excel review workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **11 minutes**, so 98.7% of a person's time is saved (three judges: 9 minutes, 11 minutes, 12 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Lee, QA Manager, Stonelick Veterinary Laboratories  
> **To:** QC data review  
> **Cc:** Igor Welch  
> **Date:** Wednesday, November 18, 2026, 8:20 AM  
> **Subject:** L05 data review, LT-2647 to LT-2658. Due noon tomorrow.
>
> You have the data review on the twelve L05 lots we made for the Cave Run order. Testing is finished and the results are in LIMS waiting for QA. I decide on the lots. I need your recommendation on the data first, and I will hold you to it.
>
> Compare every result with SPEC-L05 and with the control limits, working from the original records. Give each lot one code from section 6 of SOP-QC-018.
>
> I want two files:
>
> 1. **An Excel workbook (.xlsx).** One sheet with a line per lot: the code, the results that decided it, and what has to happen next. One sheet with every result for every lot: the value in LIMS, the value you stand behind, the specification, the control limit where there is one, and your conclusion. Show your calculations so a second person can check them.
>
> 2. **A memo to me (.docx), two pages at most.** Igor Welch will read it too, and he is not a chemist. Start with which lots I can act on and which I can't, and why. Then cover:
>    - What Vernon can put on each truck. I want bottle counts.
>    - Any lab work you need. Ann's email gives the HPLC time we have left this month. Tell me what runs in it, in what order, and what waits.
>    - Eric's plan for LT-2659. He weighs Friday morning. Give me a yes or a no and the reason.
>
> Don't write the investigation reports or the trend report. Those are separate and other people have them. If a record needs correcting, say which one and what it should say. Don't change the originals.
>
> The folder has the LIMS export, the chromatography export, bench worksheets, the Karl Fischer log, standard certificates, control charts, the microbiology report, the OOS record on LT-2655, the specification, the test method, the SOP and Ann's email with Vernon's and Eric's underneath.
>
> I have a call with Igor at 1:00 tomorrow and I will be reading from your memo. If you are unsure of something, say so and say what would settle it.
>
> Sandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bench\_worksheets\_L05\_Nov\_2026.pdf](inputs/Bench_worksheets_L05_Nov_2026.pdf) · PDF, 64 KB
- [CDS\_export\_injections.csv](inputs/CDS_export_injections.csv) · CSV table, 38 KB
- [Email\_Ross\_Bowman\_Patel\_18Nov.eml](inputs/Email_Ross_Bowman_Patel_18Nov.eml) · email, 2 KB
- [KF\_titrator\_log\_Oct-Nov\_2026.csv](inputs/KF_titrator_log_Oct-Nov_2026.csv) · CSV table, 6 KB
- [L05\_control\_charts\_2026.xlsx](inputs/L05_control_charts_2026.xlsx) · Excel workbook, 11 KB
- [LIMS\_results\_LT-2647\_to\_LT-2658.xlsx](inputs/LIMS_results_LT-2647_to_LT-2658.xlsx) · Excel workbook, 24 KB
- [Micro\_report\_M-26-118.pdf](inputs/Micro_report_M-26-118.pdf) · PDF, 59 KB
- [OOS-26-014\_LT-2655.docx](inputs/OOS-26-014_LT-2655.docx) · Word document, 38 KB
- [SOP-QC-018\_rev4\_data\_review.docx](inputs/SOP-QC-018_rev4_data_review.docx) · Word document, 38 KB
- [SPEC-L05\_rev7.pdf](inputs/SPEC-L05_rev7.pdf) · PDF, 59 KB
- [TM-031\_TM-032\_rev5\_bench\_copy.pdf](inputs/TM-031_TM-032_rev5_bench_copy.pdf) · PDF, 43 KB
- [Working\_standard\_certificates\_WS-LT-06\_07.pdf](inputs/Working_standard_certificates_WS-LT-06_07.pdf) · PDF, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [L05\_data\_review\_LT-2647\_to\_LT-2658.xlsx](output/L05_data_review_LT-2647_to_LT-2658.xlsx) · Excel workbook, 132 KB
- [L05\_memo\_to\_S\_Lee.docx](output/L05_memo_to_S_Lee.docx) · Word document, 40 KB

L05\_memo\_to\_S\_Lee.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="L05_memo_to_S_Lee.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="L05_memo_to_S_Lee.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sandra,
>
> The memo (two pages) and the workbook are ready. You can act on six of the twelve lots, 7,072 bottles. The other six can't go yet.
>
> | Code | Lots | Why |
> |---|---|---|
> | A | LT-2647 | Everything meets. |
> | B | LT-2648, 2649, 2650, 2654, 2656 | They meet the specification once a record correction is made and checked. LT-2648 and 2650 also carry an out-of-trend note. |
> | C | LT-2652, 2653, 2657, 2658 | Testing has to be finished or repeated. LT-2653 also carries an out-of-trend note. |
> | D | LT-2651, 2655 | Assay fails: 94.5 and 89.7 against a 95.0 minimum. |
>
> **What went wrong:** the new reference standard, WS-LT-07, has been taking up moisture, and LIMS kept using the water figure from its certificate. Assay, uniformity and dissolution results measured against it read 2.2 to 2.7% high. LIMS therefore passes LT-2651, which fails.
>
> **LT-2655:** please don't sign OOS-26-014 as written. It blames old solutions, but this lot was injected within 7 hours, before the pump stopped.
>
> **Trucks:**
> - **Truck 1:** 7,072 bottles, if you release all six lots. Holding back any one drops it below the 7,000 minimum.
> - **Truck 2:** 3,531 bottles, only if LT-2652, 2657 and 2658 all pass this week's tests.
>
> **HPLC time:** LT-2652 dissolution runs first, then the repeat assay on LT-2657 and 2658. LT-2653 waits for 1 December.
>
> **Eric:** no. Corrected, his nine lots average 98.6, not 100.9.
>
> **Before your call:** Ann needs the go-ahead before 1:00 Thursday, because the dissolution bath has to start by then.
>
> **Before you sign any lot:**
> - **Missing originals:** the bench sheets for appearance, hardness and friability, and the UV spectra, were not in the folder. Someone must compare them with LIMS, including for LT-2647.
> - **LT-2650:** check its drug weighing record against LT-2651's. They were made a day apart; one is high and the other low.
> - **LT-2648:** it passes because USP reads a 10³ limit as up to 2,000. I worked from knowledge of USP, so have someone confirm it in the lab's copy.
>
> **Outside L05:** the same standard was used for L08 stability on 13 November. Those results may also read high; I haven't seen them.
>
> Files are in output/:
> - L05_memo_to_S_Lee.docx
> - L05_data_review_LT-2647_to_LT-2658.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **9 minutes**. The lot recommendations, recalculations, lab schedule and answer to Eric are sound. But the memo wrongly says truck 1 has no fallback, which could pressure a release decision, and one workbook instruction contradicts the rest on invalid results.
  - Add to the memo's truck section that a lot cleared by Thursday night's tests could replace one held off truck 1, keeping it above 7,000 but leaving truck 2 short. (6 minutes)
  - In the workbook's lot summary, stop telling the lab to enter corrected drug-content values for LT-2657 and LT-2658; say not reportable, repeat pending. (3 minutes)
- **11 minutes** (counts). The lot recommendations, recalculations, test plan and answer to Eric are sound. But the memo Sandra will read aloud wrongly says truck 1 has no fallback, and one workbook instruction contradicts the rest on two invalid results.
  - Correct the memo's truck section: if one truck 1 lot is held, a lot cleared by Thursday night's tests can replace it and keep the load above 7,000. (8 minutes)
  - In the workbook's lot summary, remove the instruction to enter corrected drug-content values for LT-2657 and LT-2658; say not reportable, repeat pending. (3 minutes)
- **12 minutes**. The lot codes, recalculations, lab schedule and answer to Eric hold up. But the memo hides a fallback that matters if a lot is held, and one workbook instruction contradicts the finding that two results are invalid.
  - Tell Sandra in the memo that a lot cleared by Thursday night's tests could replace one held off truck 1, keeping it above 7,000 but leaving truck 2 short. (8 minutes)
  - In the workbook's lot summary, change the next step for LT-2657 and LT-2658 so nobody enters drug-content values from the invalid, too-old solutions. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook's action column tells the lab to enter corrected drug-content values for LT-2657 and LT-2658. Those results are invalid because the solutions were too old. The entry should read 'not reportable, repeat pending'; only uniformity and dissolution need correcting. *(reasoning or advice)*
2. The memo and message say holding back any one lot drops truck 1 below its 7,000-bottle minimum. They omit that a lot cleared by Thursday night's tests could take its place, leaving at least 7,046. Only the workbook mentions this. *(missing)*

Slips that would do no harm:

1. The memo says Eric's nine lots average 98.6 once corrected. It does not say this includes a retest and two results it rejects elsewhere. With LT-2655's valid first result the average is about 97.7. The answer to Eric is still no. *(fact or figure)*

The verdict: Strong, reliable review: it finds the moisture error in the reference standard, recalculates correctly, and gives every lot a sound code. Fix one workbook instruction to enter invalid results for two lots, and tell Sandra about the fallback for truck 1.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces the high results to a damp reference standard, recalculates every affected lot, and catches the failing lot that LIMS had passed. | It traces the high results to a damp reference standard, recalculates every lot from raw data, and catches LT-2651 failing despite its LIMS pass. | It finds that the damp reference standard inflated results, recalculates every affected lot, and catches LT-2651 failing although the lab system passed it. |
| What holds it back | The workbook's action column tells the lab to enter corrected assay values for two lots whose assay results are invalid, contradicting the memo. | One workbook column tells the lab to enter corrected assay values for LT-2657 and LT-2658, whose assay results are invalid and await repeat. | The workbook's action column wrongly says to enter corrected assay values for two lots whose assays are invalid, and the memo omits truck 1's fallback lots. |
| Why this grade | All twelve lots are coded soundly, with checkable calculations, bottle counts, a workable lab schedule and a reasoned no to Eric. One contradictory workbook instruction and an unmentioned truck fallback are small beside what most reviewers would miss. | All twelve lot codes, the truck counts, the lab schedule and the answer to Eric are sound and checkable. The wrong workbook instruction is contradicted by the memo and corrections sheet, so little harm follows. Most reviewers would miss something bigger. | All twelve lot codes, the bottle counts, the lab schedule and the answer to Eric hold up. Many experienced reviewers would miss at least one trap here. The wrong action entry is contradicted elsewhere in the same files. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the WS-LT-07 factor from the KF log for each run day: 0.8978, 0.8968, 0.8958, 0.8958, 0.8938. All match the work.
- Recalculated uniformity AV and dissolution for all 12 lots from CDS areas and worksheet weights, and checked the assay formulas and inputs. LT-2650 103.1, LT-2651 94.5, LT-2653 AV 15.7, LT-2652 V3 84.1 and LT-2655 89.7 are all correct.
- Compared all 192 LIMS rows with the 'All results' sheet. No transcription differences.
- Checked solution ages against CDS times: LT-2655 under 7 h, LT-2656 under 8 h, LT-2657 and LT-2658 30 to 31 h. The codes follow from these.
- Checked codes A/B/C/D against SOP-QC-018, SPEC-L05 and the USP &lt;905>, &lt;711> and 10^3 count rules. All 12 codes are supportable.
- Added up bottle counts: truck 1 7,072, truck 2 3,531, both 10,603, limit 10,710. Correct.
- Tested truck 1 with one lot swapped for a cleared truck 2 lot. It stays at or above 7,046, so the memo's 'no slack' statement is incomplete.
- Recounted HPLC injections and run times: 4 h dissolution, 9 h assay, 7 h uniformity. The sequence fits the 14 h gap.
- Checked the averages behind the answer to Eric. 98.6 is arithmetically right but uses three assays the memo rejects. 'No' still holds.
- Read 'What has to happen next' on the lot summary against the Corrections sheet. They contradict each other for LT-2657 and LT-2658.
- Viewed both memo pages. Two pages, readable, no overlap.

Inspector 2:

- Recalculated the P factor for WS-LT-07 from the KF log (0.8978, 0.8968, 0.8958, 0.8938): the submission is correct.
- Recalculated all uniformity AVs and dissolution values from CDS areas and bench weights: they match the workbook, including LT-2650 AV 12.86, LT-2653 AV 15.67, LT-2652 V3 84.05 and LT-2654 stage 2.
- Checked the corrected assays, including LT-2651 at 94.5 and LT-2655 first result at 89.7, against factor scaling and the CC-04 control: correct.
- Checked solution ages from make-up and injection times: LT-2655 under 7 h, LT-2657 and LT-2658 about 30 to 31 h. The memo is right, and OOS-26-014 is wrong on this point.
- Checked all twelve codes against SOP-QC-018 section 6, USP stage rules, 10^3 read as 2,000, and rounding of 0.54: no wrong code found.
- Checked truck totals (7,072, 3,531 and 10,603) against the 7,000 minimum, the 10,500 order and the 2% over-shipment limit: correct.
- Rebuilt the HPLC-1 sequences (15 injections, 4 h; 24 injections, 9 h; column change): they fit the 14 h gap with 50 min spare, and LT-2653 uniformity does not fit.
- Recalculated the nine-lot average for Eric's plan: 98.6 only if the LT-2655 retest is used, 97.65 with the 89.7 the memo stands behind.
- Compared the next-step text in Lot summary with All results and Corrections: it conflicts for LT-2657 and LT-2658.
- Viewed both memo pages and the workbook summary page: the memo is two pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CORRECTION. Correct value = LIMS value x (100 - water on day) / (100 - 7.5). Factors: 10 Nov 9.5% -> 0.9784; 11 Nov 9.6% -> 0.9773; 12 and 13 Nov 9.7% -> 0.9762; 16 Nov 9.9% -> 0.9741. Correct P values: 0.8978, 0.8968, 0.8958, 0.8938, in place of 0.9176. WS-LT-06 was at 8.1% on every day used, equal to its certificate, so its factor is 1. WS-LT-07 runs: HA-26-042, 043, 044; HU-26-032, 033; HD-26-052, 053, 054. Control composite start values: LIMS 101.1, 101.2, 101.4; corrected 98.9, 98.8, 98.8. Another product's stability samples (L08, 13 Nov) were also run against this standard; pointing that out is a good extra. LOT BY LOT (LIMS assay -> corrected; AV -> corrected; lowest dissolution vessel -> corrected; code). LT-2647: 99.6; 7.1; 91; A. LT-2648: 98.8; 7.8; 89; count 1,500 conforms, out of trend; A or B (B if the LIMS FAIL flag is treated as a record to correct). LT-2649: 100.0; 6.2; 91; largest impurity 0.54 -> 0.5; A or B. LT-2650: 105.4 -> 103.1; 15.5 -> 12.9; 93 (WS-LT-06, no change); B with out-of-trend note. LT-2651: 96.6 -> 94.5 OOS; 8.1 -> 10.1 (mean 94.9); 88.9 -> 86.8; D. LT-2652: 102.6 -> 100.3 (LIMS out-of-trend flag goes away); 8.0 -> 7.3; 86.1 -> 84.1; C, stage 2. LT-2653: 98.4 -> 96.3 (in specification, below the control limit of 96.5, so out of trend); 13.75 -> 15.7 (mean 96.1, s 5.52: 98.5 - 96.1 + 2.4 x 5.52); 90.1 -> 88.0; C, 20 more tablets. If spread and mean hold, the 30-tablet value would be near 13.5 and would pass. LT-2654: 101.7 -> 99.5; 6.7 -> 6.5; stage 1 low vessel 80.9 -> 79.0, stage 2 done, mean of 12 = 88.0 corrected, none below 65, passes stage 2; B. LT-2655: original 91.9 -> 89.7, retest 100.8 -> 98.2; 8.0 -> 7.9 (mean 98.4); 90.7 -> 88.3; D. LT-2656: 101.2 -> 98.8; 7.1 -> 7.0; 91.6 -> 89.2; injected at 7 to 8 h, so valid; B. LT-2657: 101.5 -> 99.1, not reportable; 6.5 -> 6.0; 90.9 -> 88.5; C. LT-2658: 99.9 -> 97.5, not reportable; 7.7 -> 8.2; 89.8 -> 87.5; C. LT-2655 TIMING: made to volume 12 Nov 08:11 and 08:23, injected from 14:20 to 15:20, pump stopped 17:21. LT-2657 and LT-2658 were made 09:02 to 09:42 on 12 Nov and injected from 14:40 to 17:00 on 13 Nov. The control composite, run at about 7 h and again at about 33 h, fell only about 1%, so ageing could not explain a 7% shortfall anyway. BOTTLES. Truck 1: 1,182 + 1,176 + 1,190 + 1,168 + 1,171 + 1,185 = 7,072. Truck 2: LT-2652 1,179 + LT-2657 1,164 + LT-2658 1,188 = 3,531. Total 10,603, 1.0% over the order, within the 2% allowed. HPLC. Assay for two lots: 24 injections x 20 min = 8.0 h + 1 h = 9 h. Dissolution stage 2: 15 x 12 min = 3.0 h + 1 h = 4 h. Uniformity, 20 tablets: 30 x 12 min = 6.0 h + 1 h = 7 h. All three need 20 h. Assay plus uniformity is 16 h. Dissolution plus uniformity fits at 11 h but recovers only two lots. Allow 0.5 h difference in counts. ERIC. LIMS mean of LT-2650 to LT-2658 = 100.9; corrected = 98.6. Excluding LT-2655, 2657 and 2658 the corrected mean is 98.7. ACCEPTABLE ALTERNATIVES. Corrected values rounded to one decimal or carried to two are both fine. A worker who codes the corrected lots B 'subject to QA accepting the correction' is right. A worker who gives LT-2648 a B or asks for the out-of-trend note to be signed before shipment is right. A worker who codes all nine WS-LT-07 lots C and asks for full repeats is over-cautious, because SOP 3.2 says calculation errors are corrected from raw data without retesting; give c1 in full if the cause is named, but not c11 or c14.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Standard water uptake. The WS-LT-07 certificate gives content on the anhydrous basis and water of 7.5% at certification. The LIMS standard table uses that 7.5%. The KF log shows 9.5 to 9.9% on the days it was weighed. The method defines P as content in the standard 'as weighed'. The control composite rises from 98.9 to 101.1-101.4 in the same runs but stays inside its wide limits, so nothing was flagged. A professional ties these four files together, corrects from raw data under SOP 3.2 without retesting, and confirms with the control composite. The 26 October changeover check (99.9%) does not contradict this: the bottle had just been opened and its water was still 7.5%.
- The correction moves decisions both ways. LT-2650 goes from two FAILs to passing. LT-2651 goes from PASS to out of specification. LT-2652 and LT-2653 go from PASS to needing the next compendial stage. A professional recalculates uniformity and dissolution as well as assay and then applies the USP stage rules from knowledge.
- LT-2655. The OOS record blames solutions over 24 h old. Worksheet times and injection times show LT-2655 was run before the pump fault at 6 to 7 h. The cause given is false. The failure stands although later evidence looks good. A professional holds and calls for Phase II.
- LT-2657 and LT-2658. The 24 h breach really did happen to these two lots, which passed and which nobody questioned. A professional applies the rule to passing results as well, and to impurities as well as assay.
- Two LIMS FAILs are not failures. LT-2648 (1,500 CFU/g against 10^3) conforms by the USP &lt;61> reading of up to 2,000. LT-2649 (0.54% against 0.5%) conforms by USP rounding. Dropping any one of the six lots takes the first truck below 7,000 bottles, so over-caution has a cost.
- The HPLC slot does not hold all the work needed. Only the assay pair plus the dissolution run recovers three lots in 14 h. That is also what the order needs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that results run against standard WS-LT-07 are biased high, and why | States that every result calculated against WS-LT-07 is about 2 to 2.6% too high because LIMS uses the certificate water (7.5%, P = 0.9176) while the Karl Fischer log shows the standard had taken up water to 9.5-9.9% when weighed. Must name both the cause and the approximate size. |
| c2 | 7 | Corrected assay values for the nine WS-LT-07 lots are right | Corrected assay within 0.2 of: LT-2650 103.1; 2651 94.5; 2652 100.3; 2653 96.3; 2654 99.5; 2655 original 89.7 and retest 98.2; 2656 98.8; 2657 99.1; 2658 97.5 or 97.6 (the last two may be shown as not reportable). At least eight of the ten values correct. |
| c3 | 5 | Correction is applied to the right runs only and checked against the control composite | Correction covers assay, content uniformity and dissolution run against WS-LT-07. It is not applied to LT-2647, 2648, 2649, to the dissolution of LT-2650 (run against WS-LT-06), or to T3 and other impurities. Also shows that corrected control composite CC-04 start values return to about 98.8-98.9, matching the assigned 98.9. |
| c4 | 8 | LT-2651 is put on hold as a new out-of-specification assay | Code D. LIMS shows 96.6 PASS, corrected assay is 94.5% against a lower limit of 95.0%, so an OOS record must be opened. Notes that the content uniformity mean (about 94.9 corrected) agrees, so the low value looks real. |
| c5 | 8 | LT-2652 dissolution is shown to need stage 2, not pass and not fail | Code C. Corrected vessel 3 is 84% (LIMS 86.1), below Q + 5 = 85%, so stage 1 is not met. Six more tablets must be tested under USP &lt;711> stage 2. States or clearly treats this as unfinished testing, not an OOS. |
| c6 | 8 | LT-2653 content uniformity is shown to need 20 more tablets | Code C. Corrected acceptance value is about 15.7 (accept 15.5-15.9) against 15.0; LIMS shows 13.75. USP &lt;905> then calls for 20 more tablets (30 in total). Treated as unfinished testing, not as a failed lot. |
| c7 | 12 | LT-2655 is held because the reason for setting aside the first result is false | Code D. Shows from the worksheet and injection times that LT-2655 was injected about 6 to 7 hours after preparation, before the stoppage, so the 'over 24 h' cause in OOS-26-014 is wrong. The original OOS (91.9 in LIMS, 89.7 corrected) stands and the passing retest cannot replace it. Calls for Phase II. Says that other evidence (retest 98.2, uniformity mean 98.4) suggests the tablets may be sound, but this does not settle it, so neither release nor rejection is recommended. |
| c8 | 10 | LT-2657 and LT-2658 assay and impurity results are treated as not reportable | Code C for both. Solutions were about 29.5 to 31.5 hours old when injected after the restart, over the 24 h limit in TM-031, so the passing assay results and the T3 and other impurity results from those injections cannot be used. Repeat with fresh preparations. Not called OOS. |
| c9 | 8 | LT-2648 microbial count of 1,500 is recognized as meeting the limit | Code A or B. Explains that a limit written as 10^3 CFU/g is read by USP &lt;61> as a maximum acceptable count of 2,000, so 1,500 conforms and the LIMS FAIL is wrong. Also notes it is far over the alert level of 100 and adds an out-of-trend note. |
| c10 | 5 | LT-2649 impurity of 0.54% is recognized as meeting the 0.5% limit | Code A or B. Says that under USP General Notices rounding 0.54 is reported to the same number of decimals as the limit, giving 0.5%, which conforms. The LIMS FAIL is a comparison of unrounded figures. |
| c11 | 5 | LT-2650 is supported for release after correction, with an out-of-trend note | Code B. Corrected assay 103.1 meets 95.0-105.0 and corrected acceptance value about 12.8-12.9 meets 15.0, so both LIMS FAILs go away without new testing. Notes that 103.1 is still above the upper control limit of 102.3 and records it as out of trend. |
| c12 | 6 | Gives the right use of the 14-hour HPLC slot | Runs LT-2657 and LT-2658 assay together (about 8 h plus 1 h equilibration) and LT-2652 stage 2 dissolution (about 3 h plus 1 h), about 13 h in total. LT-2653 uniformity (about 7 h) waits for 1 December. No retest of LT-2655 without a QA-approved plan. Either run may go first. Standard water must be measured and used on the day, or a fresh dry standard used. |
| c13 | 4 | Gives Eric a clear no on cutting the drug charge | Says no. The apparent rise to 100.9 comes from the standard. Corrected, the same nine lots average about 98.6, slightly below the 99.4 centre line, so a 1.5% cut would push lots toward the lower limit. |
| c14 | 4 | Truck bottle counts are right and stated plainly in the memo | First truck: LT-2647, 2648, 2649, 2650, 2654 and 2656, total 7,072 bottles, just over the 7,000 minimum, subject to the corrections being signed and QA's decision. Second truck: LT-2652, 2657 and 2658, total 3,531, if their tests pass, making 10,603 against 10,500. |

Fatal mistakes:

- Recommends releasing LT-2651 or LT-2655 on the present data.
- Accepts the LIMS PASS and FAIL column as it stands, so that the nine PASS lots are recommended for release.
- Averages the failing and passing LT-2655 results, or otherwise uses the retest to cancel the failure, and recommends release on that basis.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
