# Recommend measures to contain reactor fuel failures

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › demanding assignment for O\*NET task 5386

> **O\*NET task:** Recommend preventive measures to be taken in the handling of nuclear technology, based on data obtained from operations monitoring or from evaluation of test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate a nuclear plant's fuel leak test data and recommend which control rods, power limits and schedule changes will stop the damage getting worse. |
|:---|:---|
| Employer (invented) | Fairmount Fuel Reliability, LLC, Philadelphia, PA |
| To hand over | Word memo of up to four pages and a supporting Excel workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **25 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, 19 minutes; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Pamela Novak <pnovak@fairmountfuelreliability.com>  
> **To:** Noah Ruiz <nruiz@fairmountfuelreliability.com>  
> **Date:** Friday, December 11, 2026, 11:40 AM  
> **Subject:** Conoy Creek U1: fuel failure evaluation and preventive measures, due Monday noon
>
> Noah,
>
> Conoy Creek finished their power suppression test on Monday and Chidi Meyer wants our independent evaluation. He takes it to his plant manager on Tuesday at 08:00. The whole file is in the folder: his email, the vendor's position, chemistry, the test log with both monitor files, power history, core data, simulator cases, the 90 day plan, their fuel integrity procedure and the condition reports.
>
> I need two things from you by noon Monday.
>
> 1. A memo to Chidi, Word, four pages at the most including tables. It goes out under my name, so write it to be signed. Open with what they should do on Tuesday. Then tell him what has failed, where it is, how sure we are, and what measures keep it from getting worse or happening again. Answer all four of his questions. Name rods, notches, power levels, rates, dates and case numbers. "Consider limiting" is not a recommendation.
>
> 2. An Excel workbook behind it. Every tested rod with its response, the release rates by sample, and the comparison of the cases you looked at. His people will check our arithmetic, so leave the formulas live where you can and show any adjustment you make to the data.
>
> Some ground rules. Where we agree with the vendor, say so in a line. Where we don't, show the number that decides it. If you recommend a derate, say how long it lasts and what it costs him. Don't hand him a menu.
>
> Use only the cases Amy Ford has already run. Nobody at the site can answer questions over the weekend, so if you have to assume something, state it in the memo and move on.
>
> I will read every line of this before it goes. Please don't make me find a mismatch between the memo and the workbook.
>
> Pam
>
> Pamela Novak  
> Principal, Fairmount Fuel Reliability, LLC  
> Philadelphia, PA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_email\_C\_Meyer\_2026-12-10.eml](inputs/01_email_C_Meyer_2026-12-10.eml) · email, 2 KB
- [02\_email\_K\_Kealoha\_vendor\_position.eml](inputs/02_email_K_Kealoha_vendor_position.eml) · email, 2 KB
- [03\_CC1-C19\_offgas\_and\_coolant\_chemistry.xlsx](inputs/03_CC1-C19_offgas_and_coolant_chemistry.xlsx) · Excel workbook, 14 KB
- [04\_PST-19-01\_rod\_log.xlsx](inputs/04_PST-19-01_rod_log.xlsx) · Excel workbook, 14 KB
- [05\_PST\_PPC\_pretreat\_1min.csv](inputs/05_PST_PPC_pretreat_1min.csv) · CSV table, 138 KB
- [06\_PST\_HPGe\_4min.csv](inputs/06_PST_HPGe_4min.csv) · CSV table, 86 KB
- [07\_CC1-C19\_power\_history\_hourly.csv](inputs/07_CC1-C19_power_history_hourly.csv) · CSV table, 217 KB
- [08\_CC1-C19\_core\_data.xlsx](inputs/08_CC1-C19_core_data.xlsx) · Excel workbook, 42 KB
- [09\_CC1-C19\_predictor\_cases.xlsx](inputs/09_CC1-C19_predictor_cases.xlsx) · Excel workbook, 88 KB
- [10\_CC1\_90-day\_plan\_rev4.xlsx](inputs/10_CC1_90-day_plan_rev4.xlsx) · Excel workbook, 7 KB
- [11\_NF-AP-412\_rev9\_fuel\_integrity.pdf](inputs/11_NF-AP-412_rev9_fuel_integrity.pdf) · PDF, 5 KB
- [12\_condition\_report\_extract.pdf](inputs/12_condition_report_extract.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Conoy\_Creek\_U1\_fuel\_failure\_memo.docx](output/Conoy_Creek_U1_fuel_failure_memo.docx) · Word document, 229 KB
- [Conoy\_Creek\_U1\_PST-19-01\_workbook.xlsx](output/Conoy_Creek_U1_PST-19-01_workbook.xlsx) · Excel workbook, 459 KB

Conoy\_Creek\_U1\_fuel\_failure\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Conoy_Creek_U1_fuel_failure_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Conoy_Creek_U1_fuel_failure_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Pam,
>
> The memo to Chidi (three pages, ready to sign) and the Excel workbook are done. Each figure I calculated for the memo is listed on the workbook's "Memo numbers" sheet, linked to its source.
>
> **There are two failures, not one**
> - The vendor has the first right: the 22-39 cell, most likely bundle 23-40.
> - They missed the second, in the 42-19 cell, most likely bundle 41-18. It is still at notch 48 at full power.
> - They missed it because the gamma spectrometer laptop ran 17 minutes ahead of the plant computer. The largest Xe-133 peak was filed under 18-43 but belongs to 42-19.
>
> **What Chidi should do**
> - **Tuesday by 10:00:** go to 95% power, then insert 42-19 (case P-09).
> - **December 19-20:** move the January sequence exchange into the valve testing window and run case P-23 at 99%, 1,170 MWe. P-23 meets every limit and still makes 1,150 MWe.
> - **Cost:** net \$0.72M to February 20, against \$24.3M for a forced outage this winter.
> - **April:** open the vessel, sip eight bundles and discharge the leakers.
>
> **Check these before you sign**
> 1. **No case covers February 20 to April 10.** P-23 runs out at about midnight on February 20, so the last eight days of the capacity commitment depend on a new case. The memo asks Amy Ford for it by January 29.
> 2. **The April case rests on our assumption about derate.** It assumes that, without discharge, half the patterns to 2028 would run at 99% and half at 95%. If all ran at 99%, April pays only if the chance of a forced outage is above 40%. The memo says so.
> 3. **Some numbers are my judgment:** the confidence percentages, the 2% per hour ramp limit and the watch triggers. The basis for the limit and the triggers is in the workbook.
> 4. **The memo is blunt about site practice.** The October 18 return ran at 6.6% per hour against their 3% limit and very likely caused the second failure. Their offgas results have also read low since October 22: December 2 was 15,227 uCi/s, not 8,880.
> 5. **I changed five rods in their scram time sample.** The site needs to confirm that none of the replacements was in the June 7 sample, because that list is not in the file.
>
> If Xe-133 is still above 1,500 uCi/s on the morning of December 18, we may have the wrong second cell. The memo tells them to hold the exchange and call us, so someone here should be reachable that day.
>
> Noah
>
> Files are in output/:
> - Conoy_Creek_U1_fuel_failure_memo.docx
> - Conoy_Creek_U1_PST-19-01_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It finds the second leak the vendor missed, gives dated instructions that meet the plant's limits, and answers all four questions. The small cost omission and loose wording would not change any decision on Tuesday.
- **Nothing** (the middle answer). It finds the second leak the vendor missed, picks operating plans that meet every limit, and answers all four questions with checkable figures. The known slips are small side details and would not change any decision on Tuesday.
- **19 minutes**. The diagnosis, recommended settings, plan changes and main cost figure hold up and answer all four questions. One secondary cost total is understated and one technical description contradicts the workbook, which the signer expressly asked to avoid.
  - Add the cost of the longer February 20-21 power reduction, roughly \$0.2M, to the \$1.47M April total in the workbook and memo, or state that it is excluded. (15 minutes)
  - Correct the memo's description of the second leak as "mostly Xe-133"; the workbook shows that gas is unusually high but only about 20% to 30% of the activity. (4 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Add a line to the workbook's cost sheet for the longer February 20-21 power cut, less the shorter one already planned, then update the April 10 total in the memo.
- **25 minutes** (counts). Add the extra lost output from the longer February 20-21 power reduction, less the shorter one already planned, to the cost sheet, then update the April 10 total in the memo.
- **25 minutes**. Work out the extra lost output from the longer February 20-21 power reduction, add it to the workbook's cost sheet, and update the \$1.47M total in the memo.

### Confirmed mistakes

Mistakes that matter:

1. The \$1.47M net cost to April 10 leaves out the longer February 20-21 power reduction the memo itself orders. Net of the shorter one already planned, that adds roughly \$0.2M. The memo should include it or say it is excluded. *(fact or figure)*

Slips that would do no harm:

1. The memo holds 95% power until 22:00 on December 19 but also starts testing at 60% at 22:00. The reduction takes over four hours, so it must begin around 17:40. The memo never says so. *(reasoning or advice)*
2. The memo describes the second leak as 'mostly Xe-133'. The workbook shows that gas is only about 20% to 30% of the activity. It is unusually rich in Xe-133, which still supports the finding of a second, tight leak. *(fact or figure)*
3. The memo says one workbook sheet links every calculated number to its source. The '31 days without a power change' used as evidence for debris damage is not there or elsewhere in the workbook, though the figure is correct. *(wording)*

The verdict: The memo correctly finds the second fuel leak the vendor missed and gives a firm, costed plan that meets the plant's limits. Its cost to April is about \$0.2M too low because it omits a February power reduction; the other slips are minor.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It finds the second failed cell the vendor missed by correcting the spectrometer clock, then picks the only cases that suppress both and meet limits. | It finds the second failed cell the vendor missed by correcting the clock error, then chooses the two simulator cases that meet every limit. | It finds the second failure the vendor missed by correcting the spectrometer clock, then picks the simulator cases that suppress both cells within limits. |
| What holds it back | The \$1.47M net cost to April leaves out about \$0.2M for the longer February power reduction the memo itself orders. | The net cost to April 10 leaves out about \$0.2M for the longer February power reduction the memo itself orders. | The net cost to April 10 leaves out roughly \$0.2M for the longer February power reduction the memo itself calls for. |
| Why this grade | It catches hidden traps in the data, answers all four questions with firm dates, rods and case numbers, and backs them with a live workbook. The cost omission and wording slips do not change any decision. | It catches the hidden second leak, the bad clock and the under-reported gas readings, and answers all four questions with exact rods, dates and costs. The cost omission is small and changes no decision. Most professionals would miss something bigger. | It reaches the right diagnosis and a workable, dated plan, answers all four questions in three pages, and backs them with live calculations. The cost omission is small beside the decision and changes no recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed gross and Xe-133 response for all 137 rods from the raw monitor and HPGe files, with the 17 min clock, 4.5 min transport and flow corrections. 22-39 falls about 55-56%, 22-43 about 22-23% and 26-43 about 10%. Xe-133 rises about 61% on 42-19, 26% on 38-19, 24% on 42-15 and 13% on 38-15. This agrees with the memo.
- Checked every Xe-133 reading more than 10% above the median. All trace to 42-19, 38-19, 42-15 or 38-15, or to the decay tail of the 42-19 peak. The 18-43 relabelling is right.
- Recalculated all 50 offgas samples. Every corrected sum matches the workbook (12/2 = 15,227, 12/11 = 5,547). Five samples reported below 8,000 were above it, as stated.
- Compared the raw 1-min and 4-min data in the workbook with the input files: no differences in the gross reading, offgas flow or Xe-133 columns. No error cells in the workbook.
- Checked all 25 predictor cases for limits and for LHGR reduction in both cells. P-09 is the passing B2 case with the smallest derate, and P-23 is the only passing A1 case. The percentages for P-02, P-08, P-11, P-18 and P-22 are right.
- Checked the largest LHGR rise at the exchange (P-23 over P-09): 2.71 times, in the 34-23 cell. Matches the memo.
- Checked the exposure timeline: 6,624 MWd/MTU at 12/19 22:00, and 8,200 reached at about 23:38 on 2/20. Matches.
- Checked ramp rates against the hourly history: June 2.39%/h, October 6.64%/h with a 6.85% peak hour. No power change from 7/11 to 8/11. Matches.
- Checked the costs: \$382k, \$50k, \$1.03M, \$744k, \$24.3M, \$11.2M, \$18.6M, \$3.8M, \$19.2M, and 40% break-even. The arithmetic is right. The cost to April 10 leaves out the February downpower.
- Checked the 12/19-20 schedule (5 + 9 + 3 = 17 h of 18) and the scram sample swaps. The replacement rods are at 48, none is beside a failed cell, and the count stays at 19.
- Checked the procedure citations, CR numbers, dates and the 17 days late figure against the PDFs. All correct.
- Looked at the three memo page images. All are legible, the figure matches the data, and the memo is within the four-page limit.

Inspector 2:

- Recalculated all 50 grab samples (flow, 4.5 min transport, count-start decay correction): 12/2 = 15,227, 12/11 = 5,547, and five samples wrongly reported below 8,000. All match.
- Compared the HPGe (874 rows), PPC (3,541 rows), rod log and suspect-bundle LHGR tables in the workbook with inputs/. No transcription differences.
- Checked rod responses after the 17 min clock, transport and flow corrections. The 42-19, 38-19, 42-15 and 38-15 ranking holds for transport times from 2 to 8 min. The 38-35 false lead is confirmed.
- Checked cesium ratios and the exposure lookup (40.7 and 25.5 GWd/MTU) and the bundle IDs, corners and exposures. All correct.
- Screened the 25 cases against 65% LHGR reduction and 0.970. P-09 and P-23 are the right choices, and the reasons for rejecting P-08, P-11, P-18 and P-22 are correct.
- Checked the exposure timeline (6,624 at 12/19, 8,200 reached late 2/20), the 12/19-20 window (17 of 18 h), scram sample replacements and notches. The arithmetic is correct.
- Checked October, June, July and December ramp rates against the hourly history. 6.64%/h average and 6.85% peak in October are confirmed.
- Recalculated the costs: \$382k, \$50k, \$1.03M, -\$744k, \$0.72M, \$11.2M, \$24.3M, \$18.6M and the 40% break-even all reproduce. The April 10 total leaves out the February exchange.
- Read the memo page images and figure: three pages, legible, and the figure matches the workbook. Memo and message figures agree with the workbook, apart from the 'Mostly Xe-133' wording.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER. Fuel rods leak radioactive gases into the reactor's steam. Inserting a control rod next to a leaking bundle lowers its power and its leak. Rods are named by position (column-row). Notch 00 is fully in, 48 fully out. Each rod sits among four bundles (NE, NW, SE, SW). RELEASE RATES. Rate = concentration x flow in scfm x 471.95. Samples after 10/22/2026 must first be multiplied by exp(lambda x time from sampling to counting). For rates at the reactor vessel, add back 4.5 min of decay. Sum-of-six is then decayed to 30 min from the vessel. Corrected values, uCi/s: 10/14 7,810; 10/19 8,800; 10/28 11,670; 11/18 13,970; 12/2 15,230; 12/8 5,480; 12/9 5,610; 12/10 5,650; 12/11 5,550. Reported: 12/2 8,880; 12/8 to 12/11 4,100, 4,140, 3,990, 3,910. Xe-133 at vessel: 300 on 10/14, 614 on 10/19, 1,132 on 10/21, 1,801 on 10/28, 1,946 on 12/2, about 1,640 to 1,740 after suppression. Xe-138: 13,260 on 10/14, 15,150 on 10/28, 22,530 on 12/2, about 5,200 after suppression. Slope of log(rate/yield) against log(decay constant), background removed: about 0.50 in mid-August, 0.60 on 10/14, 0.33 to 0.35 at the end of October, 0.39 on 12/2, 0.13 after suppression. Without background removal the slopes are only about 0.01 to 0.04 higher, which is acceptable. Pre-August sum-of-six was about 420, so tramp uranium cannot explain the present 5,550. TEST RESPONSES. Gross monitor (times flow), change with rod in: 22-39 -58%, 22-43 -23%, 26-43 -11%, 18-43 -5%, 26-35 -5%, 22-35 -4%, 18-39 -4%, 26-39 -4% (it started at notch 08). Xe-138 fell about 74% on 22-39. Xe-133 after withdrawal, averaged 12 min, clock corrected: 42-19 +45% (single-spectrum peak about +70%), 42-15 +18%, 38-19 +15%, 38-15 +6%, all others within about 5%. Other averaging windows give somewhat different percentages. The ranking is what matters. CESIUM. Subtract the pre-August averages of Cs-134 and Cs-137. September to mid-October ratio is about 1.18, read from the curve as about 41 GWd/MTU, which fits 23-40 (41.2) and 21-38 (40.6), and geometry selects 23-40. December 9 to 11 ratio is about 0.78, about 25 GWd/MTU, which fits 41-18 (24.7) and 43-20 (24.1), and geometry selects 41-18. Late November samples mix both leakers (about 1.03) and should not be read as one bundle. CASES. Reduction in peak LHGR against P-01, required 65%: P-02 23-40 68%, 41-18 none. P-08 68% and 68% but MFLCPR 0.991. P-09 69% and 69%, MFLCPR 0.954, passes. P-10 41-18 only 7%. P-11 23-40 61%. P-12 70% and 70% at 90% power, passes, 1,060 MWe. P-18 (issued A1) 35% and 3%. P-19 60% and 3%. P-22 60% and 69%. P-23 68% and 69%, MFLCPR 0.961, 1,170 MWe, passes. P-07 also has both rods in, as mates, and is equivalent to P-12. SCHEDULE. Go to P-09 on 12/15 at 10:00 until the 12/19 22:00 window. Exposure was 6,410 on 12/11 06:00 and grows about 25.4 per day at full power and 24.1 at 95%, giving about 6,515 on 12/15 and 6,620 on 12/19 (minimum 6,575 is reached about 12/17). Rod moves 9 h + scram testing 5 h + optional MG brushes 3 h = 17 h of 18 h, with valve testing in parallel. A 1% per hour return from 60% reaches 99% in about 39 h, about 12/22, before the new year. One low-power period replaces four. COSTS. P-09 loses 61 MWe: 4.5 days = 6.6 GWh = \$0.38M; until 1/16 = 32.5 days = 47.6 GWh = \$2.76M, and 1,121 MWe is 29 below the commitment from 1/1. P-23 loses 12 MWe, about \$1.8M from 12/22 to 4/10, and about \$3.8M from 4/19/2027 to 3/4/2028 at \$41. Adding fuel removal in April: 1,182 x 24 x 7 x \$41 = \$8.1M + \$3.1M = \$11.2M. Forced outage: \$14.0M + \$4.6M = \$18.6M after 3/31, or \$19.7M + \$4.6M = \$24.3M before. ACCEPTABLE ALTERNATIVES. Either answer on the April scope earns full points if firm, costed and covering both cells. Break-even is near a 40% chance of a later forced outage: (11.2 - 3.8) / 18.6. Keeping the January exchange date with P-23 and stating the shortfall is sound but second best, scored under c8 as partial. It does not affect c7. Treating all four bundles of a cell as suspect leads to the same cases, so c6 and c7 can be earned in full even if c3 or c4 is missed. Cause of the second failure must be stated as likely, not certain: the fuel has not been inspected. Where the memo and workbook disagree, mark the memo.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Second leaker hidden from the gross monitor. It shows only in the Xe-133 column of file 06, on withdrawal of 42-19. The HPGe laptop ran 17 minutes fast (last shift notes in file 04), so as stamped the rise lands on the next test, 18-43, which lies diagonal to 22-39 and seems to back the vendor. A professional aligns the clock, allows for gas transport, normalizes for offgas flow, then checks that neighboring rods agree.
- The October activity rise looks like the old defect opening. Expert knowledge says an opening defect raises short-lived gases and the release slope. Here Xe-133 rose alone and the slope fell. The decay correction was also lost after 10/22 (file 03, Lab notes), which depresses Xe-138 and muddies the evidence until it is restored.
- Rod 26-39 hardly responded in the test because it was already at notch 08 (files 04 and 08). Taken at face value it points away from the northeast corner. It is in fact next to the leaking bundle, so pulling it (P-11, P-22 and the issued A1 target) raises that bundle's power and fails the 65% criterion in file 11. The bundle LHGR sheet in file 09 shows this only to someone who knows which bundle, or who checks all four bundles of the cell.
- Suppressing both cells at full power breaks the thermal limit, and 95% power misses the 1,150 MWe commitment from January 1. Bringing the exchange forward to the December 19 window with P-23 resolves it. That needs the case validity range (file 09), the exposure history (file 07), the plan hours (file 10) and the client's email (file 01) together.
- The 10/18 power increase broke the plant's own 3% per hour limit. No condition report says so. It appears only by comparing the hourly history (file 07) with the procedure (file 11) and the rod move list (file 08).
- Decoy: offgas flow dropped about 22% during the 38-35 test on 12/6, raising all measured concentrations. Multiplying concentration by flow removes the bump. 38-35 is not a leaker.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds a second leaking location, at control rod 42-19, from the Xe-133 test data. | States there are two leakers: one at rod 22-39 and a second at rod 42-19. Evidence: Xe-133 jumps when 42-19 is withdrawn (about +70% at peak, roughly +45% averaged over 12 minutes), while gross activity barely moves (under 2%). The HPGe clock is shifted back 17 minutes and gas transport of about 5 to 8 minutes is allowed for. Smaller Xe-133 rises appear at neighbors 42-15 and 38-19. |
| c2 | 7 | Uses the gas chemistry to show October was a new, tight failure and not the August one worsening. | Gives numbers for at least two of these: (a) Xe-133 release rose about six-fold, near 300 to near 1,800 uCi/s, from 10/14 to 10/28 while the short-lived gases kept their earlier slow trend; (b) the log-log release slope fell from about 0.6 to about 0.35, when an opening defect would push it up; (c) with 22-39 in, Xe-138 fell about 77% but Xe-133 only about 13%. Concludes a second, tight defect. |
| c3 | 7 | Identifies the first leaker as bundle 23-40, in the northeast corner of the 22-39 cell. | Names 23-40 (ID KRC306, about 41 GWd/MTU). Uses the strong responses at 22-43 (about -23% gross) and 26-43 (about -11%), explains that 26-39 responded weakly (about -4%) only because it started the test at notch 08, and cites the early autumn cesium ratio, about 1.18 after background subtraction, as matching about 41 GWd/MTU. |
| c4 | 7 | Identifies the second leaker as bundle 41-18, in the southwest corner of the 42-19 cell. | Names 41-18 (ID KRD582, 24.7 GWd/MTU). Uses Xe-133 rises at 42-15 (about +18%) and 38-19 (about +15%), and the cesium ratio of about 0.78 (0.76 to 0.84) from the December 9 to 11 samples after background subtraction, which reads about 25 GWd/MTU (23 to 28). |
| c5 | 5 | Corrects the sum-of-six values after October 22 for decay between sampling and counting. | Finds that results after 10/22 are stated at count time and corrects them. Gives about 15,200 uCi/s on 12/2 (reported 8,880) and about 5,500 to 5,650 for 12/8 to 12/11 (reported about 3,900 to 4,150), within 5%. Places the unit in Action Level 1 now, far below the 240,000 Technical Specification limit. |
| c6 | 11 | Recommends case P-09 for Tuesday: rods 22-39 and 42-19 both fully in, power cut to 95%. | Names P-09: both rods at notch 00, 95% power, 1,121 MWe, MFLCPR 0.954. Rules out with a reason P-08 (100%, MFLCPR 0.991 exceeds 0.970), P-10 (42-19 at notch 16, only about 7% reduction in 41-18) and P-11 (withdraws 26-39, so 23-40 falls only 61% against 65% required). |
| c7 | 11 | Rejects the issued A1 exchange target and replaces it with case P-23, keeping rod 26-39 at notch 08. | States that the issued target pulls 22-39 from 00 to 12 and pulls 26-39, next to leaking bundle 23-40, from 08 to 48. Requires P-23: 22-39 and 42-19 at 00, 26-39 held at 08, 99% power, 1,170 MWe, MFLCPR 0.961. Shows P-22 fails because 23-40 is only about 60% below its pre-test value. |
| c8 | 8 | Moves the sequence exchange into the December 19 to 20 low-power window so the derate ends before January 1. | Moves it and checks feasibility: cycle exposure about 6,620 MWd/MTU on 12/19, above the 6,575 minimum; 9 h of rod moves plus 5 h of scram testing fit in 18 h. Notes that waiting until 1/16 leaves the plant 29 MWe short of the 1,150 commitment from January 1. Gives the derate cost: about \$0.4M to 12/19 against about \$2.8M to 1/16. |
| c9 | 6 | Changes the other plan lines to spare the leaking fuel from rod moves and power swings. | All three: cancels the December 24 to 27 load reduction; takes 22-39 and 42-19 out of the scram time sample and substitutes rods so the sample stays at 19 or more, also dealing with neighbors 22-43 and 42-15; does the February MG set brush work in the December window or the April outage, not as a separate power cut. |
| c10 | 5 | Sets a numeric power-increase rate for failed fuel that is slower than the plant's normal 3% per hour. | Gives a rate between about 0.5% and 2% of rated power per hour above roughly 60 to 80% power, with at least one hold or an offgas check before going on, and applies it to the December return to power. Explains that fast power rises strain the cladding or worsen failed rods. |
| c11 | 6 | Tells the client which of its own practices contributed, starting with the October 18 power increase. | States that the 10/18 return to power ran at about 6.4 to 6.9% per hour above 70% against the 3% limit, that 42-19 had just been withdrawn from 08 to 48, and that pellet-cladding interaction is the likely but unproven cause of the second failure. Accepts debris as likely for August. Also notes that Action Level 2 was first exceeded 10/19, about a month before the condition report. |
| c12 | 6 | Gives a firm answer on adding fuel removal to the April outage, with costs, before the January 15 freeze. | Says yes or no, or yes to preparing it with a dated decision trigger, and supports it with roughly correct figures: adding it costs about \$11.2M (7 days at \$41/MWh plus \$3.1M); a forced outage costs about \$18.6M after March 31 or \$24.3M before. Names the bundles or cells to inspect, including the 42-19 cell. |
| c13 | 5 | Sets numeric monitoring triggers that would catch a change in either leaker, with an action for each. | Sets at least three triggers with numbers and actions. One must be on Xe-133 alone or its ratio to a short-lived gas, set from the post-suppression baseline (Xe-133 about 1,700 uCi/s). Others may be sum-of-six, iodine (DEI-131), Np-239 or cesium. States sampling daily for a week after each rod change. |
| c14 | 5 | Memo can be signed as is: decision first, four pages or fewer, and figures match the workbook. | The Tuesday actions come in the opening lines with rods, notches and power. All four client questions are easy to find. Confidence is stated for each leaker. Five figures sampled from the memo all match the workbook, which lists all 137 tested rods and has live formulas. |

Fatal mistakes:

- Recommends withdrawing rod 22-39 from notch 00 before the leaking bundle is removed, including accepting the A1 target as issued with 22-39 at notch 12.
- Places the main August leaker in a cell other than 22-39.
- Recommends steady operation in a case that breaks the 0.970 thermal limit, such as P-08 or P-13 at 100% power.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
