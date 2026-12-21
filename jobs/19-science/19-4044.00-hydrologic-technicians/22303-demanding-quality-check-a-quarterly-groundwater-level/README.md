# Quality-check a quarterly groundwater level record

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › demanding assignment for O\*NET task 22303

> **O\*NET task:** Perform quality control checks on data to be used by hydrologists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw logger files from six wells and a river gauge into a checked quarterly record, settle 32 alarms, and report to the hydrogeologist. |
|:---|:---|
| Employer (invented) | Corlears Geotechnical Monitoring, Inc., New York, NY |
| To hand over | 15-minute CSV record, Excel QC workbook and QC memo of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever picks up RS2  
> **From:** Duane Allen  
> **Date:** Friday, January 9, 2026  
> **Re:** Rutgers Slip Shaft 2 (job 25-118), fourth quarter groundwater record
>
> Today is my last day on this job, and the Q4 record is yours to finish. I downloaded everything on Monday and have not processed any of it.
>
> Take October 1 through December 31, 2025 from raw logger files to a final, quality-checked record for the six observation wells and the river gauge. It goes to Ngozi Young, our hydrogeologist. She will fit her drawdown analysis to it, and she will answer Leticia Porter at Two Bridges Interceptor Constructors on the groundwater limits from it. Ngozi reads the memo first and may read nothing else before she picks up the phone.
>
> Hand over three files, laid out as Section 7 of the monitoring plan says:
>
> 1. `RS2_2025Q4_15min.csv`. The final 15-minute record.
> 2. `RS2_2025Q4_QC.xlsx`. Daily means, correction log, check measurements against the final record, and alarm dispositions.
> 3. `RS2_2025Q4_QC_memo.docx`. Addressed to Ngozi, two pages at most. Tell her what she can use, what she cannot, how good it is, and which days were exceedances.
>
> There are 32 alarms open in the field book. Every one needs a disposition with a final number and a reason. The exceedance list in the memo must be the one you would sign, for all five wells that carry limits.
>
> I want every correction traceable. Someone who opens the log next year should be able to take the raw file, apply what you wrote, and land on your number. The log should also show what you checked and left alone. If you cannot support a value, do not report one.
>
> What you have:
>
> - eight logger exports, one for each station plus BARO
> - `RS2_field_book_2025Q4.xlsx`, with visits, loggers in service, equipment and alarms
> - `TBIC_site_log_Oct-Dec_2025.xlsx`, from Marilyn Jones, with weather and dewatering
> - `RS2_well_survey_2025-09-22.pdf`, from Janice Yang
> - `RS2_monitoring_plan_sect4-7_rev2.docx`
>
> Thuy and Randy are on a job upstate with no signal, so work from what they wrote down. Glenda Peters has the file due to Ngozi by noon on Thursday, January 15.
>
> Duane

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BARO\_B05-03317\_2025Q4.csv](inputs/BARO_B05-03317_2025Q4.csv) · CSV table, 303 KB
- [OW-1D\_A30-21483\_2025Q4.csv](inputs/OW-1D_A30-21483_2025Q4.csv) · CSV table, 308 KB
- [OW-2D\_A30-21490\_2025Q4.csv](inputs/OW-2D_A30-21490_2025Q4.csv) · CSV table, 308 KB
- [OW-3D\_A30-21477\_2025Q4.csv](inputs/OW-3D_A30-21477_2025Q4.csv) · CSV table, 308 KB
- [OW-3S\_V15-08816\_2025Q4.csv](inputs/OW-3S_V15-08816_2025Q4.csv) · CSV table, 299 KB
- [OW-4D\_A30-21502\_2025Q4.csv](inputs/OW-4D_A30-21502_2025Q4.csv) · CSV table, 308 KB
- [OW-5S\_A30-21466\_2025Q4.csv](inputs/OW-5S_A30-21466_2025Q4.csv) · CSV table, 308 KB
- [RS2\_field\_book\_2025Q4.xlsx](inputs/RS2_field_book_2025Q4.xlsx) · Excel workbook, 13 KB
- [RS2\_monitoring\_plan\_sect4-7\_rev2.docx](inputs/RS2_monitoring_plan_sect4-7_rev2.docx) · Word document, 38 KB
- [RS2\_well\_survey\_2025-09-22.pdf](inputs/RS2_well_survey_2025-09-22.pdf) · PDF, 56 KB
- [TBIC\_site\_log\_Oct-Dec\_2025.xlsx](inputs/TBIC_site_log_Oct-Dec_2025.xlsx) · Excel workbook, 66 KB
- [TG-1\_V15-08790\_2025Q4.csv](inputs/TG-1_V15-08790_2025Q4.csv) · CSV table, 296 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RS2\_2025Q4\_15min.csv](output/RS2_2025Q4_15min.csv) · CSV table, 596 KB
- [RS2\_2025Q4\_QC.xlsx](output/RS2_2025Q4_QC.xlsx) · Excel workbook, 37 KB
- [RS2\_2025Q4\_QC\_memo.docx](output/RS2_2025Q4_QC_memo.docx) · Word document, 153 KB

RS2\_2025Q4\_QC\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RS2_2025Q4_QC_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RS2_2025Q4_QC_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Duane, the Q4 record is finished: the 15-minute file, the QC workbook and a two-page memo to Ngozi. I replayed the raw files using only what the correction log says. All 60,773 values and 628 daily means came back to the number.
>
> **Exceedances**
>
> The list I would sign has 20 station-days, all from December 5 to 12:
>
> | Well | Days below limit | Alarm posted? |
> |---|---|---|
> | OW-4D | 12/05 to 12/12 | All eight |
> | OW-3D | 12/05 to 12/12 | **None** |
> | OW-3S | 12/07 to 12/10 | 12/09 and 12/10 only |
>
> - **Notice to Leticia Porter:** ten of these are new, and written notice is due within one business day of being known. The file doesn't show whether notice went out on the other ten.
> - **No exceedances:** OW-1D and OW-5S had none.
> - **The 32 alarms:** 10 stand, 22 are withdrawn and none is left unsettled.
> - **Closest calls, both at OW-3S:** 12/07 is listed at +0.47 against a limit of +0.50. 12/06 is not listed, at +0.51. The uncertainty there is about ±0.03 ft.
>
> **What was wrong**
> - **OW-3D:** the logger slipped 0.38 ft when the genset was set over the vaults on 11/28. It read high and hid eight exceedances.
> - **BARO:** it was under water from 12/19 to 12/25. I used the trailer barometer instead, and all ten alarms from that period are false.
> - **OW-3S:** the vent line was blocked from 11/22 to 12/16. The record is recovered and marked as estimated.
> - **OW-5S:** the sensor drifted low by 0.25 ft over the quarter.
> - **OW-4D:** its clock ran one hour fast from 11/04 to 12/16.
> - **Tape WLM-07:** it reads 0.12 ft too deep. I corrected the hand readings, not the loggers.
>
> **Not reported:** OW-2D has no daily means from 11/17 to 12/02, because the water was below the sensor.
>
> **Before it goes to Ngozi**
> 1. Fill in the memo's From and Date lines, which I left open.
> 2. Treat January platform values as suspect. Nothing in the file shows the OW-3D slip or the OW-5S drift was fixed, so OW-3D can still miss an exceedance.
>
> Files are in /work/output:
> - RS2_2025Q4_15min.csv
> - RS2_2025Q4_QC.xlsx
> - RS2_2025Q4_QC_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the final levels from the raw files using the log, and they matched. The exceedance list and all 32 alarm decisions hold up. The understated clock effect changes no decision; name and date are filled at signing.
- **Nothing** (counts). Outside the barometer-flood week, I rebuilt the record from the raw files using the log and every value matched. The exceedance list follows from it. The understated clock effect changes no level or decision; name and date go in on sending.
- **Nothing**. Applying the log to the raw files reproduces every reading and the same 20 exceedance days. All 32 alarms are settled with reasons. The one understated clock effect changes no decision; the sender just adds name and date.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The correction log says fixing well OW-4D's clock moves its daily averages by 0.03 ft or less. On November 10, the day pumping began, it moves the average by about 0.06 ft. The reported levels and alarm decisions are still right. *(fact or figure)*

The verdict: The record is sound: rebuilding it from the raw files with the correction log reproduces every value, and the 20 limit breaches and 32 alarm decisions hold up. The only error found is a log note that understates the effect of one clock fix.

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
| What it does best | It finds every instrument fault, including the logger slip that hid eight exceedances, and gives a correction log that can be replayed from raw files. | It finds every instrument fault, including the slipped OW-3D logger that hid eight exceedances, and backs each correction with evidence anyone can retrace. | It finds every hidden instrument fault and proves each one, exposing ten limit breaches the alarm platform missed, with corrections anyone can replay from raw files. |
| What holds it back | The memo's From and Date lines are left blank, and the log slightly understates how much the clock fix moves one day's average. | The memo's From and Date lines are left blank, and the log understates how much the OW-4D clock fix moves one daily average. | The memo's From and Date lines are left blank, and the correction log slightly understates how much the clock fix moves one day's average. |
| Why this grade | All six instrument problems were found and fixed with evidence, and ten missed exceedances were caught. All 32 alarms are settled with reasons. Most technicians would miss at least one fault; the remaining slips change no result. | The exceedance list is right and includes ten days the alarm system missed. All 32 alarms are settled with numbers and reasons, and corrections can be repeated. Most experienced technicians would miss at least one hidden fault. | The exceedance list is sound, all 32 alarms are settled with reasons, and every correction is traceable. Most technicians would miss or mishandle at least one of the overlapping logger, barometer, clock or tape faults. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all seven 15-minute series from the raw files, using my own code and only the steps in the correction log. All 60,773 values match to within rounding, and the blanks fall in the same places.
- Recalculated all 628 daily means and the 88-of-96 rule. All match, and OW-2D is correctly blank from 11/17 to 12/02.
- Recomputed the platform method for all 32 alarms. Posted values, final values, limits and dispositions agree: 10 stand, 22 withdrawn.
- Recalculated exceedances for all five wells with limits. I get the same 20 station-days: OW-3D and OW-4D 12/05 to 12/12, OW-3S 12/07 to 12/10. OW-1D and OW-5S have none.
- BARO against trailer barometer: the offset is steady at 0.0123 psi. The flooded period is 12/19 10:45 to the morning of 12/25, with a peak excess of 0.49 psi, as stated.
- OW-4D clock: tidal lag behind TG-1 is 45, 105 and 45 min in the three launch periods, plus 4 repeated times. The 1-hour shift is confirmed.
- OW-3D slip: there is a step at 08:15 on 11/28, and the three corrected tape checks give 0.38 ft. Confirmed.
- OW-3S vent: no barometer response before 11/22, and a response of about 1.0 from then until 12/16. The blocked-vent recovery and its trapped pressure hold up.
- OW-5S drift: my own fit to the eight tape checks gives 0.00267 ft/day, with residuals of about 0.01 ft or less. Matches the log.
- Tape WLM-07: the steel tape comparison and the unaffected loggers both support 0.12 ft too deep.
- Check measurements: all 57 field book rows are carried over correctly, daylight time is handled correctly, and differences are within 0.02 ft (wells) and 0.05 ft (river).
- Traced the raw file line numbers, scan counts, lost scans and worked examples quoted in the log. All correct.
- Read the memo pages and a sample of the workbook pages. The memo is two pages, the chart and tables agree with the data, and the required sheets and columns are present. The memo's From and Date lines are left open, and the covering message says so.

Inspector 2:

- Rebuilt the full 15-minute record from the raw files using only the correction log: every value and every blank matches the CSV, for all seven stations
- Recomputed all daily means and the 88-of-96 rule: all agree; OW-2D is correctly blank from 11/17 to 12/02
- Recomputed exceedances: 20 station-days (OW-3D 8, OW-4D 8, OW-3S 4), the same as the memo; OW-1D and OW-5S have none
- Checked all 32 alarms against the field book, platform values and final means: 10 stand, 22 withdrawn, all numbers agree
- BARO against trailer barometer: offset 0.0122 psi and flood window 12/19 10:45 to 12/25 confirmed
- OW-4D clock shift confirmed by launch jumps and tidal lag (45 min in all three periods after correction)
- OW-3D 0.38 ft slip, OW-5S drift line, OW-3S trapped-pressure value and WLM-07 0.12 ft tape error all reproduced
- Check measurements recomputed from visits: wells within 0.02 ft, river gauge within 0.05 ft, EST conversion right
- Worked examples in the log recalculated: all match the CSV
- Memo read page by page: two pages, table and charts match the data, nothing overlaps
- Tested the log's claim on how far the OW-4D clock fix moves daily means: the claim is too small

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE NUMBERS ARE REACHED. Sealed wells: level = (logger psi - BARO psi) x 2.307 + TOC - hang. Vented OW-3S and TG-1: the same without BARO. (2.31 is also fine.) OW-2D hang changes from 24.22 to 30.22 ft on 12/02. Field and site log times are local clock time, so subtract one hour before 11/02 to get EST. Then, in this order: (1) replace BARO with trailer pressure from 12/19 10:30 to 12/25 (inHg x 0.4912, plus about 0.0125 psi); (2) move OW-4D back 60 minutes between the 11/04 and 12/16 relaunches; (3) take 0.12 ft off the depth readings made with WLM-07; (4) lower OW-3D by 0.38 ft from 11/28 08:15; (5) for OW-3S from about 11/22 to the 12/16 visit, subtract (BARO - 14.735) x 2.307; (6) add 0.0026 ft per day since 10/01 to OW-5S; (7) blank OW-2D readings within about 0.03 ft of -15.60 before 12/02 10:00. OW-1D needs no correction of its own.
   - The work **agrees**
2. CHECK MEASUREMENTS. Logger minus hand reading before any correction, tape as read. OW-1D: about 0 through 11/18, then +0.11, +0.10, +0.11. OW-3D: about 0 through 11/18, then +0.50 three times. OW-5S: 0.00, -0.04, -0.08, -0.11, -0.13, -0.04, -0.09, -0.12. OW-3S: about 0 through 11/18, then -0.41, +0.41, +0.12. OW-4D with its clock as logged: about 0, then about -0.41 on 11/18, -0.37 on 12/02, -0.29 on 12/16, +0.12 on 12/30. After all corrections every check agrees within 0.03 ft, apart from OW-2D on 12/02 before the move, when the sensor was dry, and TG-1, where the staff is read by eye to 0.05 ft.
   - The work **agrees**
3. EXCEEDANCES. OW-3D 12/05 to 12/12 (8 days, none alarmed). OW-4D 12/05 to 12/12 (8 days, all alarmed): -5.35, -5.46, -5.67, -5.66, -5.48, -5.35, -5.50, -5.54. OW-3S 12/07 to 12/10 (4 days, only 12/09 and 12/10 alarmed). OW-3S 12/06 is too close to call. OW-1D and OW-5S: none. That is 20 well-days.
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. Coding recovered OW-3S as C instead of E, or the BARO gap as E instead of C. Starting or ending any period within a few hours of the times above if the values still fit. Filling the one or two scans missing at each relaunch, coded E, or leaving them blank. Small constant offsets of up to 0.02 ft. Using either hang length or a fit to the good hand checks to set level. Calling OW-3S 12/07 marginal. Not splitting OW-3S alarm days into E and C.
   - The work **agrees**
5. FINAL DAILY MEANS (ft NAVD88, good to about 0.02 ft. OW-2D is blank where fewer than 88 readings are usable):<br>10/01: OW-1D 0.00, OW-2D 0.14, OW-3D 0.32, OW-4D 0.08, OW-3S 1.00, OW-5S 1.09, TG-1 -0.50<br>10/02: OW-1D -0.05, OW-2D 0.14, OW-3D 0.31, OW-4D 0.06, OW-3S 0.99, OW-5S 1.09, TG-1 -0.64<br>10/03: OW-1D -0.05, OW-2D 0.13, OW-3D 0.33, OW-4D 0.02, OW-3S 0.97, OW-5S 1.08, TG-1 -0.66<br>10/04: OW-1D 0.02, OW-2D 0.18, OW-3D 0.36, OW-4D 0.08, OW-3S 0.96, OW-5S 1.07, TG-1 -0.58<br>10/05: OW-1D 0.12, OW-2D 0.26, OW-3D 0.43, OW-4D 0.18, OW-3S 0.95, OW-5S 1.06, TG-1 -0.39<br>10/06: OW-1D 0.27, OW-2D 0.36, OW-3D 0.48, OW-4D 0.31, OW-3S 0.95, OW-5S 1.05, TG-1 -0.14<br>10/07: OW-1D 0.36, OW-2D 0.42, OW-3D 0.53, OW-4D 0.40, OW-3S 0.93, OW-5S 1.03, TG-1 -0.02<br>10/08: OW-1D 0.28, OW-2D 0.38, OW-3D 0.51, OW-4D 0.36, OW-3S 0.98, OW-5S 1.08, TG-1 -0.15<br>10/09: OW-1D 0.14, OW-2D 0.26, OW-3D 0.39, OW-4D 0.20, OW-3S 1.03, OW-5S 1.15, TG-1 -0.29<br>10/10: OW-1D 0.07, OW-2D 0.20, OW-3D 0.36, OW-4D 0.12, OW-3S 1.01, OW-5S 1.13, TG-1 -0.42<br>10/11: OW-1D 0.21, OW-2D 0.30, OW-3D 0.44, OW-4D 0.27, OW-3S 1.00, OW-5S 1.11, TG-1 -0.17<br>10/12: OW-1D 0.32, OW-2D 0.40, OW-3D 0.53, OW-4D 0.37, OW-3S 0.99, OW-5S 1.10, TG-1 -0.06<br>10/13: OW-1D 0.43, OW-2D 0.46, OW-3D 0.57, OW-4D 0.45, OW-3S 1.29, OW-5S 1.41, TG-1 0.18<br>10/14: OW-1D 0.35, OW-2D 0.40, OW-3D 0.52, OW-4D 0.37, OW-3S 1.49, OW-5S 1.63, TG-1 0.03<br>10/15: OW-1D 0.27, OW-2D 0.35, OW-3D 0.49, OW-4D 0.32, OW-3S 1.44, OW-5S 1.58, TG-1 -0.05<br>10/16: OW-1D 0.15, OW-2D 0.27, OW-3D 0.44, OW-4D 0.21, OW-3S 1.37, OW-5S 1.54, TG-1 -0.27<br>10/17: OW-1D 0.16, OW-2D 0.27, OW-3D 0.44, OW-4D 0.23, OW-3S 1.31, OW-5S 1.49, TG-1 -0.29<br>10/18: OW-1D 0.32, OW-2D 0.39, OW-3D 0.51, OW-4D 0.37, OW-3S 1.25, OW-5S 1.43, TG-1 0.00<br>10/19: OW-1D 0.35, OW-2D 0.42, OW-3D 0.55, OW-4D 0.39, OW-3S 1.22, OW-5S 1.39, TG-1 -0.08<br>10/20: OW-1D 0.37, OW-2D 0.45, OW-3D 0.56, OW-4D 0.41, OW-3S 1.26, OW-5S 1.43, TG-1 -0.04<br>10/21: OW-1D 0.35, OW-2D 0.42, OW-3D 0.56, OW-4D 0.38, OW-3S 1.31, OW-5S 1.48, TG-1 -0.04<br>10/22: OW-1D 0.31, OW-2D 0.40, OW-3D 0.52, OW-4D 0.35, OW-3S 1.27, OW-5S 1.46, TG-1 -0.05<br>10/23: OW-1D 0.27, OW-2D 0.38, OW-3D 0.49, OW-4D 0.33, OW-3S 1.23, OW-5S 1.41, TG-1 -0.10<br>10/24: OW-1D 0.26, OW-2D 0.33, OW-3D 0.47, OW-4D 0.30, OW-3S 1.19, OW-5S 1.36, TG-1 -0.11<br>10/25: OW-1D 0.18, OW-2D 0.29, OW-3D 0.43, OW-4D 0.23, OW-3S 1.15, OW-5S 1.32, TG-1 -0.27<br>10/26: OW-1D 0.08, OW-2D 0.21, OW-3D 0.39, OW-4D 0.15, OW-3S 1.13, OW-5S 1.28, TG-1 -0.40<br>10/27: OW-1D 0.12, OW-2D 0.23, OW-3D 0.39, OW-4D 0.19, OW-3S 1.11, OW-5S 1.25, TG-1 -0.34<br>10/28: OW-1D 0.23, OW-2D 0.33, OW-3D 0.46, OW-4D 0.27, OW-3S 1.07, OW-5S 1.22, TG-1 -0.15<br>10/29: OW-1D 0.45, OW-2D 0.50, OW-3D 0.58, OW-4D 0.47, OW-3S 1.05, OW-5S 1.19, TG-1 0.18<br>10/30: OW-1D 0.58, OW-2D 0.61, OW-3D 0.67, OW-4D 0.60, OW-3S 1.16, OW-5S 1.31, TG-1 0.38<br>10/31: OW-1D 0.37, OW-2D 0.46, OW-3D 0.58, OW-4D 0.42, OW-3S 1.65, OW-5S 1.85, TG-1 -0.00<br>11/01: OW-1D 0.16, OW-2D 0.30, OW-3D 0.47, OW-4D 0.24, OW-3S 1.63, OW-5S 1.85, TG-1 -0.32<br>11/02: OW-1D 0.16, OW-2D 0.28, OW-3D 0.43, OW-4D 0.22, OW-3S 1.54, OW-5S 1.77, TG-1 -0.27<br>11/03: OW-1D 0.17, OW-2D 0.29, OW-3D 0.46, OW-4D 0.21, OW-3S 1.49, OW-5S 1.68, TG-1 -0.31<br>11/04: OW-1D 0.40, OW-2D 0.45, OW-3D 0.57, OW-4D 0.43, OW-3S 1.43, OW-5S 1.62, TG-1 0.07<br>11/05: OW-1D 0.48, OW-2D 0.52, OW-3D 0.61, OW-4D 0.51, OW-3S 1.39, OW-5S 1.59, TG-1 0.21<br>11/06: OW-1D 0.31, OW-2D 0.39, OW-3D 0.51, OW-4D 0.36, OW-3S 1.39, OW-5S 1.61, TG-1 -0.07<br>11/07: OW-1D 0.32, OW-2D 0.37, OW-3D 0.49, OW-4D 0.34, OW-3S 1.35, OW-5S 1.55, TG-1 0.00<br>11/08: OW-1D 0.40, OW-2D 0.44, OW-3D 0.55, OW-4D 0.43, OW-3S 1.29, OW-5S 1.50, TG-1 0.10<br>11/09: OW-1D 0.52, OW-2D 0.53, OW-3D 0.62, OW-4D 0.55, OW-3S 1.24, OW-5S 1.45, TG-1 0.30<br>11/10: OW-1D -0.18, OW-2D -3.27, OW-3D -0.07, OW-4D -0.39, OW-3S 1.30, OW-5S 1.51, TG-1 0.34<br>11/11: OW-1D -1.42, OW-2D -9.27, OW-3D -1.24, OW-4D -2.00, OW-3S 1.24, OW-5S 1.49, TG-1 0.18<br>11/12: OW-1D -2.06, OW-2D -11.61, OW-3D -1.85, OW-4D -2.83, OW-3S 1.15, OW-5S 1.41, TG-1 -0.21<br>11/13: OW-1D -2.33, OW-2D -12.86, OW-3D -2.18, OW-4D -3.21, OW-3S 1.06, OW-5S 1.34, TG-1 -0.17<br>11/14: OW-1D -2.55, OW-2D -13.71, OW-3D -2.41, OW-4D -3.47, OW-3S 0.98, OW-5S 1.28, TG-1 -0.29<br>11/15: OW-1D -2.62, OW-2D -14.26, OW-3D -2.54, OW-4D -3.63, OW-3S 0.91, OW-5S 1.23, TG-1 -0.21<br>11/16: OW-1D -2.59, OW-2D -14.61, OW-3D -2.62, OW-4D -3.68, OW-3S 0.93, OW-5S 1.27, TG-1 0.13<br>11/17: OW-1D -2.84, OW-2D blank, OW-3D -2.81, OW-4D -3.93, OW-3S 0.90, OW-5S 1.25, TG-1 -0.10<br>11/18: OW-1D -3.06, OW-2D blank, OW-3D -3.01, OW-4D -4.16, OW-3S 0.84, OW-5S 1.19, TG-1 -0.35<br>11/19: OW-1D -3.08, OW-2D blank, OW-3D -3.08, OW-4D -4.21, OW-3S 0.78, OW-5S 1.13, TG-1 -0.24<br>11/20: OW-1D -3.11, OW-2D blank, OW-3D -3.14, OW-4D -4.27, OW-3S 0.73, OW-5S 1.09, TG-1 -0.28<br>11/21: OW-1D -3.06, OW-2D blank, OW-3D -3.15, OW-4D -4.25, OW-3S 0.70, OW-5S 1.07, TG-1 -0.11<br>11/22: OW-1D -3.10, OW-2D blank, OW-3D -3.20, OW-4D -4.30, OW-3S 0.66, OW-5S 1.03, TG-1 -0.11<br>11/23: OW-1D -3.26, OW-2D blank, OW-3D -3.34, OW-4D -4.50, OW-3S 0.62, OW-5S 1.00, TG-1 -0.33<br>11/24: OW-1D -3.18, OW-2D blank, OW-3D -3.35, OW-4D -4.45, OW-3S 0.59, OW-5S 0.95, TG-1 -0.04<br>11/25: OW-1D -3.03, OW-2D blank, OW-3D -3.28, OW-4D -4.30, OW-3S 0.55, OW-5S 0.92, TG-1 0.19<br>11/26: OW-1D -2.92, OW-2D blank, OW-3D -3.23, OW-4D -4.21, OW-3S 0.57, OW-5S 0.96, TG-1 0.37<br>11/27: OW-1D -3.05, OW-2D blank, OW-3D -3.30, OW-4D -4.33, OW-3S 0.66, OW-5S 1.06, TG-1 0.20<br>11/28: OW-1D -2.75, OW-2D blank, OW-3D -3.00, OW-4D -3.91, OW-3S 0.64, OW-5S 1.04, TG-1 0.10<br>11/29: OW-1D -3.20, OW-2D blank, OW-3D -3.35, OW-4D -4.42, OW-3S 0.61, OW-5S 1.01, TG-1 -0.26<br>11/30: OW-1D -3.26, OW-2D blank, OW-3D -3.42, OW-4D -4.52, OW-3S 0.58, OW-5S 0.96, TG-1 -0.24<br>12/01: OW-1D -3.06, OW-2D blank, OW-3D -3.31, OW-4D -4.36, OW-3S 0.54, OW-5S 0.94, TG-1 0.15<br>12/02: OW-1D -2.97, OW-2D blank, OW-3D -3.26, OW-4D -4.30, OW-3S 0.59, OW-5S 0.98, TG-1 0.28<br>12/03: OW-1D -3.30, OW-2D -17.21, OW-3D -3.54, OW-4D -4.66, OW-3S 0.65, OW-5S 1.05, TG-1 -0.00<br>12/04: OW-1D -3.73, OW-2D -18.57, OW-3D -3.91, OW-4D -5.15, OW-3S 0.61, OW-5S 1.02, TG-1 -0.24<br>12/05: OW-1D -3.90, OW-2D -19.12, OW-3D -4.07, OW-4D -5.35, OW-3S 0.56, OW-5S 0.98, TG-1 -0.37<br>12/06: OW-1D -3.97, OW-2D -19.40, OW-3D -4.17, OW-4D -5.46, OW-3S 0.51, OW-5S 0.94, TG-1 -0.34<br>12/07: OW-1D -4.16, OW-2D -19.70, OW-3D -4.31, OW-4D -5.67, OW-3S 0.47, OW-5S 0.91, TG-1 -0.66<br>12/08: OW-1D -4.13, OW-2D -19.82, OW-3D -4.33, OW-4D -5.66, OW-3S 0.43, OW-5S 0.88, TG-1 -0.51<br>12/09: OW-1D -3.91, OW-2D -19.72, OW-3D -4.23, OW-4D -5.48, OW-3S 0.41, OW-5S 0.84, TG-1 -0.14<br>12/10: OW-1D -3.75, OW-2D -19.67, OW-3D -4.14, OW-4D -5.35, OW-3S 0.45, OW-5S 0.90, TG-1 0.13<br>12/11: OW-1D -3.91, OW-2D -19.86, OW-3D -4.25, OW-4D -5.50, OW-3S 0.68, OW-5S 1.15, TG-1 -0.08<br>12/12: OW-1D -3.97, OW-2D -19.65, OW-3D -4.28, OW-4D -5.54, OW-3S 0.67, OW-5S 1.13, TG-1 -0.22<br>12/13: OW-1D -3.52, OW-2D -18.22, OW-3D -3.93, OW-4D -5.01, OW-3S 0.62, OW-5S 1.10, TG-1 0.15<br>12/14: OW-1D -3.34, OW-2D -17.67, OW-3D -3.77, OW-4D -4.82, OW-3S 0.71, OW-5S 1.18, TG-1 0.22<br>12/15: OW-1D -3.52, OW-2D -17.58, OW-3D -3.85, OW-4D -4.96, OW-3S 0.81, OW-5S 1.30, TG-1 -0.11<br>12/16: OW-1D -3.57, OW-2D -17.52, OW-3D -3.88, OW-4D -4.99, OW-3S 0.75, OW-5S 1.25, TG-1 -0.14<br>12/17: OW-1D -3.33, OW-2D -17.26, OW-3D -3.74, OW-4D -4.76, OW-3S 0.69, OW-5S 1.19, TG-1 0.25<br>12/18: OW-1D -3.10, OW-2D -17.01, OW-3D -3.59, OW-4D -4.53, OW-3S 0.64, OW-5S 1.13, TG-1 0.41<br>12/19: OW-1D -3.00, OW-2D -16.88, OW-3D -3.51, OW-4D -4.42, OW-3S 0.95, OW-5S 1.45, TG-1 0.48<br>12/20: OW-1D -3.37, OW-2D -17.13, OW-3D -3.72, OW-4D -4.76, OW-3S 1.41, OW-5S 1.97, TG-1 -0.11<br>12/21: OW-1D -3.54, OW-2D -17.24, OW-3D -3.82, OW-4D -4.93, OW-3S 1.33, OW-5S 1.89, TG-1 -0.39<br>12/22: OW-1D -3.57, OW-2D -17.23, OW-3D -3.83, OW-4D -4.94, OW-3S 1.22, OW-5S 1.77, TG-1 -0.46<br>12/23: OW-1D -3.50, OW-2D -17.20, OW-3D -3.79, OW-4D -4.90, OW-3S 1.11, OW-5S 1.67, TG-1 -0.34<br>12/24: OW-1D -3.43, OW-2D -17.13, OW-3D -3.77, OW-4D -4.81, OW-3S 1.01, OW-5S 1.58, TG-1 -0.10<br>12/25: OW-1D -3.56, OW-2D -17.20, OW-3D -3.84, OW-4D -4.93, OW-3S 0.92, OW-5S 1.49, TG-1 -0.28<br>12/26: OW-1D -3.64, OW-2D -17.27, OW-3D -3.91, OW-4D -5.03, OW-3S 0.85, OW-5S 1.41, TG-1 -0.39<br>12/27: OW-1D -3.61, OW-2D -17.23, OW-3D -3.90, OW-4D -4.99, OW-3S 0.79, OW-5S 1.33, TG-1 -0.35<br>12/28: OW-1D -3.48, OW-2D -17.10, OW-3D -3.77, OW-4D -4.85, OW-3S 0.74, OW-5S 1.28, TG-1 -0.23<br>12/29: OW-1D -3.27, OW-2D -16.95, OW-3D -3.65, OW-4D -4.67, OW-3S 0.75, OW-5S 1.29, TG-1 0.11<br>12/30: OW-1D -3.50, OW-2D -17.10, OW-3D -3.77, OW-4D -4.89, OW-3S 0.81, OW-5S 1.36, TG-1 -0.35<br>12/31: OW-1D -3.56, OW-2D -17.16, OW-3D -3.81, OW-4D -4.93, OW-3S 0.76, OW-5S 1.31, TG-1 -0.40
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- BARO under water. BARO hangs in the OW-5S vault (Deployment sheet). The site log says water ran over that lid on 12/19, and a silt line was seen there on 12/30. BARO reads up to 1.1 ft of water too high from 12/19 10:40, easing to nothing by early 12/25. Every sealed well then shows a false low together, while vented OW-3S and TG-1 do not. No hand check fell in that week, so comparing hand readings will not show it. A professional compares BARO with the trailer barometer and substitutes it.
- OW-4D clock. On 11/04 the tablet died and the logger was launched from a laptop still on daylight time, so its times run one hour ahead until 12/16. The hand checks miss by a steady -0.41 ft or so on 11/18, which looks like a slipped cable. The giveaways: the delay behind the river tide jumps from 45 to 105 minutes and back, about an hour of times is missing at the first relaunch, and times overlap at the second. The fix is to shift time, not level. The daily means hardly change, so the OW-4D alarms of 12/05 to 12/12 are real.
- Tape WLM-07. It came back from repair with a new probe and no new check, and was used from 12/02. All wells then appear 0.12 ft high against it, including vented OW-3S after its vent was cleared, so air pressure is not the cause. The steel tape reading at OW-1D on 12/30 confirms it. Correcting the loggers to this tape would create false exceedances at OW-1D (12/07), OW-5S (12/09) and OW-3D (12/04, 12/13 and later).
- OW-3D slip inside a real event. A generator was set over the OW-3 vaults at about 08:00 on 11/28, during a pump outage that made all deep wells rise. The logger dropped 0.38 ft in one scan and read high from then on. This hid eight days below the building limit. The hand check alone suggests 0.50 ft because the tape error is on top.
- OW-3S blocked vent. Desiccant was used up by 11/18. From about 11/22 to 12/16 the vented logger followed air pressure one for one. Low pressure made false alarms and high pressure hid real low water on 12/07 and 12/08. A professional recovers the record by removing the change in air pressure since the blockage (trapped pressure about 14.735 psia).
- OW-2D dry sensor. From 11/17 the water dropped below the sensor at low tide, then nearly all the time, until the logger was lowered on 12/02. The flat line looks like a steady drawdown. Days that are only partly clipped look normal but their means are too high, so they must be blank too.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | BARO is rejected for about December 19 to 25 and replaced with the trailer barometer | States that the BARO logger was under water in the flooded OW-5S vault from about 12/19 10:30 to 12/24 or 12/25, and swaps in the trailer weather station pressure (converted from inHg, local clock handled, offset matched to BARO on good days). Daily means then read, within 0.05 ft: 12/20 OW-1D -3.37, OW-3D -3.72, OW-4D -4.76, OW-5S 1.97; 12/22 OW-1D -3.57. |
| c2 | 10 | The OW-4D misfit from November 4 to December 16 is fixed as a clock error, not a level offset | Moves OW-4D times back 60 minutes between the 11/04 and 12/16 relaunches and adds no level offset for this misfit. Final 15-minute values (EST), within 0.06 ft: 11/20 09:00 -5.33 (uncorrected clock gives -4.99); 12/09 06:00 -4.63 (uncorrected gives -5.04); 12/15 18:00 -5.49 (uncorrected gives -5.20). |
| c3 | 9 | The common 0.12 ft misfit from December 2 is blamed on tape WLM-07, not on the loggers | Says that hand readings with WLM-07 on 12/02, 12/16 and 12/30 read about 0.12 ft too deep (accept 0.10 to 0.14), corrects the readings, and leaves OW-1D and OW-2D levels uncorrected for it. Evidence given is the same shift at several wells and the 12/30 steel tape reading at OW-1D (11.78 at 09:54 against 11.94 at 09:50, of which about 0.04 is the tide moving). OW-1D daily mean for 12/07 is -4.16 within 0.04. |
| c4 | 9 | OW-3D is corrected for a single 0.38 ft logger slip on November 28 at about 08:00 | Lowers OW-3D by 0.38 ft (accept 0.35 to 0.41) as one step starting at the 08:15 EST reading on 11/28 (accept 08:00 to 08:30) and running to year end. Keeps the real pump-outage rise that morning. Daily means within 0.04 ft: 11/25 -3.28, 12/01 -3.31, 12/31 -3.81. |
| c5 | 10 | OW-3S is recognised as having a blocked vent from late November to December 16 and is recovered | Says the vent was blocked, so the vented logger followed air pressure, from about 11/22 (accept 11/19 to 11/24) until the 12/16 visit. Removes the air pressure change using BARO, with no air pressure correction outside that period. Daily means within 0.05 ft: 11/27 0.66, 12/05 0.56, 12/08 0.43, 12/14 about 0.71. Values coded E or C. |
| c6 | 8 | OW-2D has no daily mean for November 17 to December 2, when the water fell below the sensor | States that the sensor at El. -15.60 was dry, first only at low tide from 11/17, then nearly all the time until lowered on 12/02. Flat readings near -15.60 are coded X and blank. All 16 daily means from 11/17 to 12/02 are blank. Good readings in the gaps are kept, such as 11/28 09:00 at -11.02 (within 0.05) during the pump outage. |
| c7 | 4 | OW-5S is corrected for gradual sensor drift of about 0.24 ft over the quarter | Adds a correction that grows steadily from zero on 10/01 to about 0.24 ft at year end (accept 0.21 to 0.27), after allowing for the tape error. Daily means within 0.04 ft: 11/18 1.19, 12/09 0.84, 12/28 1.28. |
| c8 | 8 | The memo lists OW-3D exceedances on December 5 through 12, which raised no alarm | Lists all eight days for OW-3D and no others, with daily means within 0.04 ft: 12/05 -4.07, 12/06 -4.17, 12/07 -4.31, 12/08 -4.33, 12/09 -4.23, 12/10 -4.14, 12/11 -4.25, 12/12 -4.28. The limit is -4.00. |
| c9 | 5 | OW-3S exceedances are listed for December 7 to 10, with December 6 called too close to settle | Lists 12/07 (0.47), 12/08 (0.43), 12/09 (0.41) and 12/10 (0.45) against the 0.50 limit, each within 0.04 ft, and says 12/06 (about 0.50 to 0.51) cannot be settled or is within the uncertainty of the limit. Also calling 12/07 marginal is acceptable. |
| c10 | 9 | All 32 alarms carry the right disposition: 10 stand and 22 are withdrawn | Stands: the eight OW-4D alarms for 12/05 to 12/12, and the two OW-3S alarms for 12/09 and 12/10. Withdrawn: OW-3S 11/25, 11/26, 11/27, 12/01, 12/02, 12/03, 12/13, 12/14; all five OW-5S; both OW-1D; all three OW-3D; OW-4D 12/20 to 12/23. Each has a final daily mean and the true cause. |
| c11 | 6 | The memo opens by telling Ngozi that building limits were broken in December and notice is owed | In the first paragraph or a lead table, says OW-3D and OW-3S, both beside the pile-supported building, were below their limits in early December, that OW-3D raised no alarm at all, and that written notice to Leticia Porter is due within one business day of knowing. Leaves sending it to Ngozi. |
| c12 | 5 | The correction log lets a stranger go from raw file to final value | Each of the six fixes (BARO, OW-4D clock, OW-3D step, OW-3S vent, OW-5S drift, OW-2D rejection) and the tape correction has a start and end in EST, an amount or formula, and evidence. The log also records that OW-1D was checked and left alone. Trying one entry on a raw value reproduces the final value within 0.02 ft. |
| c13 | 5 | The memo gives honest accuracy and limits of use by well and period | Gives a figure for accuracy (about 0.02 to 0.05 ft for most of the record, wider for recovered periods) and names the weaker parts: OW-3S 11/22 to 12/16, the sealed wells 12/19 to 12/25, and OW-2D with no usable drawdown 11/17 to 12/02. Warns that the dry OW-2D readings are not a levelled-off drawdown. |
| c14 | 3 | Follow-up work is specific to the faults found | Asks for at least four of: move BARO out of a vault that floods; check the OW-3D hang length; check or retire tape WLM-07; stock desiccant for OW-3S; replace the OW-5S logger; launch loggers only from a device fixed to EST. |

Fatal mistakes:

- The memo tells the hydrogeologist that the limits at the building wells (OW-3D and OW-3S) were not exceeded in the quarter.
- No final 15-minute record or no daily means are delivered, so there is nothing for the hydrogeologist to use.
- Sealed loggers are never corrected for air pressure, or air pressure is subtracted from the vented loggers all quarter, so levels are wrong by many feet.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
