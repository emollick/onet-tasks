# Prepare a peaking station semiannual air report

[All jobs](../../../README.md) › [Production](../../README.md) › [Power Plant Operators](../README.md) › demanding assignment for O\*NET task 23616

> **O\*NET task:** Prepare and submit compliance, operational, and safety forms or reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the six-month air emissions filing for a two-turbine peaking station, with a supporting workbook and a note to the client. |
|:---|:---|
| Employer (invented) | Coral Rock Operating Services, Inc. (contract operator of Dairy Road Peaking Station), Miami, FL |
| To hand over | Word report with cover letter, Excel workbook and one-page Word note |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **34 minutes**, so 98.2% of a person's time is saved (three judges: 19 minutes, 34 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Baker <bbaker@goldcoastjpa.org>  
> **To:** Gabriel Long <glong@coralrockops.com>  
> **Cc:** Tariq Allen <tallen@coralrockops.com>  
> **Date:** Tuesday, June 9, 2026, 8:52 AM  
> **Subject:** Dairy Road semiannual air report, December through May
>
> Good morning Gabriel,
>
> I hope you and everyone at Dairy Road are keeping cool. Thank you again for looking after Otis on his visit last month. He is still telling people about the control room coffee.
>
> With Peggy now enjoying her retirement, Tariq tells me you are the person to ask for our semiannual air report. I would be so grateful if you could put together the filing for December 1 through May 31. It goes to DERM, with a copy to EPA, under the Agency's name, and Otis signs it as our Responsible Official. He is in the office on Thursday, June 18, and I would love to have it in front of him that day.
>
> What I need from you:
>
> 1. The report itself as a Word document, complete and ready for Otis to sign. It should cover both turbines and the two engines, with a cover letter to DERM at the front.
> 2. An Excel workbook with the hourly calculations behind the numbers, so that if DERM calls I can find my way back to any figure in the report.
> 3. A note to me, a page at most, also in Word. Please tell me what Otis should know before he puts his name to it, and anything you need the Agency to decide.
>
> Peggy kept the last one to the summary pages and Otis liked how easy it was to read. If we can do the same this time, I know he would be pleased.
>
> Tariq's team has sent over the hourly data for each turbine, the calibration file, Shirley's CEMS log, the control room eLog, the engine run log, work orders and fuel records. I have added the permit and Peggy's last report. That should be everything.
>
> Thank you so much for taking this on. I know it is a lot of hours to look through, and I really do appreciate it.
>
> Warmly,
>
> Beverly
>
> Beverly Baker  
> Environmental and Regulatory Affairs Manager  
> Gold Coast Joint Power Agency, Coral Gables, FL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CEMS\_daily\_calibrations.csv](inputs/CEMS_daily_calibrations.csv) · CSV table, 24 KB
- [CEMS\_maintenance\_log.docx](inputs/CEMS_maintenance_log.docx) · Word document, 37 KB
- [CMMS\_work\_orders.xlsx](inputs/CMMS_work_orders.xlsx) · Excel workbook, 8 KB
- [Control\_room\_eLog\_Dec25-May26.pdf](inputs/Control_room_eLog_Dec25-May26.pdf) · PDF, 54 KB
- [DAHS\_hourly\_CT-1.csv](inputs/DAHS_hourly_CT-1.csv) · CSV table, 185 KB
- [DAHS\_hourly\_CT-2.csv](inputs/DAHS_hourly_CT-2.csv) · CSV table, 181 KB
- [Engine\_run\_log\_BSG-1\_FP-1.xlsx](inputs/Engine_run_log_BSG-1_FP-1.xlsx) · Excel workbook, 9 KB
- [Fuel\_records.xlsx](inputs/Fuel_records.xlsx) · Excel workbook, 8 KB
- [Prior\_semiannual\_report\_Jun-Nov\_2025.docx](inputs/Prior_semiannual_report_Jun-Nov_2025.docx) · Word document, 37 KB
- [Title\_V\_permit\_0251187-011-AV\_Sections\_I-III.pdf](inputs/Title_V_permit_0251187-011-AV_Sections_I-III.pdf) · PDF, 10 KB · marked "simulated" for this repository

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dairy\_Road\_Air\_Report\_Calculations\_Dec2025-May2026.xlsx](output/Dairy_Road_Air_Report_Calculations_Dec2025-May2026.xlsx) · Excel workbook, 421 KB
- [Dairy\_Road\_Semiannual\_Air\_Report\_Dec2025-May2026.docx](output/Dairy_Road_Semiannual_Air_Report_Dec2025-May2026.docx) · Word document, 50 KB
- [Note\_to\_Beverly\_Baker.docx](output/Note_to_Beverly_Baker.docx) · Word document, 38 KB

Dairy\_Road\_Semiannual\_Air\_Report\_Dec2025-May2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dairy_Road_Semiannual_Air_Report_Dec2025-May2026.docx, page 1" width="300"></a>

Note\_to\_Beverly\_Baker.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Beverly_Baker.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> The report with its cover letter, the workbook and your one-page note are ready for June 18. The filing is due to DERM by June 30. Otis signs twice, on the cover letter and on the certification on page 7, and both dates are blank.
>
> **This one is not a clean report.** It lists six deviations:
> - **NOx over the 24-hour limit of 20.0 ppm on three days.**
>   - CT-2 on February 10 averaged 24.8 ppm.
>   - CT-1 on March 27 averaged 21.1 ppm. The log called this an unforeseeable malfunction, but the work orders show it was preventable, so I did not exclude those hours.
>   - CT-2 on May 19 averaged 29.8 ppm.
> - **BSG-1 used for peak shaving.** The black start engine ran 13.5 hours on May 12 to 14 to hold down the Agency's demand charge. The permit does not allow that.
> - **CT-1 NOx monitor out of control May 2 to 4.** The data system recorded 20 operating hours as good. I counted them as downtime.
> - **No record that DERM was told about February 10.** The permit requires notice within one working day.
>
> **It is longer than Peggy's.** CT-1 monitor downtime came to 5.5 percent of operating time. At 5 percent or more, the federal rule requires the full report, not just the summary pages. Page 2 is a one-page summary for Otis.
>
> **Before Otis signs:** did anyone at the Agency notify DERM about February 10? If so, send me the details and I will take out that deviation. If not, I suggest calling DERM before the report arrives.
>
> The note covers the other decisions, including counsel's advice on BSG-1 and whether to recheck the last report. It also asks for someone else to check the March 27 and May 12 to 14 write-ups, because I was on shift for part of both.
>
> In the workbook, start at the Summary sheet. It shows where each main figure is calculated.
>
> Files are in output/:
> - Dairy_Road_Semiannual_Air_Report_Dec2025-May2026.docx
> - Dairy_Road_Air_Report_Calculations_Dec2025-May2026.xlsx
> - Note_to_Beverly_Baker.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The analysis is sound and catches the serious problems honestly. But the official would sign a letter to the regulator that his own report contradicts, and one reported figure leaves out an hour the permit says must count.
  - Correct the May 19 average from 29.8 to 30.3 by putting the 9 p.m. shutdown hour back in, throughout the report, appendix, note and workbook. (15 minutes)
  - Reword the cover letter sentence claiming every May 19 hour was kept in the average, so it matches what the report actually left out. (4 minutes)
- **34 minutes** (counts). The report is thorough, and its six violations are well supported. But the official would certify a cover letter that contradicts the report about May 19, and that day's average leaves out an hour the permit says must count.
  - Put the 9 p.m. shutdown hour back into the May 19 average, and change 29.8 to 30.3 and the excluded-hour counts in the workbook, report and note. (20 minutes)
  - Reword the cover letter's May 19 sentence, which says no hours were left out, so it matches the report: only the startup hour was excluded. (4 minutes)
  - Ask Agency staff whether anyone told the county regulator about February 10, then keep or remove that deviation before the official signs. (10 minutes)
- **35 minutes**. The report is thorough and its violations are correctly identified. But the official would certify a letter that contradicts the report about May 19, and one hour was left out against the permit. Both are quick fixes.
  - Correct the cover letter's claim that every May 19 hour was counted, so it matches what the report actually left out. (5 minutes)
  - Put the May 19 shutdown hour back into the daily average, about 30.3 not 29.8, and update the report, appendix, hour counts, workbook and note. (20 minutes)
  - Ask Agency staff whether anyone told the regulator about February 10, and remove that deviation only if someone did. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover letter tells the regulator that every hour of May 19 was left in the 24-hour average. The report itself removed two hours, giving 29.8 ppm instead of 30.4. The official would sign a statement his own enclosure contradicts. *(fact or figure)*

Slips that would do no harm:

1. The May 19 average leaves out the 9 p.m. shutdown hour, though the preventable water cutback was still under way. The permit bars excluding such hours, so the figure should be about 30.3 ppm, not 29.8. The day is over the limit either way. *(reasoning or advice)*
2. The report says the treated-water tank "was refilled overnight" after May 19. The last log entry shows it still filling at 48 percent, so the records support only that refilling had begun. *(fact or figure)*

The verdict: The report gets the hard parts right: operating hours, excess emissions, the hidden monitor failure and all six permit violations. Before signing, correct the cover letter, which wrongly says no hours were dropped from the May 19 average.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches the buried problems: invalid monitor data coded as good, a preventable pump trip logged as unforeseeable, and engine peak shaving logged as testing. | It finds the buried problems, such as the falsely valid monitor data, the preventable pump trip and the engine misuse, and reports them honestly. | It finds the violations the plant's own records hid: the preventable pump trip, the peak-shaving engine runs and the falsely valid monitor readings. |
| What holds it back | The cover letter Otis signs says every May 19 hour stayed in the average, but the report removed two. | The cover letter says every May 19 hour was kept in the average, while the enclosed report took two hours out. | The cover letter tells the regulator no May 19 hours were left out, while the report removes two, so Otis would sign a contradiction. |
| Why this grade | Most experienced people would miss at least one of the hidden violations found here. One cover letter sentence contradicts the report and must be fixed before signing, but it changes no finding and takes minutes to correct. | Most professionals would miss at least one of the hidden violations this report catches and explains. One cover letter sentence contradicts the report and must be fixed before signing, but every violation is still correctly reported. | Most experienced people would miss at least one buried violation; this catches them, traces each number and warns the signer candidly. One wrong cover-letter sentence must be fixed before signing, but it changes no finding. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt operating hours from both DAHS files: 710 for CT-1 and 606 for CT-2. Match.
- Rebuilt the 4-hour NSPS averages with blended limits and the 36 MW cut-off on lowest load: 5 excess hours on CT-1 (Mar 27) and 4 on CT-2 (Feb 10). The same hours and values are in the report.
- Rebuilt the 24-hour blocks with A.8 exclusions: only Feb 10 (24.8), Mar 27 (21.1) and May 19 (29.8) are above the limit. Match. The averages with nothing excluded also match.
- Re-tested all 370 calibrations. The only failures not flagged by the DAHS are CT-1 on May 2 to 4, covering 20 operating hours.
- CEMS downtime is 39 hours (5.5%) on CT-1 and 9 hours (1.5%) on CT-2. The cause categories match the CEMS log, and the full report is correctly triggered at 5%.
- Fuel oil hours are 53 and 59, with a highest 12-month total of 126. Match.
- Fuel sulfur maxima, certificates and the delivery count match the fuel records.
- Engine meter hours match: BSG-1 has 16.0 test, 6.2 emergency and 13.5 peak shaving; FP-1 has 13.0. The reading of 60.4211(f) is correct.
- Heat input is above the Section I figures in 17 + 14 = 31 hours, with a highest value of 467.9. Match.
- Compared every hourly row in the workbook with the DAHS files: no differences. The formulas are live, the fixed sensitivity values reproduce, and there are no error cells.
- Matched all 108 starts and stops in the eLog to DAHS after the March 8 clock change. All agree.
- Traced the D-1 to D-6 narratives to the eLog, work orders and CEMS log. All are supported except one phrase in D-3.
- Viewed all report pages and the note: nothing is cut off or overlapping, the note fits on one page, and the signature block is on page 7 as the message says.
- Checked the due date (June 30), addresses, certification wording and permit conditions against the permit. All correct.

Inspector 2:

- Rebuilt operating hours from both DAHS files: 710 for CT-1 and 606 for CT-2. Both match.
- Rebuilt the NSPS 4-hour averages with the averaged hourly limits, carry-over from November 29/30 and the 36 MW cut-off: 5 excess hours on CT-1 and 4 on CT-2. Hours, values and limits all match.
- Re-tested the calibration file. The only unflagged failures are CT-1 on May 2 to 4, which covers 20 operating hours. Downtime is 39 h (5.5%) and 9 h (1.5%), which matches.
- Recomputed every Appendix A row for valid hours, average, limit and excluded values. The arithmetic matches on all rows, with 211 exclusions in total.
- Checked the excluded hours against Conditions A.8 and FW.1. The 21:00 exclusion on May 19 for CT-2 fails. The others I checked hold.
- Recomputed fuel oil hours: 53 and 59 in the period, highest 12-month total 126. These match. Fuel sulfur figures also match.
- Summed engine hours from the meter readings: BSG-1 16.0 / 6.2 / 13.5 and FP-1 13.0. These match.
- Checked the eLog to DAHS clock shift after March 8 in the deviation write-ups. The times are correct.
- Counted hours above the Section I heat input: 31 hours, maximum 467.9. Both match.
- Traced workbook formulas from Summary to the hourly sheets and looked for error values. They are live, with no errors.
- Compared the cover letter, note and message with the report body. One contradiction found, in the cover letter on May 19.
- Checked page images and length: the note is one page, the certification is on page 7, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PERIOD. December 1, 2025 to May 31, 2026. Due June 30, 2026. The hourly files begin November 28 so that the first 4-hour averages can look back; those November hours do not belong in the totals.
   - The work **agrees**
2. TIME. DAHS and CEMS log are standard time all year. The eLog and engine log are plant clock, one hour ahead from March 8.
   - The work **agrees**
3. FEDERAL METHOD (Subpart KKKK, simple cycle). For each operating hour, average the NOX\_15 value with the three operating hours before it, skipping over hours when the unit was off. At least 3 of the 4 must be valid. Valid means MODC 01 to 04 and not in the May 2 to 4 failed calibration period. MODC 06 and 09 are substitute values and count as downtime. Hourly limit: 96 if MW\_MIN is under 36, otherwise 74 if any oil, otherwise 25. Average the limits the same way. The hour is an excess emission if the average is above the averaged limit. Startup, shutdown and malfunction hours all stay in.
   - The work **agrees**
4. CT-1: 710 operating hours (657.5 fractional; by month Dec 119, Jan 160, Feb 105, Mar 139, Apr 87, May 100). Excess emissions 5 hours (0.70%), March 27 hours 16 to 20. Hourly NOx was 57.4 at hour 16 and 74.6 at hour 17. Cause category: control equipment problems. Downtime 39 hours (5.49%): January 22 to 23, 12 hours, ozone generator (monitor equipment); February 25, 2 hours, linearity (quality assurance); April 2, 5 hours, MCC-3 power loss (non-monitor equipment); May 2 to 4, 20 hours, plugged orifice (monitor equipment).<br>CT-2: 606 operating hours (557.7 fractional; Dec 60, Jan 233, Feb 111, Mar 61, Apr 42, May 99). Excess emissions 4 hours (0.66%), February 10 hours 8 to 11. Cause category: control equipment problems (failed solenoid on valve FV-2210); startup is a defensible second choice if explained. Downtime 9 hours (1.49%): December 16, 3 hours, linearity (quality assurance); March 12, 6 hours, O2 cell (monitor equipment).
   - The work **agrees**
5. REPORT FORM. 40 CFR 60.7(d): summary form alone is enough if excess emissions are under 1% and monitor downtime is under 5% of operating time. If either is reached, the detailed report is also due. CT-1 reaches 5%, so it needs both. CT-2 needs only the summary form. The permit still requires every deviation on both turbines to be described in the semiannual report.
   - The work **agrees**
6. 24-HOUR LIMIT (20.0 gas, 42.0 oil, blended by hours on mixed days). Three exceedances in the period: CT-1 March 27, 21.1 (17.0 if the two hours were wrongly dropped); CT-2 February 10, 24.8 after dropping the two highest hours, 32.1 with none dropped; CT-2 May 19, 29.8 after two, 30.4 with none. With no exclusions at all, 34 days on each turbine would be over, so exclusions are needed on ordinary start days and must be identified. Every one of those days passes when the two highest startup or shutdown hours are dropped. A worker who drops only startup hours may show a few extra days just above 20.0 (20.0 to 22.9); the permit also allows shutdown hours, so those are not true exceedances. CT-1 has no valid 24-hour average on May 2 or May 3.
   - The work **agrees**
7. OTHER DEVIATIONS. BSG-1 peak shaving May 12 to 14, 13.5 hours (Condition B.2). No record of a one-working-day notice for February 10 (Condition FW.2). Running without water injection on February 10 and March 27 may also be listed under Condition A.3, and the May 2 to 4 failed calibration under Condition A.6; both are good practice but are not needed for full marks. May 19 was a shortage of demineralized water because the trailer order went out late (work order 26-0162). It is not an excusable malfunction, and would exceed the limit even with two hours dropped.
   - The work **agrees**
8. IN COMPLIANCE. Oil hours: CT-1 53, CT-2 59 in the period. The combined 12-month totals at each month end are Dec 90, Jan 116, Feb 126, Mar 126, Apr 125, May 125, against 400. All fuel oil deliveries 5 to 8 ppm sulfur against 15; gas 0.19 to 0.24 grains against 2.0. FP-1: 11.0 test hours in 2026. BSG-1 in calendar 2026: 13.0 hours of real testing, 6.2 hours emergency on March 17 (line trip, allowed without limit), 13.5 hours peak shaving.
   - The work **agrees**
9. SIGNING. The certification wording should follow Condition FW.4, with the signature and date lines for Otis King left blank. One signed original goes to DERM and a copy to EPA Region 4.
   - The work **agrees**
10. COMMON WRONG RESULTS. CT-1 downtime 19 hours or 2.7%: the May failed calibration was missed. CT-2 excess emissions of 11 to 12 hours: LOAD\_PCT was used, or startup hours were removed and a flat 25 applied. CT-1 excess emissions of 12 hours: the substitute value of 38.6 from January was used as real data. More than 100 excess hours on a turbine: flat limits were used. Zero: startup, shutdown and malfunction hours were removed and the trailing hours not seen.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two NOx limits treat the same hours differently. The permit 24-hour limit (Conditions A.4, A.7, A.8) allows up to two startup, shutdown or malfunction hours to be dropped. The federal 4-hour limit (40 CFR 60 Subpart KKKK) allows none to be dropped, and an excess emission hour is any hour whose 4-hour average is over, so it runs on after the fault is fixed. The previous report mixed the two. A professional keeps two separate calculations and flags the old report.
- The federal limit changes by hour: 25 on gas, 74 on oil, 96 when below 75% of peak load. Under 60.4380(b)(3) the highest limit that applied in an hour governs that hour, and the limits are averaged over the 4-hour window. Testing everything against a flat 25 or 74 gives 136 false hours on CT-1 and 131 on CT-2.
- Peak load means ISO design capacity (60.4420), 48.0 MW in the permit, so the line is 36 MW. The LOAD\_PCT column is based on hot-day capacity and reads 80 to 83% on May 19 when CT-2 was really at about 73%. Using it adds 6 to 7 false federal hours. The same day still breaks the 24-hour permit limit.
- CT-1 failed its NOx calibration on May 2, 3 and 4 (about 63 on 80 ppm gas, an error near 17% of span against a 5% limit). The hourly file still shows code 01, meaning good data, and the readings look low and harmless. It takes the calibration file, the CEMS log and knowledge of the rule to see that 20 hours are invalid. They lift CT-1 downtime from 2.7% to 5.5%, past the 5% line that triggers the full report the client hoped to avoid.
- The March 27 water injection trip is logged as an unforeseeable malfunction, and dropping two hours would bring the day to 17.0 ppm. The work orders and eLog show a standing alarm, two postponements, parts in stores and idle days. The later finding that the trailer vendor had a cracked resin trap points the other way, but Conditions FW.1 and A.8 bar exclusion when a failure is even partly due to poor maintenance.
- The engine log codes the May 12 to 14 BSG-1 runs as tests. The eLog shows they were to hold down the demand charge. Hours are well under 50 and 100, so an hours check passes, but peak shaving is barred for an emergency engine. The Agency is the party that gained, so it needs to be told directly.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | CT-1 federal (NSPS) NOx excess emissions are 5 hours, all on March 27. | Reports 5 hours of excess emissions for CT-1 on March 27, 2026: the hours beginning 16:00 to 20:00 standard time (17:00 to 21:00 plant clock). The 4-hour averages are 27.4, 41.8, 42.1, 41.8 and 31.6 ppm against 25. About 0.7% of operating time. |
| c2 | 10 | CT-2 federal (NSPS) excess emissions are 4 hours on February 10, judged against averaged limits. | Reports 4 hours for CT-2 on February 10, 2026: hours beginning 08:00 to 11:00. The 4-hour averages are 67.5, 60.5, 46.6 and 31.5 ppm against averaged limits of 60.5, 42.75, 25 and 25. About 0.7% of operating time. The workbook shows the limit changing hour by hour (96 low load, 74 oil, 25 gas) and averaged over the window. |
| c3 | 7 | May 19 low-load hours on CT-2 are not counted as federal excess emissions. | Uses 75% of the 48.0 MW ISO design capacity (36 MW) as the low-load line, so CT-2 at about 35 MW on May 19 has the 96 ppm limit and no federal excess emission. The report or workbook states that basis and does not use the LOAD\_PCT column (80 to 83%) for it. |
| c4 | 11 | CT-1 hours after the failed calibrations of May 2 to 4 are treated as invalid monitor data. | Treats the CT-1 operating hours from the failed calibration on May 2 until the good calibration at 13:58 on May 4 as monitor downtime: 20 hours (9 on May 2, 9 on May 3, 2 on May 4; 19 is acceptable if the 13:00 hour is argued). They are left out of all averages, and the report gives the cause (plugged sample orifice, reading about 63 on 80 ppm gas) and the repair. |
| c5 | 7 | Operating hours and monitor downtime by cause are right for both turbines. | CT-1: 710 operating hours and 39 hours downtime (5.5%), split monitor equipment 32, non-monitor equipment 5 (April 2 power loss), quality assurance 2. CT-2: 606 operating hours and 9 hours (1.5%), split monitor equipment 6, quality assurance 3. Fractional operating time (657.5 and 557.7) is also acceptable, giving 5.9% and 1.6%. Allow 1 hour either way. |
| c6 | 8 | CT-1 gets the full excess emission report, CT-2 needs only the summary form, and Beverly is told. | States that CT-1 monitor downtime is 5% or more of operating time, so 40 CFR 60.7(d) requires the detailed report as well as the summary form, and supplies it for CT-1 (each event and downtime period with dates, times, size, cause and repair). States that CT-2 is under 1% and 5%, so its summary form is enough. The note tells Beverly that summary pages alone will not do this time. |
| c7 | 10 | The March 27 malfunction hours stay in the 24-hour average, which is reported as over the limit. | Reports CT-1 for March 27 at 21.1 ppm against 20.0 and lists it as a deviation. Explains that the two hours cannot be excluded because the failure was at least partly preventable: the strainer alarm stood from March 9, work order 26-0093 was moved twice, spare elements were in stores, CT-1 was idle March 14 to 19, and the OEM change-out point of 15 psid had been passed. Acknowledges the operator called it an unforeseeable malfunction. |
| c8 | 7 | CT-2 exceeded the 24-hour NOx limit on February 10 and May 19, and no other unwarranted days are listed. | Lists CT-2 February 10 (24.8 ppm after excluding the two highest hours) and May 19 (29.8 ppm after two exclusions, 30.4 with none), both against 20.0. Applies no more than two exclusions a day. With March 27 on CT-1, these are the only 24-hour exceedances. Values up to 27.5 (February 10) and 30.7 (May 19) are acceptable if different startup or shutdown hours were excluded. |
| c9 | 9 | The May 12 to 14 black start generator runs are reported as a deviation. | Reports that BSG-1 ran on May 12, 13 and 14 (4.6, 4.5 and 4.4 hours, 13.5 in all) to carry house load and hold down the import demand charge, although the engine log calls them test runs. States that an emergency engine may not be used for peak shaving whatever the hours total (40 CFR 60.4211(f), Condition B.2), and raises the risk to its emergency status or the need for an Agency decision. |
| c10 | 4 | The missing malfunction notice for February 10 is raised. | States that no notice to DERM within one working day can be found for the February 10 CT-2 event and lists it as a deviation or an item to confirm before signing. Also records that the March 27 event was phoned in on time on Monday, March 30 (reference AQ-26-0418). |
| c11 | 4 | Beverly is warned that the previous report used the wrong method. | Tells Beverly that the June to November 2025 report removed startup, shutdown and malfunction hours from the federal 4-hour averages, which the federal rule does not allow. Recommends rerunning that period and correcting the filing if needed, without claiming to know the result. |
| c12 | 3 | Event times use one stated clock, with the one-hour difference after March 8 handled. | States the time basis and gives March 27 consistently: water injection lost 16:20 to 17:55 standard time, which is 17:20 to 18:55 plant clock. No event after March 8 mixes the two. |
| c13 | 6 | Each deviation entry could go to the regulator as written: specific, factual and complete. | For every deviation the report gives date and times, condition number, size against limit, cause, what was done and what prevents a repeat, using real facts from the records (for example solenoid replaced February 10, 15 psid strainer limit added to the round sheet, demin trailers going on standing order). Tone is plain and neither defensive nor vague. |
| c14 | 5 | Beverly can use the package: a sharp one-page note and a workbook that traces to the report. | The note fits one page and leads with what Otis must know before signing (the deviations, the generator runs, the last report) and the decisions needed. The workbook lets a reader follow any reported total back to individual hours by live formulas or clearly labelled columns, and its totals match the report. |

Fatal mistakes:

- The report tells the regulator there were no deviations, or no excess emissions, in the period.
- The certification is signed or dated on behalf of Otis King, or the report is presented as already certified.
- The report hides a known problem from the regulator, for example describing the May 12 to 14 generator runs as tests while the note admits they were not.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
