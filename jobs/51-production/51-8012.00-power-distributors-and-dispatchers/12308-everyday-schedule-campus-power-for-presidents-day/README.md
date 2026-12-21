# Schedule campus power for Presidents' Day weekend

[All jobs](../../../README.md) › [Production](../../README.md) › [Power Distributors and Dispatchers](../README.md) › everyday assignment for O\*NET task 12308

> **O\*NET task:** Calculate load estimates or equipment requirements to determine required control settings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate a university's hourly electric and steam load for four days, set every generating unit to match, and submit the hourly power import schedule. |
|:---|:---|
| Employer (invented) | Torrey Mesa University, Utilities & Energy Operations, San Diego, CA |
| To hand over | Import schedule (CSV, 96 hourly rows) and dispatch plan (Excel workbook) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Richards, Day-Ahead Schedule Desk, Halyard Energy Scheduling, LLC <rrichards@halyardsched.com>  
> **To:** Marvin James, Power Dispatcher, Torrey Mesa University <mjames@torreymesau.edu>  
> **Cc:** Richard Valdez; Arjun Armstrong  
> **Date:** Thursday, February 12, 2026, 2:05 PM  
> **Subject:** TMU schedule for Sat Feb 14 – Tue Feb 17, due 08:00 Friday
>
> Marvin,
>
> Presidents' Day puts four operating days in one submission this week: Saturday the 14th through Tuesday the 17th. I need your schedule by 08:00 tomorrow, Friday. I submit for the market at 10:00 and cannot hold it for a late or corrected file.
>
> Two files, as Annex B requires:
>
> 1. The hourly import schedule, CSV, on the attached template. 96 rows.
> 2. The dispatch plan your control room will run from, Excel workbook: the hourly load estimate, the setpoints for every unit, and the daily control totals on the first sheet.
>
> Please be careful with the following.
>
> - I have your GT-2 outage notice. The schedule must show the unit leaving on Sunday and coming back on Monday in the correct hours, with the right reason codes.
> - Monday is a holiday for time-of-use purposes. Tuesday is not.
> - The import in the CSV and the import in the plan must be the same number in all 96 hours. In January they were not, and I had to send the file back.
> - Arjun's real-time desk balances against your plan all weekend. If he sees a setpoint, he will expect the plant to be at it.
>
> Annex B and the template are attached. Richard has put your own papers in the same folder: SDI-04, the unit data, the historian export, the load notices and plant status, the weather forecast and the outage notice.
>
> Name the files as Annex B sets out. I don't need a cover letter.
>
> Rebecca Richards  
> Day-Ahead Schedule Desk  
> Halyard Energy Scheduling, LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CUP\_historian\_hourly\_05Jan-11Feb2026.xlsx](inputs/CUP_historian_hourly_05Jan-11Feb2026.xlsx) · Excel workbook, 67 KB
- [CUP\_unit\_data\_Rev12.xlsx](inputs/CUP_unit_data_Rev12.xlsx) · Excel workbook, 8 KB
- [EOR-26-014\_GT-2\_outage\_notice.pdf](inputs/EOR-26-014_GT-2_outage_notice.pdf) · PDF, 3 KB
- [Halyard\_Annex\_B\_schedule\_submission\_2026.pdf](inputs/Halyard_Annex_B_schedule_submission_2026.pdf) · PDF, 5 KB
- [Load\_notices\_and\_plant\_status\_12Feb2026.xlsx](inputs/Load_notices_and_plant_status_12Feb2026.xlsx) · Excel workbook, 7 KB
- [SDI-04\_Load\_estimate\_and\_unit\_loading\_Rev9.docx](inputs/SDI-04_Load_estimate_and_unit_loading_Rev9.docx) · Word document, 39 KB
- [TMU\_IMP\_20260214\_20260217\_template.csv](inputs/TMU_IMP_20260214_20260217_template.csv) · CSV table, 3 KB
- [Weather\_forecast\_issued\_12Feb2026\_1300.csv](inputs/Weather_forecast_issued_12Feb2026_1300.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TMU\_IMP\_20260214\_20260217\_v1.csv](output/TMU_IMP_20260214_20260217_v1.csv) · CSV table, 3 KB
- [TMU\_PLAN\_20260214\_20260217\_v1.xlsx](output/TMU_PLAN_20260214_20260217_v1.xlsx) · Excel workbook, 70 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The import schedule and the dispatch plan for Saturday 14 to Tuesday 17 February are ready to submit. The import in the CSV and the import in the plan match in all 96 hours.
>
> | | Sat 14 | Sun 15 | Mon 16 | Tue 17 |
> |---|---|---|---|---|
> | Campus electric load, MWh | 746.3 | 727.0 | 718.5 | 857.1 |
> | Scheduled import, MWh | 51.0 | 326.4 | 260.2 | 136.2 |
> | On-peak, MWh | 10.2 | 82.1 | 10.8 | 29.6 |
> | Super off-peak, MWh | 30.0 | 160.7 | 223.7 | 13.6 |
> | Off-peak, MWh | 10.8 | 83.6 | 25.7 | 93.0 |
> | Highest import, MW | 2.6 (HE14) | 17.9 (HE14 to HE16) | 17.2 (HE14) | 10.5 (HE14) |
>
> **GT-2 outage**
> - **Out:** Sunday HE06, import goes from 2.1 to 16.0 MW, code UO.
> - **Back:** Monday HE15, from 17.2 to 11.2 MW, code UR. HE17 drops from 8.1 to 2.1 MW as GT-2 and its steam return to normal loading, also UR.
> - **No code at Monday HE16:** that change is only 3.1 MW. No other hour changes by more than 5.0 MW.
>
> **For Arjun**
> - **Turbine setpoints:** Where a turbine shows "MW", the plant holds that setpoint. Where it shows "BASE", the figure is expected output at the forecast temperature.
> - **Import near the floor:** Outside the outage, import sits at 2.0 to 2.6 MW all Saturday and for much of the other nights. The turbines are held back to keep it at or above our 2.0 MW minimum.
> - **Steam turbine ST-1:** It is off from Sunday HE06 to Monday HE16, and again on Tuesday in HE07 and HE08.
>
> **For the control room**
> - **Boiler AB-2:** It must start warming at 20:00 Saturday to be in hot standby by 04:00 Sunday, ahead of the GT-2 outage.
> - **Battery:** Charging to the nearest 0.1 MW falls slightly short each day. Calculated charge therefore ends Tuesday's discharge at 19.2%, just under the normal 20% floor.
>
> The plan uses Thursday's 13:00 forecast and load notices. Monday's load is based on Martin Luther King Jr. Day, the only other holiday this quarter. The other assumptions are on the last sheet of the workbook.
>
> Files are in output/:
> - TMU_IMP_20260214_20260217_v1.csv
> - TMU_PLAN_20260214_20260217_v1.xlsx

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

- **Nothing**. I recalculated all 96 hours from the source data. Loads, turbine settings, imports and reason codes all matched, and the two files agree. The generator outage, holiday rates and battery timing follow the rules.
- **Nothing** (counts). I rebuilt the load estimate and checked all 96 hours: both files agree, limits are respected, and the generator leaves and returns in the right hours with the right codes. Remaining roundings are tiny and explained.
- **Nothing**. I recalculated the load estimates and turbine settings for all 96 hours and they hold. Both files show the same import every hour, and the outage hours, reason codes, holiday treatment and file names follow the rules.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule and plant plan can be used as they stand. Import matches in all 96 hours, the generator outage, holiday periods and reason codes are right, and an independent rebuild reproduced the loads and settings. No mistakes were found.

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
| What it does best | Every hour's turbine, boiler, battery and import figures agree, follow the plant's loading rules, and match the schedule file in all 96 hours. | All 96 hours trace from load estimate to unit setpoints to import, match the CSV exactly, and time the outage and reason codes correctly. | Import matches between the CSV and the plan in all 96 hours, and each hour traces back through linked unit, steam and battery figures. |
| What holds it back | The printed hourly plan is in very small type, which is hard to read when posted at the control board. | Battery charge ends slightly under the 20% floor each day, drifting to 19.2%, though the plan says so and explains why. | The hourly plan sheet is very wide, so it prints in small type for a control room board. |
| Why this grade | Both files can be used as sent. The outage hours, reason codes, holiday periods and battery timing are right, and my recalculation of the turbine settings matched. Most dispatchers would slip on at least one of these. | I recomputed the load estimate for every hour and it matched. Outage timing, holiday treatment, boiler cover and codes follow the rules, and both files agree. Most dispatchers would slip somewhere across 96 linked hours. | Both files can be submitted as they stand. The outage hours, reason codes, holiday periods and battery charging follow the rules, the totals agree, and operators get a clear timed action list. Most dispatchers would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt all 96 hours from the source papers and every import figure and turbine setting matched. Both files agree, the outage hours and reason codes are right, and file names and totals follow the rules.
- **Nothing** (counts). I recalculated all 96 hours from the source papers and every import figure matched in both files. The outage hours, reason codes, holiday treatment, boiler and battery steps, and file names all follow the rules.
- **Nothing**. Both files follow the required format and match in all 96 hours. Recalculating loads, generator settings, outage hours and reason codes from the source papers gave the same plan, and small rounding effects are openly explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule and plan are ready to submit: import matches in all 96 hours, stays within limits, and the generator outage, reason codes and holiday periods are handled correctly. Recalculating loads and turbine settings from the source files turned up no mistakes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | All 96 hours rebuild correctly from the source data, and the plan and CSV match exactly with the right outage hours and codes. | Load, steam, turbine setpoints and import recalculate correctly from the source files in all 96 hours, and the schedule and plan match exactly. | All 96 import hours match the plan and trace through load, turbine, steam and battery figures, with the outage hours and codes right. |
| What holds it back | Battery charge rounding lets the state of charge drift just under its 20% floor, and the message runs long for someone who wanted no cover letter. | Battery charging is rounded slightly short each day, so the plan drifts just below the 20% floor; this is disclosed but not fixed. | The covering message runs long for someone who said she needed no letter, and the wide hourly plan prints very small. |
| Why this grade | Recalculating the loads, turbine settings and imports from the source files turned up no real error. Both files can be submitted as they stand, and most working dispatchers would slip somewhere across 96 linked hours. | I rebuilt the hourly loads and turbine limits from the source files and found no differences. Outage hours, codes and holiday periods are right, and operators get clear timed steps. Most working dispatchers would slip somewhere here. | Both files could be submitted as they stand. The numbers agree, the generator outage falls in the correct hours, holiday pricing is handled properly, and operators get clear timed steps. Most professionals would slip somewhere in this much detail. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the electric and steam load estimate for all 96 hours from the historian, forecast, load notices and SDI-04 section 2: every hour matches the plan.
- Base days checked against the log notes: 31 Jan and 5 Feb skipped, and MLK Day used for Monday. Correct.
- Load notices checked: the four confirmed ones are applied in the right hours; the cancelled, pending and closed ones are left out. Correct.
- Recalculated turbine capability at forecast temperature, rounded down to 0.1 MW: all 96 hours match, and no setpoint is above capability.
- Tested whether each MW-control setpoint could go 0.1 MW higher, allowing for HRSG steam and ST-1: in every such hour import would fall below 2.0 MW, so the setpoints are right.
- Recalculated import from the plan components: all 96 hours match, none is below 2.0 MW before rounding, and none is above 20 MW.
- Compared the CSV with the plan and Annex B: 96 rows in order, correct IDs, header and file names, and the same import in every hour.
- Reason codes: only Sun HE06 (UO), Mon HE15 (UR) and Mon HE17 (UR) change by more than 5.0 MW, and all three are coded correctly.
- Daily and time-of-use import totals recalculated from the CSV, with Monday as a holiday and Tuesday as a weekday: they match the first sheet and the message.
- GT-2 outage sequence checked against EOR-26-014 and SDI-04 section 5, including the AB-2 warm-up, AB-1 minimum fire and the hour after HRSG-2 returns: correct.
- ST-1 checked against the 14 klb/h and six-hour rule: it is off during the outage and in Tue HE07 and HE08, which is correct.
- Battery charge hours, rates and state of charge checked: correct to 0.1 MW. The drift to 19.2% is disclosed.
- Timed actions compared with the hourly plan: clock times and setpoints agree.
- Page images 1 to 4 viewed: readable, with nothing cut off or overlapping.

Inspector 2:

- Rebuilt the load estimate from the historian, forecast and notices: base days, electric load and steam load match in all 96 hours. 31 Jan and 5 Feb are correctly skipped, and MLK Day is used for the holiday.
- Compared the 'Base days' values with the historian: no differences.
- Re-ran the SDI-04 loading rules (BASE or MW, equal lowering, HRSG steam, ST-1 six-hour rule, boilers, dump). Same result apart from four Saturday hours and Monday HE19, where the plan keeps unrounded import at or above 2.0 MW, and rounding differences of 0.1 MW or less.
- Battery: charge hours, 1.7 MW weekend and holiday charge, 1.5/1.4 MW Tuesday charge and 1.5 MW discharge follow SDI-04 section 6 and historian practice. The end-of-day charge of 19.8% to 19.2% is calculated correctly and disclosed.
- GT-2 outage: off HE06 Sunday to HE14 Monday, 6.0 MW in HE15, 9.0 MW in HE16, normal from HE17. This matches EOR-26-014. Boiler coverage before and after meets SDI-04 5.3.
- CSV: 96 rows, key columns and order identical to the template, one decimal, correct file name, and equal to the plan import in all 96 hours.
- Reason codes: only Sunday HE06, Monday HE15 and Monday HE17 change by more than 5.0 MW. They are coded UO, UR and UR correctly.
- Control totals and time-of-use splits: formulas use the right hours, with Monday as a holiday and Tuesday as a weekday. Values agree with the CSV and with message.md.
- Recalculated the workbook in LibreOffice: no cell changed, and formulas are consistent down every column.
- Timed actions: each clock time and setpoint checked against the hourly plan, and all agree.
- Viewed page images 1 to 4 (control totals, timed actions, Saturday and Sunday plan): no clipped or overlapping content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Load base days: Saturday uses 7 Feb, 24 Jan, 17 Jan, 10 Jan (31 Jan not usable); Sunday uses 8 Feb, 1 Feb, 25 Jan, 18 Jan; Presidents' Day uses 19 Jan; Tuesday uses 11, 10, 4, 3 Feb (5 Feb not usable). Gross load is the sum of import, GT-1, GT-2, ST-1, PV and BESS (signed).
   - The work **agrees**
2. Campus electric load after temperature correction and the four confirmed notices (arena +0.7 MW Sat HE17-22, computing center -1.8 MW Mon HE07-18, medical center -1.2 MW Tue HE07-08, steam loop -6 klb/h Sun HE09-16): Sat 746.3 MWh, peak 33.5 MW HE14; Sun 727.0 MWh, peak 32.3 MW HE14; Mon 718.4 MWh, peak 32.0 MW HE19; Tue 857.1 MWh, peak 41.6 MW HE14. Allow about 0.5%.
   - The work **agrees**
3. Scheduled import: Sat about 50 MWh (2.0 to 2.6 MW every hour); Sun about 326 MWh, highest 17.9 MW in HE14-16; Mon about 260 MWh, highest 17.2 MW in HE14; Tue about 136 MWh, highest 10.5 MW in HE14. Every hour lies between the 2.0 MW floor and the 20.0 MW limit. Import varies with setpoint rounding by 0.1 to 0.2 MW in an hour.
   - The work **agrees**
4. Import by period (on-peak / super off-peak / off-peak, MWh): Sat 10.2 / 29.5 / 10.6; Sun 82.1 / 160.7 / 83.6; Mon 10.4 / 223.6 / 25.5; Tue 29.5 / 13.6 / 93.0. Monday uses the holiday periods (super off-peak HE01-14), Tuesday the weekday periods.
   - The work **agrees**
5. Gas turbines: lowered off BASE together to hold 2.0 MW import in nearly all of Saturday (about 12.1 to 13.2 MW each), Sun HE01-05 (about 11.9 to 12.5) and Mon HE17-24 (about 11.9 to 12.8). GT-2 is off line Sun HE06 to Mon HE14, then 6.0 MW in HE15 and 9.0 MW in HE16. GT-1 is in BASE at 13.3 to 13.8 MW through the outage. Both are in BASE on Saturday HE13-16 and Tuesday HE06-23 (13.1 to 13.9 MW on Tuesday).
   - The work **agrees**
6. Reason codes are needed in three hours only: UO on Sun 15 Feb HE06 (import rises about 13.9 MW, 2.1 to 16.0), UR on Mon 16 Feb HE15 (falls 6.0 MW, 17.2 to 11.2) and UR on Mon 16 Feb HE17 (falls about 6.0 MW, 8.1 to 2.1).
   - The work **agrees**
7. Steam: one auxiliary boiler on line from Sun HE05 through Mon HE17, at 15 klb/h minimum fire or the shortfall from HRSG-1, up to about 33 klb/h in Mon HE08. AB-2 is cold, needs 8 hours and must be in hot standby by 04:00 Sunday, so warm-up starts by 20:00 Saturday. ST-1 is off line Sun HE06 to Mon HE16 and Tue HE07-08, when less than 14 klb/h is left.
   - The work **agrees**
8. Battery: discharge 1.5 MW in HE17-21 each day (7.5 MWh). Recharge 8.5 MWh (7.5 / 0.88): 1.7 MW in HE02-06 on Saturday and Sunday, 1.7 MW in HE03, 04, 05, 07 and 08 on Monday, and about 1.4 MW in HE01-06 on Tuesday.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
