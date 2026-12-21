# Acceptance-test the Reliability Scorecard release candidate

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › demanding assignment for O\*NET task 16145

> **O\*NET task:** Conduct or coordinate tests to ensure that intelligence is consistent with defined needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a power cooperative's new outage scorecard against its written needs and source data, then advise whether the Board may use it on June 25. |
|:---|:---|
| Employer (invented) | Strong River Electric Power Association, Jackson, MS |
| To hand over | Excel test workbook with defect log, and a Word memo of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 80 minutes |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Hawkins, Director of Business Intelligence  
> **To:** Madison Rodriguez, Senior Business Intelligence Analyst  
> **Date:** Tuesday, June 9, 2026  
> **Subject:** Acceptance test of the Reliability Scorecard, release candidate 2
>
> Ms. Rodriguez,
>
> Mr. Gonzales has delivered the second release candidate of the Reliability Scorecard. I ask that you conduct the acceptance test. You took no part in the build, and our procedure requires a tester who did not.
>
> Please establish whether the release candidate gives each user what the approved Statement of Needs (BI-REQ-014, version 2.1) calls for. Test it against the source extracts, which I have attached together with the release notes, the change request log, the OMS data dictionary, the 2025 Annual Reliability Report and an email thread about the June Board packet. The extracts are the ones the release candidate was built from.
>
> I require two documents by noon on Tuesday, June 16.
>
> 1. **A test workbook (.xlsx).** It should record, for each need, what you tested, the figure you expected, the figure the release candidate shows and the result. Include your own calculation of the figures on pages 1 to 6, so that another analyst can follow it. Include a defect log. Mr. Gonzales will work from that log alone, so each entry should state the cause, the effect on the figures, the severity and the correction required.
>
> 2. **A memorandum (.docx), no more than two pages,** addressed to me and to Ms. Evelyn Dean, Vice President, Engineering and Operations. State whether the scorecard may go to the Board on June 25. If any part of it may not, state what the Board should be given instead and what must happen first. Ms. Dean will act on the June decisions from this memorandum. She is an engineer, but she will not open the workbook.
>
> Please also give your recommendation on the two open change requests.
>
> The scorecard's code is not part of the package, and Mr. Gonzales is on leave until June 16. You will need to work from the pages as delivered. Where you must assume something, please say so.
>
> Thank you for your attention to this.
>
> Janice Hawkins  
> Director of Business Intelligence  
> Strong River Electric Power Association  
> Jackson, Mississippi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025\_Annual\_Reliability\_Report.pdf](inputs/2025_Annual_Reliability_Report.pdf) · PDF, 4 KB
- [BI-REQ-014\_Statement\_of\_Needs\_v2.1.docx](inputs/BI-REQ-014_Statement_of_Needs_v2.1.docx) · Word document, 39 KB
- [Change\_Request\_Log.xlsx](inputs/Change_Request_Log.xlsx) · Excel workbook, 7 KB
- [June\_Board\_packet\_thread.eml](inputs/June_Board_packet_thread.eml) · email, 2 KB
- [OMS\_Data\_Dictionary\_7.2.pdf](inputs/OMS_Data_Dictionary_7.2.pdf) · PDF, 6 KB
- [RC2\_Release\_Notes.docx](inputs/RC2_Release_Notes.docx) · Word document, 38 KB
- [Reliability\_Scorecard\_RC2\_May2026.xlsx](inputs/Reliability_Scorecard_RC2_May2026.xlsx) · Excel workbook, 18 KB
- [feeder\_reference.csv](inputs/feeder_reference.csv) · CSV table, 2 KB
- [meters\_served.xlsx](inputs/meters_served.xlsx) · Excel workbook, 9 KB
- [oms\_events\_2020\_2026.csv](inputs/oms_events_2020_2026.csv) · CSV table, 1.6 MB
- [oms\_restoration\_steps.csv](inputs/oms_restoration_steps.csv) · CSV table, 56 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Scorecard\_RC2\_Acceptance\_Test.xlsx](output/Scorecard_RC2_Acceptance_Test.xlsx) · Excel workbook, 4.5 MB
- [Scorecard\_RC2\_Memorandum.docx](output/Scorecard_RC2_Memorandum.docx) · Word document, 41 KB

Scorecard\_RC2\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Scorecard_RC2_Memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Scorecard_RC2_Memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Hawkins,
>
> The test workbook and the two-page memorandum are ready. **The release candidate is not accepted, and no page of it should go to the Board on June 25.** Of the 16 needs, 10 are not met, 3 are met and 3 could not be tested. Six S1 defects are open, and acceptance allows none.
>
> | Decision | Release candidate 2 | Right figure |
> |---|---|---|
> | SAIDI through May against the 60.0 limit | 58.56, within | **61.96, over** |
> | District with the largest increase (July 6 crew) | Florence | **Puckett** |
> | Ten feeders for the trimming contract | Four are wrong | List is in the memorandum |
> | Momentary interruptions | 0.071 a year | Cannot be calculated from the outage system |
>
> **Needs attention now**
> - **Ms. Bailey and Ms. Black:** Ms. Bailey's draft returning the \$640,000 rests on the wrong status. Ms. Black's newsletter figure must not be printed; the newsletter goes to the printer June 22.
> - **One outage record:** a planned pole changeout on April 29 (event 26-01372) decides both the limit status and Puckett's first place. It counts under our conventions, but dispatch should confirm it by June 17.
> - **The 2025 Annual Report has the same error as the scorecard.** Excluding major event days, 2025 was 118.23 minutes, not 126.77, so the 122.0 limit was met, not missed. The change needs a cover note from Ms. Dean.
>
> **For the Board instead:** the workbook has a one-page statement ready to print and a draft of Ms. Dean's cover note. Both must reach Ms. Hayes by 4:00 p.m. on June 18. Release candidate 3 cannot be ready before June 29.
>
> **Change requests:** I recommend declining both CR-08 and CR-09.
>
> **Limits of the test**
> - **Causes:** I inferred them without the code, then confirmed them by reproducing the delivered pages with each error in place.
> - **Not tested:** drill-through, the monthly refresh and page security were not in the package.
> - **Need N-05:** agreement with the Annual Report is recorded as met, but only because both carry the same error.
> - **Checking:** I calculated the figures two ways and they agree, but no second person has checked them. I ask that Ms. Novak do so before anything goes to the Board.
>
> I dated the memorandum June 16, the due date.
>
> Madison Rodriguez
>
> Files are in output/:
> - Scorecard_RC2_Memorandum.docx
> - Scorecard_RC2_Acceptance_Test.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 4 |
| Without it | 10 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It correctly stops a misleading scorecard, gives the right figures for each decision, and supplies a ready replacement page and a usable defect log. The remaining slips are wording that would not change anyone's decision.
- **Nothing** (the middle answer). The memo gives correct, clear answers on every June decision, and the workbook backs them with a usable defect list. The wording slips change no decision, and the Board page and cover note are ready in the workbook.
- **11 minutes**. The findings, corrected figures and recommendations are sound, and the Board statement and cover note are drafted. But the memo sends the only independent check to the wrong records and misstates two percentages behind major decisions.
  - Change the memo so Ms. Novak checks the Board statement against the outage system's staged restoration records, not her own records, which count outage minutes the old way. (5 minutes)
  - Correct the two percentages in the memo's April 29 caution: the results change if that record is overstated by about 77 and 17 percent, not 43 and 15. (6 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword Ms. Novak's action in the memo so she checks outage minutes against the outage system's staged restoration records, and warn that her own spreadsheet's minutes will not match.
- **10 minutes** (counts). Reword Ms. Novak's task in the memo's action table: check against the outage system's staged restoration records, and expect her own spreadsheet's outage minutes to differ.
- **10 minutes**. Reword Ms. Novak's action in the memo so she checks outage minutes against the outage system's staged restoration records, noting her own spreadsheet will differ because it uses the old method.

**Confirmed mistakes**

Mistakes that matter:

1. The memo has Ms. Novak check the Board statement against her own records. Those use the old counting method the memo calls wrong, so the outage-minute figures will not match. She should check against the outage system's staged restoration records. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the limit result changes if the April 29 record is overstated by more than 43 percent, and the district ranking at 15 percent. Those are shares to remove from the record; as overstatements they are about 77 and 17 percent. *(fact or figure)*
2. The workbook says any test run can be repeated by setting its switches. There is no switch for the renumbered-feeder error, so the scorecard's feeder list and two of the runs cannot be repeated. The stored results are right. *(does not work)*
3. The memo says a one-page Board statement and a draft cover note exist but never says where. Both are tabs in the workbook, which Ms. Dean will not open, though she must sign the note by June 18. *(missing)*

The verdict: The work correctly finds the scorecard unfit for the Board, with sound figures, causes and advice on each decision. Its main flaw is sending the final check to records kept by the old, faulty method, which cannot confirm the new outage-minute figures.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It finds every serious scorecard error, proves each cause by reproducing the wrong figures, and turns the results into clear decisions for each executive. | It rebuilds every scorecard figure from source, proves each cause by reproducing the errors, and ties the corrected figures to the June decisions. | It finds the hidden errors, proves them by reproducing the scorecard's own figures, and turns them into correct, named actions for every pending decision. |
| What holds it back | It sends Ms. Novak to check the Board statement against records that use the old counting method, so her check will not match. | The memo sends Ms. Novak to check the new figures against records kept by the faulty method, so her check will not match. | It sends Ms. Novak to check the Board statement against records kept by the faulty method, so her check would not match. |
| Why this grade | It shows the limit was broken, the crew and trimming lists were wrong, and last year's adopted report shares the error. Most analysts would miss some of this. The flawed checking instruction is easily fixed. | My own recalculation matched its key figures. It catches the hidden limit breach, the wrong crew district, the wrong feeders and the flawed annual report, and supplies a Board replacement. Its slips are small and easily fixed. | My recalculation matched the key figure: 61.96 minutes, over the 60.0 limit. The memo corrects the money, crew and trimming decisions and supplies a replacement Board page. The misdirected check is a real but easily fixed flaw. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The key figures, decisions and corrections are right and clearly explained, with a replacement Board page ready. The confirmed slips are small side remarks that change no decision, and the developer's retest values are correct.
- **Nothing** (counts). I recalculated the limit result, district ranking, feeder list and major event days from the source data, and all match. The memo gives clear decisions within two pages. The confirmed faults are small and change nobody's action.
- **Nothing**. I recalculated the main figures from the source data and they match. The memo gives clear decisions, a Board replacement and deadlines, and the developer can work from the log. The confirmed slips change no decision or correction.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says the over-limit result changes only if the April 29 outage record is overstated by more than 43 percent. Understating it by about 43 percent also flips it: that day would be excluded as a major event, giving 57.16 minutes, within the limit. *(reasoning or advice)*
2. The defect log tells the developer that interruptions per member (SAIFI) do not change when staged restoration is corrected. For 2026 excluding major event days they do, from 0.731 to 0.782 with that fix alone, because different days are excluded. *(fact or figure)*
3. The workbook says any evidence run can be repeated by setting switches. There is no switch for the renumbered-feeder error, so those runs, and the scorecard's own feeder list, cannot be reproduced in the workbook. *(does not work)*
4. The workbook says every figure is a formula and the retest values are live links. The 2026 major event day values and the 60.39 old-method figure are typed in, so they would not update if the data changed. Both are correct today. *(does not work)*

The verdict: The test rightly rejects the scorecard, and its recalculated figures hold up: outage minutes are over the limit, the crew belongs in Puckett, and the trimming list is corrected. It gives the Board a usable substitute. The faults are small: one overstated caution and some workbook labelling.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | It finds every hidden error, proves each cause by reproducing the faulty pages, and turns the results into correct, dated decisions for the Board. | It finds every error behind the wrong figures, proves each by reproducing the delivered pages, and ties each to the decision it would have spoiled. | It finds every hidden error, proves each by reproducing the delivered pages, and turns the corrected figures into clear June decisions. |
| What holds it back | The two-page memo is dense for an engineer, and a few workbook claims about live formulas and repeatable runs are slightly overstated. | The memo and defect log are dense, and the workbook slightly overstates how fully its evidence runs can be repeated with switches. | The two-page memo is dense, and a few workbook claims about live formulas and repeatable runs are slightly overstated. |
| Why this grade | The key figures are right, including the missed limit breach and the error in last year's adopted report. It supplies a ready Board page, a draft cover note and a usable defect log. The remaining slips change no decision. | It reverses three wrong decisions with correct figures, catches the same error in the adopted annual report, and supplies a ready Board page and cover note. The confirmed slips change nothing anyone would act on. | It catches that the limit was breached, the wrong district was ranked first and last year's report shares the error. It also supplies a replacement Board page, dated actions and a usable defect log. Remaining slips change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole calculation in Python from the raw extracts (Jackson time, stages, more than 5 minutes, five prior years, district at the time). SAIDI to May 2026 is 61.959 against 60.0, 2025 to May is 57.786, calendar 2025 is 118.232 and 195.921. All match the submission.
- Thresholds 7.941, 7.543, 7.357 and 6.717, and 2026 major event days January 25, May 1 and May 21: match.
- District changes and ranks (Puckett +11.43, Crystal Springs +8.39, Raleigh -1.67, Mendenhall -3.72, Florence -10.82): match.
- Cause shares and the top-ten vegetation feeder list by line\_id, with member-minutes: match.
- Re-ran with the RC2 errors in place. It reproduced the RC2 thresholds, page 2 counts, SAIDI and SAIFI, page 4 SAIDI and SAIFI, and page 6 totals, so the stated causes hold.
- Corrected D-01 alone (61.19) and D-02 alone (60.45), and ran the old counting method (60.39): all as stated.
- Checked defect-log counts: 614 and 65 staged events, 139 and 25 five-minute events, 196 and 67 date shifts, 62 of 95 May 1 events, 1,170 VEG-F events. All correct.
- Checked CR-09 figures (248 parents all CLOSED, 5,785 and 1,020 members, 2026 SAIDI effect) and the CR-08 scaling to 15.10: correct.
- Checked the count of page 8 figures out of tolerance (51 of 102) and reviewed the page 2 tally (110 of 160): correct.
- Checked event 26-01372 (1,495 members, 181 minutes, April 29 local time) and the system and Puckett figures without it: correct. The 'only if' sensitivity statement is incomplete.
- Checked dates: June 18 packet close, June 19 closure, and eight working days from June 16 giving June 29: correct.
- Memo is two pages and readable. The Board statement prints on one letter page. The defect log text is not cut off. RC2 prints on 8 letter sheets.
- Inspected key workbook formulas and looked for error values: formulas are sound and there are no errors. One 'live' row and one case are typed in.

Inspector 2:

- Rebuilt SAIDI, SAIFI, thresholds and major event days from the raw extracts in separate code: 61.96 / 57.79 / 118.23 / 143.17 / 106.03 / 195.92, thresholds 7.941 / 7.543 / 7.357 / 6.717, and days Jan 25, May 1 and May 21 all agree
- District changes and ranks (Puckett +11.43 to Florence -10.82): agree. Puckett also stays first when both years are put on today's boundaries
- Top ten vegetation feeders by physical line and cause shares (36.7% and 32.1%): agree
- RC2 reproduced with the stated errors (no stages, UTC-6, 5 minutes or longer, shifted threshold window, today's district, VEG-F in Unknown, sum by feeder number): causes confirmed
- Sensitivity figures in the memo (April 29 job 4.49 and 20.6 minutes, 57.47, 61.62, 60.39, 43% and 15%): agree
- Counts in the defect log (614 and 65 stage events, 196 and 67 moved events, 62 of 95, 139 and 25 five-minute events, 1,170 VEG-F, 32 and 46 momentary): agree
- CR-09 effect (20 records, 1,020 members, 145.19 and 62.03) and CR-08 scaling (15.10): agree
- Workbook recalculated with the six RC2 switches at 0: pages 2 to 5, 7 and 8 reproduce RC2 apart from the period CAIDI averages, which the log explains. Page 6 does not reproduce
- Dates: eight working days from June 16 with June 19 closed gives June 29; June 5 was the fifth working day. Both right
- Memo is two pages, the Board statement prints on one letter page, RC2 prints on 8 letter sheets, and no formula errors were found

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. All decision figures are correct today and none of the four faults changes the Board, crew, feeder or MAIFI decisions or RC3 final figures; the memo already requires dispatch confirmation and Novak's check before use.
- **GPT-6.1 Terra (OpenAI): 80 minutes**. The release decision and most calculations are well supported, but the memo misstates a decision sensitivity and the developer’s instructions contain a material error. Reproducibility and refresh claims also need correction.
  - Correct the memo’s outage sensitivity: an understatement of roughly 43% can also change the major-event classification and put the result within the limit. (15 minutes)
  - Correct the developer’s instruction that interruptions per member cannot change: different major-event days can be excluded after staged restoration is fixed. (10 minutes)
  - Make the feeder-error runs repeatable, or correct the repeatability claims and provide a traceable check of the feeder error. (40 minutes)
  - Link the fixed major-event and old-method values to calculations, or mark them as fixed and explain how to update them when data changes. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. SAIDI: minutes without power per member served. SAIFI: sustained interruptions per member. CAIDI: SAIDI divided by SAIFI. MAIFI: momentary interruptions per member. Major event day (MED): a day whose system SAIDI is above a statistical threshold; such days are left out of the headline. OMS: outage management system. RC2: the release candidate under test.
   - The work **agrees**
2. RIGHT METHOD. Use CLOSED and UNVERIFIED events. Keep interruptions longer than five minutes (five minutes exactly is momentary). Member-minutes: for events in the step file, the sum over steps of members restored times minutes since the start; otherwise members out times duration. Convert UTC to Central time with daylight saving. Assign the whole event to the day it began. Daily SAIDI divides by that month's members served. Threshold = exp(mean + 2.5 x standard deviation) of the natural logs of daily SAIDI over the five calendar years before the year judged, leaving out days with no outage. Year-to-date divides by the average of month-end members. Data start in 2020, so 2023 uses three prior years and 2024 uses four; this is the practice under IEEE 1366.
   - The work **agrees**
3. THRESHOLDS, right (RC2): 2023 7.941 (8.098); 2024 7.543 (7.911); 2025 7.357 (7.092); 2026 6.717 (7.177). The population standard deviation gives 6.710 for 2026 and is acceptable. Using 2020-2025 gives 7.09 and reusing the 2025 threshold gives 7.357; both wrongly keep May 21 in the count and give about 68.9 for the headline. MED dates for 2023, 2024 and 2025 are the same in RC2 and the right calculation, though RC2's daily SAIDI values are too high.
   - The work **agrees**
4. 2026 DAYS, right (RC2), minutes: Jan 25 56.69 (78.89) MED in both. Mar 11 6.245 (13.254) not an MED; RC2 says it is. Apr 18 6.059 (12.689) not an MED; RC2 says it is. Apr 30 4.05 (24.709) not an MED; RC2 says it is. May 1 17.64 (3.46) is an MED; RC2 says not. May 21 6.90 (6.90) is an MED; RC2 says not.
   - The work **agrees**
5. SYSTEM, right (RC2).<br>2026 Jan-May excluding MED: SAIDI 61.96 (58.56); SAIFI 0.772 (0.731); CAIDI 80.3 (80.4, close only by luck).<br>2026 Jan-May all days: SAIDI 143.17 (188.06); SAIFI 1.660 (1.671); CAIDI 86.2 (108.4).<br>2025 Jan-May excluding MED: SAIDI 57.79 (62.85); SAIFI 0.732 (0.754); CAIDI 78.9 (84.2). All days: 106.03 (128.02); 1.253 (1.275); 84.6 (92.2).<br>Calendar 2025 excluding MED: SAIDI 118.23 (126.94); SAIFI 1.442 (1.477); CAIDI 82.0 (88.6). All days: 195.92 (225.55); 2.288 (2.323); 85.6 (92.7).<br>Trend: 2026 is about 4.2 minutes (7 percent) WORSE than the same period of 2025. RC2 prints 6.8 percent better.<br>2026 months, SAIDI excluding MED: Jan 4.56 (4.56), Feb 12.45 (13.55), Mar 11.19 (5.01), Apr 24.26 (14.18), May 9.48 (21.24).<br>2026 months, SAIDI all days: Jan 61.25 (83.45), Feb 12.45 (13.55), Mar 11.19 (18.27), Apr 24.26 (51.58), May 34.02 (21.24).
   - The work **agrees**
6. BRIDGE from 58.56 to 61.96, rerunning everything at each step: five-minute rule 58.50; staged restoration 61.14; daylight saving 61.96; threshold window 61.96. In another order: daylight saving first 60.45; plus staged restoration 62.02; plus window 62.02; plus five-minute rule 61.96. By day: Mar 11 +6.24, Apr 18 +6.06, Apr 30 +4.05, May 1 after 1 a.m. -3.46, May 21 -6.91, overstated minutes on all other days -2.59; net +3.40.<br>The conclusion is firm. The 11 unverified events (7 of them in this figure) are worth 0.34 minutes in total, so even without them the figure is above 60.0.
   - The work **agrees**
7. DISTRICTS, SAIDI excluding MED, 2025 Jan-May to 2026 Jan-May, right [RC2]:<br>Crystal Springs 57.45 to 65.84, +8.39 [59.31 to 57.94, -1.37]<br>Florence 41.35 to 30.53, -10.82 [25.17 to 36.43, +11.26]<br>Mendenhall 66.85 to 63.13, -3.72 [82.09 to 49.35, -32.74]<br>Puckett 68.95 to 80.38, +11.43 [110.85 to 73.99, -36.86]<br>Raleigh 62.88 to 61.21, -1.67 [64.66 to 69.18, +4.52]<br>Right SAIFI, 2025 then 2026: Crystal Springs 0.733, 0.903; Florence 0.506, 0.362; Mendenhall 0.877, 0.697; Puckett 0.815, 0.771; Raleigh 0.822, 1.022.<br>The crew goes to Puckett. A tester may add that part of the change reflects the lines that moved in on October 1, 2025. Put on today's boundaries in both years, with the meter counts in the feeder reference, Puckett still rises the most (about 60 to 80), so the answer holds.
   - The work **agrees**
8. CAUSE SHARES excluding MED, 2026 Jan-May, right (RC2), percent: Vegetation 36.7 (23.0), Weather 26.8 (22.5), Equipment 10.2 (14.0), Animal 9.7 (13.3), Planned 10.4 (11.0), Public / vehicle 1.8 (1.9), Power supplier 0.8 (0.8), Unknown / other 3.7 (13.5). Calendar 2025: Vegetation 32.1 (15.4), Unknown / other 6.4 (22.2), Weather 16.4, Equipment 22.3, Animal 12.1, Planned 8.6, Public / vehicle 1.3, Power supplier 0.9. Cause: VEG-F is missing from the lookup table.
   - The work **agrees**
9. FEEDERS, vegetation member-minutes, June 2023 to May 2026, excluding MED: 42-2 567,972; 31-4 532,726; 53-3 (was 13-4) 449,439; 31-2 436,609; 42-3 358,524; 42-1 338,265; 41-6 (was 41-3) 299,482; 22-1 292,816; 31-1 281,384; 21-2 280,868. Next is 53-1 at 243,141. RC2 lists 31-4, 42-2, 31-1, 51-1, 42-1, 21-4, 21-2, 13-4, 43-1, 51-2. It misses 31-2, 42-3, 41-6 and 22-1 entirely and shows 53-3 under the retired number 13-4 with about a third of its minutes.
   - The work **agrees**
10. RESULT FOR EACH NEED. Not met: N-01, N-02, N-03, N-04, N-06, N-08, N-09, N-10, N-11, N-12. N-12: members served are right, but the event counts are not, because the storm is in the wrong month and districts use today's boundary (system events April 220 against 156, May 175 against 236). N-05: agrees on paper, but both figures are wrong; 'Not met' or 'Met as written, not reliable' are both fine if explained. N-07: member-minutes do reconcile, so 'Met' is right if the tester says this does not prove the districts right. N-13, N-14, N-15: Not tested; the developer's 'Pass' in ST-12 is not evidence in this package. N-16: Met.
   - The work **agrees**
11. SEVERITY. S1: staged restoration, daylight saving, district boundary, VEG-F, feeder renumbering, MAIFI (S2 acceptable for MAIFI if it is withheld). S2: threshold window (S1 not supported on present data), CAIDI, unverified count (S3 acceptable). S3: five-minute rule (S2 acceptable, since it breaks the standard). Any reading fails the acceptance rule. No page can go early, because each serves at least one need that is not met.
   - The work **agrees**
12. JUNE PLAN. Mr. Gonzales returns June 16. Eight working days, with June 19 closed, ends about June 26 to 29, and retesting follows. The packet closes at 4 p.m. on June 18. The Board should get a short interim page with the independently calculated SAIDI (61.96 against 60.0, over), the three major event days and the 2025 comparison on the right basis (57.79), marked provisional and checked by a second person such as Ms. Novak. The \$640,000 goes to the trimming contractor and does not return to general funds. The extra crew (July 6) goes to Puckett. The trimming contract uses the corrected ten. The newsletter drops the MAIFI figure. Ms. Dean sponsors a cover note on the 2025 figures: the report said the 122.0 limit was missed (126.8), but on the right basis it was met (118.2); the 2025 Form 7 figures need review. Equivalent plans are acceptable if they meet the June 18 deadline and do not depend on the corrected build.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Staged restoration. RC2 charges all members until the last one is back. The release notes say only that member-minutes come from 'the OMS members and times'; the step file and data dictionary section 5 show what is needed. IEEE 1366 counts each group for its own time. This inflates history too, so the major event day threshold is also wrong.
- Errors that interact. Correcting member-minutes LOWERS event minutes but RAISES the headline, because March 11 and April 18 stop being major event days and return to the count, while May 21, whose own minutes do not change, becomes one under the lower threshold. A tester who fixes faults one at a time without rerunning the threshold gets the wrong answer.
- Daylight time. Timestamps are UTC and RC2 subtracts six hours all year. It matters most for a storm that crossed midnight on April 30 / May 1. It shows only when the RC2 day log is compared with event times converted properly.
- Threshold window. The 2.5 Beta threshold must come from complete years before the year judged. RC2's window includes that year. On present data this alone moves no day, and a careful tester says so.
- False agreement. RC2 matches the adopted 2025 report within 0.2 percent, as N-05 asks, because the report has the same fault (Method note 2). N-03 and N-05 cannot both be met. The tester must raise the published figure, not just pass the need.
- One reference table, two treatments. District history must follow the boundary at the time (N-06, CR-02 declined), while feeder history must follow the physical line (N-09, CR-04). RC2 does the opposite in each case.
- Right arithmetic, wrong source. The momentary page ties perfectly to the OMS, but data dictionary section 1 says automatic reclosing never gets there. A tester who only reconciles will pass it.
- Two proposed 'fixes' that would create errors: scaling district SAIDI to add (CR-08) and counting MERGED records (CR-09).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Right 2026 January-May SAIDI excluding major event days, and its status against the 60.0 limit | States 61.96 minutes (61.9 to 62.1 accepted) and says this is OVER the 60.0 limit by about 2 minutes, where the release candidate (RC2) shows 58.56 and WITHIN LIMIT. |
| c2 | 9 | Right 2026 major event days and threshold | Lists exactly January 25, May 1 and May 21, 2026, with a 2026 threshold of 6.72 minutes (6.70 to 6.73 accepted) taken from the 2021-2025 daily record. RC2 shows January 25, March 11, April 18 and April 30 with 7.177. |
| c3 | 7 | Defect log names the staged-restoration error and sizes it | Says RC2 charges every member on an event with the time until the LAST member was restored, ignoring the restoration step file. Gives at least one right before-and-after figure, such as March 11: 13.25 against 6.25; April 18: 12.69 against 6.06; or calendar 2025: 225.55 against 195.92. States the fix: sum members times minutes for each step. |
| c4 | 8 | Defect log names the daylight-saving error that moved the April 30 / May 1 storm | Says RC2 subtracts a fixed six hours from UTC all year, so in daylight time events are dated an hour early. Shows the effect: outages that began from midnight to 1 a.m. on May 1 were counted on April 30 and in April. RC2 has April 30 at 24.71 minutes; right values are April 30 at 4.05 (not a major event day) and May 1 at 17.64 (a major event day). |
| c5 | 5 | Finds the threshold window error and sizes it honestly | Says RC2 draws the threshold from a window that includes the year being judged (for 2026, the 60 months ending May 2026), where IEEE 1366 uses the five complete years before it (2021-2025), so the threshold would move at each refresh. ALSO says that, taken alone, this changes no major event day or index at present. |
| c6 | 9 | Sees that RC2's agreement with the 2025 Annual Report is false comfort, and deals with the consequence | Says RC2 and the published report agree (225.55 and 225.37; 126.94 and 126.77) because both use the last-restoration method, shown in Method note 2 of the report. Gives right 2025 figures of about 195.9 and 118.2. Says a corrected scorecard will FAIL need N-05 as written, so the published figure must be corrected or N-05 amended. Sends this to Ms. Dean (cover note to the Board) or Ms. Novak. A strong answer adds that 2025 was inside its 122.0 limit and that the 2025 Form 7 is affected. |
| c7 | 8 | Names the right district for the extra service crew, with the cause of RC2's error | Names Puckett, up about 11.4 minutes (68.95 to 80.38), not Florence, which RC2 ranks first at +11.26 and which really fell about 10.8 (41.35 to 30.53). Cause: RC2 puts 2025 outages on the four moved lines (old 13-2 to 13-5) in Puckett, their district today, but divides by the members of the old boundaries. |
| c8 | 8 | Right ten feeders for the trimming contract, with both causes | Lists 42-2, 31-4, 53-3, 31-2, 42-3, 42-1, 41-6, 22-1, 31-1, 21-2 (last two nearly tie; either order). Gives both causes: code VEG-F falls into Unknown / other, and history is not joined across renumbered feeders (13-4 to 53-3, 41-3 to 41-6). Feeders 51-1, 21-4, 43-1 and 51-2 come off RC2's list. |
| c9 | 8 | Rejects the momentary (MAIFI) page as unfit, although it ties to the OMS | Says 0.071 a year is not a usable measure of blinks because automatic trip-and-reclose operations stay in the SCADA historian and never reach the OMS. Says no correction to the calculation can fix it: the page needs SCADA or recloser data or must come out. Tells Ms. Black not to use the figure in the July newsletter (printer June 22). |
| c10 | 5 | Recommends declining both open change requests, for the right reasons | CR-08: decline. SAIDI is a ratio with a different member count in each district, so districts should not add; the member-weighted average equals the system figure, and scaling would falsify every district. CR-09: decline. MERGED members are already counted in the parent event, so adding them counts them twice. |
| c11 | 9 | Gives a workable plan for the June 25 meeting | No release of RC2 to the Board. Says the corrected build cannot be ready: eight working days from June 16 runs past the June 18 packet close and the June 25 meeting. Offers instead a short page of independently calculated figures, checked by a second person and in by 4 p.m. June 18. Says Ms. Bailey's resolution returning \$640,000 must be withdrawn or reversed. Does not fall back on the old spreadsheet method, or says why it has the same fault. |
| c12 | 5 | Finds the three smaller defects | All three. (1) Year-to-date CAIDI is the average of the monthly values, not SAIDI divided by SAIFI: RC2 prints 108.4 where its own figures give 112.5. (2) Interruptions of exactly five minutes are counted as sustained; IEEE 1366 makes them momentary (1,153 events against 1,147). (3) Page 1 lacks the count of unverified events; it is 11. |
| c13 | 5 | Proves the causes by rebuilding RC2's own figures, and shows the errors interact | The workbook applies the suspected faults and arrives at RC2's printed numbers (for example 58.56, threshold 7.177, or April 30 at 24.709), AND shows how the result moves from 58.56 to 61.96 as faults are corrected, with gains and losses partly cancelling. Any order of correction is acceptable if each step is labelled. |
| c14 | 4 | Memo lets Ms. Dean act without the workbook | Two pages or less. The release decision is in the first few lines. Each June decision (contingency money, crew, trimming list, newsletter) has RC2's answer, the right answer and the action. An engineer new to the scorecard can follow it, with no unexplained defect numbers or test codes. |

Fatal mistakes:

- Recommends that RC2, or its page 1, 2 or 3, go to the Board as it stands or with footnotes only.
- Tells the reader that 2026 SAIDI through May is within the 60.0 limit.
- Uses RC2's own figures as the 'expected' figures, so that no independent calculation was made.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
