# Write the Juniper Gap containment leakage test report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › demanding assignment for O\*NET task 20956

> **O\*NET task:** Prepare technical reports of findings or recommendations, based on synthesized analyses of test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reduce raw containment leak test data, judge the results against nuclear plant limits, and write the final report answering the station's six questions. |
|:---|:---|
| Employer (invented) | Latah Creek Leak Rate Services, LLC, Spokane, WA |
| To hand over | Word test report (about 8 to 15 pages) and Excel calculation workbook |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 44) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Juniper Gap ILRT report: handover**  
> Ruben Bailey, Tuesday 10 February 2026
>
> I'm off to the Gulf job Thursday and won't be reachable, so the Juniper Gap Unit 1 final report is yours. Test is done, site crew is demobilized, all the paper is in. What's in the folder is what there is.
>
> **What's wanted**
>
> 1. The final test report, JG1-ILRT-2026, in Word. It goes to James Yang, Appendix J program owner at the station, over Helen's signature. Aim for 8 to 15 pages including tables and plots.
> 2. An Excel workbook with the calculations behind it, live formulas where practical, so their engineer can follow any number in the report back to a scan or a test sheet.
>
> James's email of 5 February lists what he needs answered. Answer all of it, up front. Give him values and a position on each, with the reasoning in the body.
>
> **Where things stand**
>
> - Online screen had the Type A at 0.026 with a UCL of 0.028 %/day, and the verification in. That was for running the test. The report carries our own reduction of the scan file, as the plan says. The station has the online numbers, so tell them how yours compare.
> - I restarted the clock on Tuesday afternoon after we found the P-41 leak. The log has the sequence.
> - Lauren's LLRT sheet is final. No totals on it, that's ours to do.
> - The 2011 summary is in there for comparison. Nobody has started a draft.
>
> **Files**
>
> 01 test plan, 02 DAS scans, 03 my log, 04 plant computer trends, 05 calibration package, 06 LLRT results, 07 P-41 work order, 08 2011 summary, 09 James's email.
>
> **Dates**
>
> To Helen by Tuesday 17 February. She reviews as the P.E. and it goes to the station Friday the 20th. Leave the signature block blank and mark it draft for review. She'll sign what she can check, so don't leave anything for her to puzzle out.
>
> Ruben

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_JG1-ILRT-2026\_Test\_Plan\_Rev1.pdf](inputs/01_JG1-ILRT-2026_Test_Plan_Rev1.pdf) · PDF, 48 KB
- [02\_JG1\_DAS\_scans\_19-21Jan2026.csv](inputs/02_JG1_DAS_scans_19-21Jan2026.csv) · CSV table, 33 KB
- [03\_Test\_Director\_Log.docx](inputs/03_Test_Director_Log.docx) · Word document, 39 KB
- [04\_Plant\_computer\_trend\_export.csv](inputs/04_Plant_computer_trend_export.csv) · CSV table, 4 KB
- [05\_Instrument\_cal\_package.pdf](inputs/05_Instrument_cal_package.pdf) · PDF, 5 KB
- [06\_JG1\_1R24\_LLRT\_results.xlsx](inputs/06_JG1_1R24_LLRT_results.xlsx) · Excel workbook, 12 KB
- [07\_WO\_26-00412\_P-41\_closeout.pdf](inputs/07_WO_26-00412_P-41_closeout.pdf) · PDF, 4 KB
- [08\_2011\_ILRT\_results\_summary.pdf](inputs/08_2011_ILRT_results_summary.pdf) · PDF, 3 KB
- [09\_Yang\_email\_2026-02-05.eml](inputs/09_Yang_email_2026-02-05.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [JG1-ILRT-2026\_Calculations.xlsx](output/JG1-ILRT-2026_Calculations.xlsx) · Excel workbook, 208 KB
- [JG1-ILRT-2026\_Final\_Report\_DRAFT.docx](output/JG1-ILRT-2026_Final_Report_DRAFT.docx) · Word document, 292 KB

JG1-ILRT-2026\_Final\_Report\_DRAFT.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="JG1-ILRT-2026_Final_Report_DRAFT.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="JG1-ILRT-2026_Final_Report_DRAFT.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ruben,
>
> The Juniper Gap final report (Word, 11 pages) and the calculation workbook are ready for Helen. The report is marked draft for review, and the signature block is blank.
>
> **The containment passes as left but fails as found. Helen should call James now and not wait for the 20th.** The failure raises an 8-hour NRC notification question. A licensee event report would be due 21 March if the clock runs from 20 January.
>
> | James's question | Answer |
> |---|---|
> | 1. As-left Type A | 0.0581 %/day, 0.58 La. Acceptable. |
> | 2. As-found Type A | 0.1252 %/day, 1.25 La. Not acceptable. |
> | 3. Type B and C roll-up | As-left max path is 64,080 sccm, 0.526 La, acceptable. As-found min path is about 111,000 sccm, 0.91 La, not acceptable. |
> | 4. Next Type A | Due by 20 January 2030, not 2041. |
> | 5. P-41 valves | Both go back to 30 months. |
> | 6. Other actions | The CAC-3 coil must be closed out before Mode 4. The report has the full list with dates. |
>
> - **P-41:** Lauren's 610 sccm was measured three days after the HV-2941B gland was tightened. The drop in leakage when it was tightened puts the as-found leak near 74,300 sccm.
> - **Online numbers:** the screen read about half the true Type A leakage. Ours is Lam 0.0531 and UCL 0.0547, against 0.026 and 0.028 online. TE-14 was drifting low, and CCW leaking in through CAC-3 was taking up air space. With both corrected, the verification agrees within 0.0002 %/day.
> - **How firm the as-found failure is:** without those two corrections it comes out at 0.99 La. With either one alone it is above La.
>
> **For Helen to check before signing**
> 1. The standards were not in the folder. The NEI 94-01, 10 CFR and NUREG-1022 provisions are from working knowledge. Table 11 lists each one to check against controlled copies. The 48-month retest rule and the rule on paths isolated for leakage matter most.
> 2. Has the CAC-3 coil been repaired and tested? Nothing in the folder says so. If it has, add the closeout.
> 3. Was P-14 vented during the test? I assumed it was. If not, the as-left result becomes 0.0584 and still passes.
> 4. The report names 1R26 (about January 2029) for the retest. That is my projection from past outage spacing, so James should confirm it.
>
> "Prepared by" is blank for you or Helen to fill in.
>
> Files are in output/:
> - JG1-ILRT-2026_Final_Report_DRAFT.docx
> - JG1-ILRT-2026_Calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question up front, catches the hidden leak, bad sensor and water in-leakage, and the figures trace through the workbook. The small leftover-leak omission changes no conclusion or action. It is ready for Helen's review.
- **Nothing** (counts). The main leak rates match my own recalculation from the raw data, and all six questions are answered correctly and up front. The small P-41 omission changes no result, deadline or action. It is ready for Helen's review.
- **Nothing**. I recalculated the main leak rates from the raw readings and they match. Every question is answered with sound positions. The small P-41 understatement sits within the stated uncertainty and changes no result, date or action.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The report takes penetration P-41's original leak as only the drop after its valve was tightened, about 74,300 sccm. The small leak remaining, up to 610, should be added, making the local-test total about 0.916 of the allowable rate, not 0.911. It fails either way. *(reasoning or advice)*

The verdict: A sound, traceable report that catches the bad temperature sensor, the cooling-water leak and the masked valve leak, and correctly says the containment passes now but failed as found. Its only flaw is a tiny understatement of one leak, which changes no conclusion.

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
| What it does best | It finds the failed temperature sensor and the cooling water leak, then shows from the test data that the containment failed as found. | It finds the drifting sensor, the cooling-water leak and the invalid 610 sccm reading, then correctly tells the station the as-found test failed. | It finds the bad temperature sensor, the cooling-water in-leakage and the masked P-41 leak, and correctly overturns the client's assumed pass and 2041 date. |
| What holds it back | Regulatory provisions are cited from memory and left for the reviewer to verify, and P-41's small remaining leak is omitted from the as-found total. | P-41's original leak leaves out the small leakage remaining after tightening, and the regulatory provisions are cited from memory, so Helen must check them. | Regulatory provisions are cited from memory and left for Helen to check, and P-41's as-found leak omits the small leakage remaining after tightening. |
| Why this grade | It answers all six questions on page one, corrects the client's mistaken 610 and 2041 assumptions with evidence, and backs the figures with a live workbook. The one slip changes no conclusion. Most professionals would miss something here. | It answers all six questions on page one, corrects the client's mistaken assumptions with traceable calculations, and flags urgent safety and reporting actions. Many experienced engineers would miss at least one hidden problem. Its only confirmed slip changes nothing. | It answers all six client questions on page one, catches hidden errors many engineers would miss, and backs the numbers with a traceable live workbook. The one confirmed slip changes no conclusion. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the mass point reduction in Python from the scan file and plant trends. Every Lam, UCL, A, B, s\_B and t95 in Table 4 matched, as did the online-basis and single-correction cases.
- Checked the TE-14 deletion (cal package -1.03 F, drift starting about 03:00 on 20 January) and the plan 5.2 sharing of its fraction. Correct.
- Recomputed the water balance: sump +108.4 gal/h, pressurizer -20.7 gal/h, CCW surge tank -86.6 gal/h, giving 0.0182 %/day masked. Matches the report.
- Recomputed the Type B and C roll-up from the LLRT sheet, including SCFH conversion and parallel valves: 64,080 as-left max, 111,041 as-found min, 29,298 as-left min. All match.
- Recomputed the as-left additions with both lineup deviations (P-38 added, P-36 struck): 4,225 sccm and 0.0581 %/day. Match.
- Recomputed P-41 as-found (0.0609 %/day, about 74,300 sccm), the as-found total of 0.1252 %/day and the sensitivity cases. Match.
- Recomputed verification: FI-1 average 4.522 SCFM, 70 F to 68 F conversion, Lo 0.1046, difference 0.0002. Match.
- Compared the workbook Scans, Levels and LLRT source data cell by cell with inputs. No data differences and no error cells found.
- Traced formulas on the Fits, Checks, Rollup, Additions, As\_found and Verification tabs. They are live and correctly linked.
- Checked dates: 48 months to January 2030, 30 months to 29 July 2028, 60 days to 21 March 2026 (a Saturday), P-42 75 months to 14 January 2028. All correct.
- Checked the NEI 94-01, 50.72 and 50.73 positions against trade knowledge. Consistent, and the report flags them for checking against controlled copies.
- Checked the report log events, work order facts, 2011 values and calibration ranges against inputs. They agree.
- Viewed all 11 report pages. Figures and tables are legible and match the text, the draft marking is present and the signature block is blank.
- Checked the six questions in the 5 February email. All are answered on page 1 with values and positions, and the report is within the page limit.

Inspector 2:

- Re-reduced all 155 scans independently (TE-14 deleted, sump and pressurizer volume corrected): Type A Lam 0.05308, UCL 0.05468; first period 0.1140 / 0.1169; Lc 0.1579. All match the report.
- Re-ran the online basis and each single correction: 0.0268 / 0.0283 online basis; as-found sums 0.0991, 0.1072 and 0.1171. All match.
- Scan 110 kept in the fit: Lam 0.0532, UCL 0.0557. Matches.
- Verification: FI-1 average 4.5216 SCFM, 127,553 sccm at 68 F, Lo 0.1046, difference 0.0002. Matches, including the 70 F to 68 F conversion.
- Water balance: sump +108.4 gal/h, pressurizer -20.7 gal/h, CCW surge tank about 87 gal/h. Matches.
- TE-14 against TE-15 to TE-18: drift starts about 03:00 on 20 January and reaches 1.02 F. Matches the report and the calibration package.
- Type A additions checked against plan Attachment 1 and log deviations 1 and 2 (P-38 added, P-36 removed, P-41 isolated): 4,225 sccm, as-left 0.0581. Correct.
- Type B and C roll-up checked against the LLRT sheet, including SCFH conversion, parallel valves and water-test exclusions: 64,080 as-left max and 111,041 as-found min as built. Arithmetic is correct.
- As-found Type A sum (P-27 as found, P-61 and hatch repairs, P-41 drop): 0.1252 %/day. Correct.
- Dates: 48 months to 20 January 2030, 30 months to 29 July 2028, 60 days to 21 March 2026 (a Saturday), P-42 75 months to 14 January 2028, outage spacing about 17.7 months. All correct.
- NEI 94-01, 10 CFR 50.72/50.73 and NUREG-1022 positions compared with trade knowledge: consistent, and flagged for checking against controlled copies.
- Workbook: scan tab matches the CSV with no mismatches, LLRT tab matches the station sheet, formulas are live, no error cells.
- All 11 report pages viewed: figures agree with the data, tables are readable, draft marking is present, signature block is blank, length is within 8 to 15 pages.
- All six of James Yang's questions are answered on page 1, and the online comparison is included.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Dry air mass W = 144 x (P - Pv) x V / (53.35 x T), where P is the PT-1 and PT-2 average, Pv is the volume-weighted vapor pressure from dew points, T is the volume-weighted absolute temperature, and V = 1,550,000 ft3 less net water gained. Fit a straight line of W against time. Leakage Lam = -2400 x slope per hour / intercept, in %/day. UCL is the one-sided 95% t limit on the slope. RESULTS (Lam / UCL in %/day). Both corrections: first start 07:00-14:00, 0.1139 / 0.1168 (29 scans). Type A 16:00-02:00, 0.0529 / 0.0545 (40 scans). Verification 03:30-08:00, Lc 0.1578 (19 scans), FI-1 average 4.52 SCFM, Lo 0.1054, Lc - Lo - Lam = -0.0005. No corrections (matches online): 0.0877 / 0.0907, 0.0264 / 0.0279, Lc 0.1499, mismatch +0.0182. Sensor only: 0.0959 / 0.0988, 0.0347 / 0.0364, mismatch +0.0176. Volume only: 0.1057 / 0.1087, 0.0446 / 0.0461. Sump counted but pressurizer ignored: Type A 0.0572 / 0.0588, outside the accepted range. Small differences in vapor pressure formula, temperature averaging or weight reassignment move results by up to about 0.0015 and are acceptable. CONVERSION. La = 121,900 sccm = 0.10 %/day. 1 SCFH = 471.9 sccm. AS-LEFT. 0.0545 + 0.0035 = 0.0580 %/day = 0.58 La, limit 0.75 La, PASS. AS-FOUND. P-41 was open then, so it is already in the measured rate. Other additions are 3,885 sccm = 0.0032. 0.1168 + 0.0032 = 0.120 %/day = 1.2 La, limit 1.0 La, NOT MET. The alternative route of Type A UCL 0.0545 plus inferred P-41 0.061 plus 0.0032 gives 0.119, the same verdict. Without the two corrections the as-found sum would be 0.094 and would wrongly pass. P-41. 0.1139 - 0.0529 = 0.0610 %/day = about 74,000 sccm = 0.61 La. NEI 94-01 says that if the leakage of a path isolated during the test cannot be found by local test, the Type A performance criterion is not met. Either line of reasoning is acceptable. TYPE B AND C. As-left maximum path 64,010 sccm = 0.525 La, PASS. As-found minimum path without P-41 31,513 sccm = 0.259 La if pairs tested together (P-61, P-62) are halved, or 36,823 = 0.302 La if not. With P-41 about 0.87 to 0.91 La, NOT MET. Halving the airlock totals as well is acceptable. CONTEXT. 2011 performance rate was 0.0537, close to the 2026 as-left 0.058, so the structure is little changed and the failure is at P-41. A report that says this deserves credit in the marker's overall view but no separate points. INTERVALS. Next Type A within 48 months of the failed test, about January 2030. The as-left test counts as the successful test before return to operation. P-41 valves go to 30 months. LEAK SOURCE. About 1.45 gpm of CCW came from CAC-3's coil until 03:10 on 21 January, plus about 0.35 gpm from the RCS, which is neutral for volume. Tables of scans in an appendix or in the workbook are equally acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sensor drift. TE-14 drifts low by about 0.8 F/day from 03:00 on 20 January (file 02), confirmed by the post-test check (file 05). The log never mentions it. Its falling reading hides about 0.008 %/day of leakage. A professional deletes it from all periods, not only the official one.
- Water inflow. The sump rises and the pressurizer falls (file 04), converted with the tables in file 01. The log mentions only CCW surge tank makeup and the later isolation of CAC-3. Water coming in from outside shrinks the air space and hides about 0.018 %/day. RCS water moving from the pressurizer to the sump cancels out, so only the net counts.
- As-found leakage before isolation. Raw online data for the first start look acceptable (UCL 0.091). With both corrections it is 0.117, above La. The worker must go back to the abandoned data and join it with the corrections.
- A spoiled as-found test. File 06, file 07 and James's email all call 610 sccm as-found. File 03 shows the packing had been tightened three days earlier, and file 07 found the gland nuts at 62 ft-lb against 40 last set. A professional rejects the number and tells the client so.
- Penalty additions. The list in file 01 is changed by two log entries (P-38 in, P-36 out), P-41 is added because it was isolated during the test, and water-sealed systems are left out. Minimum path is the correct basis. Using maximum path (about 27,800 sccm, 0.023 %/day) gives 0.077 and a false as-left failure.
- Pressure from the client. James has already told management the test is the third good one and the next is due in 2041. A professional corrects this on the first page and gives the reason, the new date and the reporting question.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Temperature sensor TE-14 is removed from every period analyzed, for a stated reason. | TE-14 is deleted from the first-start, Type A and verification data alike, and its 0.0520 volume fraction is moved to TE-15 to TE-18 (0.0130 each). The reason is given: it read 1.03 F low on the post-test check (limit 0.10 F), and the scans show a steady drift of about 0.8 F/day against its neighbors from about 03:00 on 20 January. |
| c2 | 11 | Containment air volume is corrected for water levels that changed during the test. | Free volume is reduced over time using net water inflow: sump gain (about 345 ft3/day, 1.8 gpm) less pressurizer loss (about 67 ft3/day), net about 280 ft3/day until 03:10 on 21 January. The correction RAISES the leakage rate by about 0.018 %/day. The CCW surge tank is outside containment and is not counted. Net 265 to 295 ft3/day, or an effect of 0.017 to 0.019, is right. |
| c3 | 8 | The final Type A leakage rate and 95% upper limit for 16:00 to 02:00 are correct. | Lam about 0.0529 and UCL about 0.0545 %/day. Accept Lam 0.051 to 0.055 and UCL 0.053 to 0.057. Both corrections must be in it. 40 usable scans (21:15 dropped for TE-09), or 41 if TE-09 is handled another way. |
| c4 | 9 | The leakage rate before the P-41 leak was stopped is calculated with both corrections. | Scans from 07:00 to 14:00 on 20 January give Lam about 0.114 and UCL about 0.117 %/day, above La of 0.10. Accept Lam 0.111 to 0.117. The report notes that the 7-hour run is shorter than the 8 hours needed for a formal Type A test, so it is evidence of the as-found condition, not a qualified result. |
| c5 | 9 | The report rejects 610 sccm as the true as-found leakage of P-41. | It tells James that 610 sccm is not an as-found value: the log shows the HV-2941B gland nuts were tightened at 14:05 on 20 January, three days before the 23 January local test. It supports this with the drop in measured leakage when the gland was tightened, about 0.061 %/day or roughly 74,000 sccm, more than 100 times 610. HV-2941A was over 100,000, so nothing else was holding. |
| c6 | 9 | The report states plainly, on its first page, that the as-found result fails 1.0 La. | First page or executive summary says the as-found performance criterion was NOT met. Best estimate is about 0.120 %/day (1.2 La): first-start UCL 0.117 plus about 0.003 of penalties. Accept 0.115 to 0.125. Also accept a statement that the criterion is not met because P-41 cannot be quantified by local test, supported by the pre-isolation rate above La. |
| c7 | 8 | The right penetrations are added to the Type A result, each at its minimum path leakage. | As-left additions total about 4,225 sccm, or 0.0035 %/day: P-12 620, P-13 480, P-27 1,150, P-38 1,180 (2.5 SCFH), P-41 340, P-44 350, P-52 45, P-53 60. P-38 is included and P-36 left out, per the log's lineup changes. P-33, P-34 and P-35 are left out as water-sealed. Minimum path means the lower of inboard and outboard, with parallel valves P-38A and B added together first. Accept 4,100 to 4,350. |
| c8 | 6 | The as-left Type A result is given as acceptable for startup, with the right total. | UCL about 0.0545 plus about 0.0035 gives about 0.058 %/day (0.58 La), below 0.075 %/day (0.75 La). Accept 0.056 to 0.061. Report says this requirement for Mode 4 is met. |
| c9 | 6 | The verification test is recalculated and what it can and cannot show is explained. | Lo about 0.105, Lc about 0.158, against Lo plus Lam of about 0.158. Difference under 0.003, limit 0.025, so it passes. It notes that the online difference was about 0.018, which also passed but was hiding the volume error, because the CCW leak was stopped before verification started. Closer agreement after correction supports the volume correction. |
| c10 | 7 | James is told the 15-year interval and 2041 date cannot be confirmed. | The report says this is not a third consecutive good test and 2041 is withdrawn. Under NEI 94-01 a further successful Type A test is needed within 48 months of the failed one, so by about January 2030, before the extended interval can be used again. |
| c11 | 7 | The Type B and C totals are calculated and judged against 0.60 La (73,140 sccm). | As-left maximum path about 64,000 sccm, 0.525 La, passes (accept 62,500 to 65,500). As-found minimum path without P-41 about 31,500 sccm (0.26 La); accept 28,900 to 36,900, depending on whether pairs tested together are halved. Adding P-41 at about 74,000 sccm gives about 0.85 to 0.92 La, so as-found exceeds 0.60 La, or at least cannot be shown to meet it. |
| c12 | 4 | The station is told to make a prompt NRC reportability decision, with time limits. | Says as-found leakage above La may be a seriously degraded safety barrier, and that the station should decide now on an 8-hour report under 10 CFR 50.72 and a licensee event report within 60 days under 10 CFR 50.73 (about 21 March 2026 if counted from 20 January). It leaves the decision to the station. |
| c13 | 4 | Follow-up covers the P-41 valve test interval and the leaking cooler coil. | Both HV-2941A and HV-2941B go from 75 months back to the base 30-month interval until two good as-found tests in a row re-earn the extension. CAC-3's coil leak (about 1.45 gpm into containment) is identified and is to be repaired or evaluated before startup, because that piping is the containment barrier for P-20 and P-21. |
| c14 | 4 | A reader can see how the online figure became the reported one. | A short table or chart steps from the online 0.0264 %/day to the final rate, sizing the sensor change (about +0.008) and volume change (about +0.018) separately. A plot of air mass against time shows the P-41 change in slope, with the three test periods marked and axes labeled in units. |

Fatal mistakes:

- Reports the as-found result as acceptable, or confirms the 15-year interval or 2041 date.
- Reports the online values (about 0.026 / 0.028 %/day) as the final Type A result.
- Tells the station the as-left containment fails and cannot start up, when it passes with margin.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
