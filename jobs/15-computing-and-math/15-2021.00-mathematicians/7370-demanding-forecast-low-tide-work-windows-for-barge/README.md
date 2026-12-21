# Forecast low-tide work windows for barge hire

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › demanding assignment for O\*NET task 7370

> **O\*NET task:** Perform computations and apply methods of numerical analysis to data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a flawed 46-day tide gauge record into a nine-week water level forecast, and recommend when a contractor should hire its barge. |
|:---|:---|
| Employer (invented) | Point Fermin Marine Survey & Engineering, Los Angeles (San Pedro), CA |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#26-0731-colton-slip** · Friday, August 21, 2026
>
> **Ruben Papadakis** 9:12 AM  
> morning! ok so Keoni pulled the temporary gauge out of Colton Slip on Monday and Harbor Gate are already chasing me for tides 🙂
>
> **Ruben Papadakis** 9:14 AM  
> short version: they're patching the SD-14 outfall headwall and need low water to do it. they want to know which Monday to start the barge hire and whether they need to buy any of the add-ons in Adaeze's letter. everything's in the folder: Keoni's logger file + field log, level run, office barometer, our Outer Harbor gauge (OHB-1), the permit hours, the letter
>
> **Keoni Gutierrez** 9:20 AM  
> field log has all my staff readings and clock checks. shout out to the pelican who watched the whole thing
>
> **Ruben Papadakis** 9:23 AM  
> lol. so what I need from you:
>
> 1. an Excel workbook with
>    - tidal constituents for the slip (amplitude in m, Greenwich phase, same conventions as the OHB-1 sheet so we can put them side by side)
>    - predicted water level at the headwall, every 6 min, Sept 14 thru Nov 15, ft NAVD88, local time. what you expect the staff to actually show
>    - a day by day list of the usable tides: start, end, lowest level, how likely it is to hold, firm or not
>    - how each start date and add-on combo stacks up
> 2. a memo, Word, 2 pages max, to Adaeze Gomez and Nathan Gonzalez. start date, which add-ons if any, total cost, the tides they'd be working, and how sure we are
>
> **Ruben Papadakis** 9:26 AM  
> oh and Barbara Marshall is going to read it before it goes out. she'll ask how the numbers were got from the raw file, so put a tab in the workbook on what you did to the data and why
>
> **Ruben Papadakis** 9:31 AM  
> Adaeze has to tell the barge owner by Sept 1, so end of day Tuesday would be great. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CS-2\_field\_log.pdf](inputs/CS-2_field_log.pdf) · PDF, 4 KB
- [CS-2\_logger\_raw.csv](inputs/CS-2_logger_raw.csv) · CSV table, 455 KB
- [HEP-26-0418\_working\_time\_conditions.docx](inputs/HEP-26-0418_working_time_conditions.docx) · Word document, 36 KB
- [HGMC\_tide\_window\_letter\_2026-08-19.pdf](inputs/HGMC_tide_window_letter_2026-08-19.pdf) · PDF, 3 KB
- [OHB-1\_hourly\_2025-08\_2026-08.csv](inputs/OHB-1_hourly_2025-08_2026-08.csv) · CSV table, 224 KB
- [OHB-1\_station\_sheet.pdf](inputs/OHB-1_station_sheet.pdf) · PDF, 4 KB
- [level\_run\_CS-2\_staff.xlsx](inputs/level_run_CS-2_staff.xlsx) · Excel workbook, 7 KB
- [office\_baro\_jul-aug2026.csv](inputs/office_baro_jul-aug2026.csv) · CSV table, 34 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SD-14\_tide\_memo\_HarborGate.docx](output/SD-14_tide_memo_HarborGate.docx) · Word document, 86 KB
- [SD-14\_tide\_workbook.xlsx](output/SD-14_tide_workbook.xlsx) · Excel workbook, 1.4 MB

SD-14\_tide\_memo\_HarborGate.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SD-14_tide_memo_HarborGate.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SD-14_tide_memo_HarborGate.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ruben, I've made the tide workbook and a two-page memo to Adaeze and Nathan, dated Tuesday, August 25.
>
> **Recommendation:** start the barge Monday, October 5, and buy only option C, the extended-hours rider. The total is \$32,300: \$9,800 for the rider plus \$22,500 for three weeks of carrying cost. That hire has 15 firm tides against the 14 they need, and nothing cheaper gets to 14. If sea level this autumn runs like the past year, the chance that at least 14 hold is better than 99%.
>
> **Check before it goes out**
> - **Close call:** September 14 with B and C would cost \$30,800, but it comes up two firm tides short.
>     - The September 14 tide needs the rider, and a rider requested on September 1 isn't due until September 16.
>     - September 22 comes out at 89.97%, right on the 90% line.
>     - If Harbor Gate wants this one, they must request the rider by Thursday, August 27. They'd have exactly 14 only if they accept September 22.
> - **Earliest start:** Nathan wants the earliest start that works. That is September 21 with A and C, for \$36,800.
>
> **What Barbara is likely to ask about**
> - **The logger moved on August 3.** It dropped 0.42 ft at about 2:15 am, and the field log doesn't mention it. Keoni's August 17 staff readings and OHB-1 both show it, and I corrected for it. Please ask Keoni whether it fits what he saw.
> - **Sea level is above the station sheet.** OHB-1 has run 0.35 ft above its 1983–2001 average over the past year, so I added that. Without it, an earlier, cheaper start would look fine when it isn't.
> - **Other corrections:** the Data processing tab also covers clock drift, the barometer's time zone, and low tides when the logger was out of the water.
>
> **My assumptions**
> - I added a 0.02 m allowance for datum error and for this autumn differing from last year. It's my judgment, because we only have one year of OHB-1 data.
> - The plan drops below 14 firm tides if autumn sea level averages more than about 0.19 ft above the past year.
> - The odds cover water level only, not tug wakes, rain or outfall flow, or lost work days.
>
> The memo's From line has only the company name, so add yours if you want it there.
>
> Files are in output/:
> - SD-14_tide_workbook.xlsx
> - SD-14_tide_memo_HarborGate.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The start date, add-on, cost and list of tides follow the client's rule, and the hidden gauge problems were found and corrected. The two known wording faults would not change what anyone decides or does.
- **Nothing** (counts). The start date, add-on, cost and tide list follow the client's rule and rest on carefully corrected gauge data. The two known faults are small wording points that change no tide rating, cost or decision.
- **Nothing**. The start date, add-on, cost and tide list follow the contractor's rule, and the hidden problems in the gauge data were found and corrected. The two known wording slips change no date, count, cost or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The daily tide list says Start and End are the first and last times the water is below the bench. They actually mark only the longest spell, so short early-morning spells on some days go unmentioned. No rating, count or cost changes. *(wording)*
2. The memo says all 26 firm days in July and August held, as if this were an independent test. The predictions were fitted to those same weeks. The workbook admits this, but the memo should too. *(missing)*

The verdict: The recommendation is sound: start October 5, buy only the extended-hours rider, \$32,300, 15 firm tides. The gauge data was corrected carefully, including an unlogged slip. Only two small flaws: a mislabelled column note and a test described too generously.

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
| What it does best | It finds the unlogged 0.42 ft logger slip and the raised sea level, then carries both through to a correct, costed barge decision. | It catches the logger's unrecorded August 3 drop and the raised sea level, which together decide which start date really works. | It found the unlogged August 3 gauge slip and the raised sea level, and carried both through to a clear, correct barge date and cost. |
| What holds it back | The memo presents the July and August check as a test without saying the predictions were fitted to those same weeks. | The memo presents the July and August check as a real test, though the predictions were fitted to those same weeks. | The memo presents the July and August check as a real test, though the predictions were fitted to those same weeks. |
| Why this grade | It catches data faults many professionals would miss, any of which could change the start date. The client gets a clear choice, cost, tide list and honest odds. The remaining slips change no decision. | The recommendation is sound, costed and ready to act on. It handles hidden data faults many professionals would miss, explains each correction, and is open about close calls and risk. The remaining slips change no decision. | It catches hidden faults in the raw data that many professionals would miss, and any one could change the answer. The recommendation is sound, costed and honest about risk. The known slips change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Level run: recomputed the 12.00 ft mark at 9.084 ft, staff zero at -2.916 ft and misclosure at -0.004 ft. The bench reads 5.92 ft on the staff. All agree.
- Raw logger file: rebuilt the record independently (clock drift, barometer at UTC-8, density, three hangings). It matches the Cleaned record tab to 0.0002 ft.
- Undocumented August 3 slip: the raw data jumps about 0.42 ft between 02:12 and 02:18 logger time, as reported.
- OHB-1: predicted from the station sheet constants. The mean residual is +0.1075 m (0.353 ft) and the standard deviation is 0.046 m, both as used. Refitting the record recovers the sheet constants.
- Slip constituents: my own least-squares fit with inference agrees within about 0.001 m. Phases agree within 0.5 degrees, except MN4, a 9 mm term, at 0.9 degrees.
- 6-minute predictions: recomputed all 15,130 rows with a maximum difference of about 0.01 ft. The UTC/PDT/PST conversion, the November 1 clock change and the staff column are correct.
- Usable tides and All combos: recomputed windows, clearances and probabilities for all 416 day/option rows. Only two marginal firm flags (90.2% and 90.3%) differ, which is simulation noise, and neither affects the recommendation.
- Start dates: the counts and costs for the 48 choices are consistent. October 5 with C has 15 firm tides at \$32,300, and no cheaper choice reaches 14.
- Rider timing: ten working days from September 1 with Labor Day off is September 16, and from August 27 it falls before September 14. Both are correct.
- Chance figures: my simulation with real persistence gave 99.8% for at least 14 holding, 97% for all 15, and 81% for September 21 with C. These match the memo.
- Sensitivity: the recommended hire drops below 14 firm tides at about +0.19 ft of sea level, as stated. The old-epoch comparison also reproduces.
- July and August back-check: 44 days tested, 26 rated firm and all 26 held. This reproduces.
- Memo: two pages, with the table, chart, dates, weekdays, hours and dollar differences checked against the workbook, letter and permit. All are consistent.
- Workbook: no formula errors, the links and COUNTIFS trace correctly, and every requested tab is present.

Inspector 2:

- Level run re-reduced: 12.00 ft mark at 9.084 ft, staff zero -2.916 ft NAVD88, misclosure -0.004 ft, bench reads 5.92 ft on the staff. All match.
- Raw logger file reprocessed independently (clock drift, barometer on UTC-8, dry-port zero, density, three hangings). My levels match the Cleaned record tab to 0.0001 ft, and staff offsets of 3.299, 3.345 and 2.920 ft agree. The August 3 drop of 0.42 ft is real.
- Barometer time zone tested at UTC-7, -8 and -9. Dry-reading scatter is lowest at UTC-8, as the workbook claims.
- OHB-1 refitted with my own astronomical arguments. The station sheet constants came back, and mean sea level is 0.1075 m (0.353 ft) above epoch, as stated.
- Slip constituents refitted with inference from OHB-1. M2 came out 0.487 m / 157.3 deg and K1 0.332 m / 212.6 deg. All constituents agree with the Constituents tab within about 1 mm and 1 degree.
- Predicted levels: 15,130 six-minute steps, with correct UTC, PDT and PST conversion. My independent prediction differs by at most 0.01 ft.
- All 416 day and combination rows recomputed. Best-window clearances match exactly. My own simulated probabilities are within about 0.015. Only two borderline A+B and A+C days, at about 90%, change rating, and they do not affect the recommendation.
- Firm-tide counts and costs for the 48 choices checked. October 5 with C gives 15 firm tides at \$32,300 and is the cheapest choice that reaches 14.
- Rider timing checked: ten working days from September 1, with Labor Day off, is September 16. A request by August 27 would cover September 14. Permit hours, holidays and Sundays are applied correctly.
- Hire-level odds simulated. For October 5 with C, the chance of at least 14 holding is about 99.9% and of all 15 is about 97%. For September 21 with C, the chance of 14 is about 77 to 81%. All agree with the memo.
- Sensitivity checked. The October 5 plan falls below 14 firm tides between 0.19 and 0.20 ft of extra sea level, as stated.
- July and August hindcast repeated: 44 days tested, 26 rated firm, all 26 held.
- Workbook recalculated in LibreOffice with no changed values and no errors. The memo is two pages, its table and chart match the workbook, and every requested item is present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISION. Start Monday 5 October 2026, option C only, 15 firm tides for 14 panels, total \$32,300 (3 weeks x \$7,500 = \$22,500, plus \$9,800).<br>Next best: 21 September with A+C, \$36,800, 14 firm, no spare. Then 19 October with no add-on, \$37,500, 16 firm, two spare. Then 21 September with B+C, \$38,300, 14 firm. The ranking holds for any 90% allowance from 0.15 to 0.21 m over epoch-mean tide.
   - The work **agrees**
2. FIRM-TIDE COUNTS (starts 14 Sep, 21 Sep, 28 Sep, 5 Oct, 12 Oct, 19 Oct; 90% allowance 0.175 m):<br>none 10 10 10 12 12 16; A 11 12 12 13 13 16; B 10 11 11 13 13 16; C 11 13 13 15 15 18; A+B 12-13, 13-14, 12-13, 13-14, 13, 16; B+C 12 14 14 15 15 18; A+C 12 14 14 15 15 18; A+B+C 14-15, 16-17, 15-16, 16-17, 16, 18. Counts marked with a range depend on a few millimetres. Accept 1 either way.
   - The work **agrees**
3. FIRM TIDES, PERMIT HOURS, NO ADD-ON: Sept 23, 24, 25, 26, 28; Oct 6, 7, 8, 9, 10, 21, 22, 23, 24, 26, 27, 28; Nov 3, 4, 5, 6, 7, 9, 10, 12, 13. Extended hours add Sept 29, Oct 13, 14, 29 and Nov 14.<br>Not firm: Sept 22 (about 40%), Sept 30 (about 70% even with C), Oct 5 and Oct 20 (10-20%), Oct 15.
   - The work **agrees**
4. WORKING TIDES FOR THE RECOMMENDED HIRE. Expected time below +3.00 ft NAVD88 inside 6 am-7 pm PDT, and lowest expected level in that time (within 15 minutes and 0.2 ft):<br>Tue Oct 6 11:21 am-3:30 pm, 2.10 ft; Wed Oct 7 11:45-4:48, 1.44; Thu Oct 8 12:12-5:54, 0.88; Fri Oct 9 12:42-6:54, 0.45; Sat Oct 10 1:15-7:00, 0.20; Tue Oct 13 2:54-7:00, 0.41; Wed Oct 14 3:33-7:00, 0.71; Wed Oct 21 11:27-3:30, 2.27; Thu Oct 22 11:33-4:42, 1.63; Fri Oct 23 11:48-5:42, 0.98; Sat Oct 24 12:12-6:39, 0.37; Mon Oct 26 1:18-7:00, -0.45; Tue Oct 27 2:00-7:00, -0.57; Wed Oct 28 2:45-7:00, -0.49; Thu Oct 29 3:36-7:00, -0.25.<br>Tightest: Oct 21, which stands about 0.205 m of raised sea level before the 3 hours is lost (about 97-99% likely); then Oct 6 (0.235 m), Oct 14 (0.26 m).
   - The work **agrees**
5. CS-2 CONSTITUENTS (H in m, g in degrees): Q1 0.038/191; O1 0.211/198.5; P1 0.105/210; K1 0.332/212.5; J1 0.017/227; 2N2 0.014/113; MU2 0.012/107; N2 0.114/135; NU2 0.022/139; M2 0.487/157.4; L2 0.011/164; T2 0.011/149; S2 0.190/155; K2 0.054/147; MK3 0.009/71; MN4 0.009/12; M4 0.023/38; MS4 0.014/61; M6 0.005/150. SA 0.071/176 and SSA 0.014/262 are carried from OHB-1. The slip lags the Outer Harbor by about 23 minutes on the twice-daily tide and 14 minutes on the daily tide. A correct fit with OHB-1 residuals removed leaves about 0.010 m rms; without removing them, about 0.046 m.
   - The work **agrees**
6. DATA STEPS. Correct clock (0 to 272 s slow, linear). Subtract barometer (UTC-8 file). Divide by density x gravity (about 1,023.6 x 9.796). Drop air readings. Tie to staff (zero -2.914 ft): add 0.081 m before 21 July, 0.095 m from 21 July to 3 August, -0.035 m after. Mean level at CS-2, with the OHB-1 residual and seasonal terms removed, is 0.80 m NAVD88, the same as OHB-1 mean sea level.
   - The work **agrees**
7. WHAT WRONG METHODS PRODUCE (useful for spotting them):<br>No inference: K1 0.373/225, S2 0.181/174; at most 11 firm tides without add-ons, answers such as 19 October with C, 14 September with A+B+C, or cannot be done.<br>Inference but no node factors: O1 0.245, K1 0.356/208; 21 September with C, \$17,300.<br>No margin for uncertainty: 21 September with C, \$17,300.<br>1983-2001 mean sea level used: 21 September, no add-on, \$7,500.<br>Permit holidays ignored: 21 September with C, \$17,300.<br>Dry readings kept: M2 0.474, S2 0.178, lows about 0.03-0.05 m too high; the decision may still be right.<br>Slip missed: mean level up to 0.035 m high and a fit error near 0.056 m; the decision may still be right.
   - The work **does not give this**: List of wrong-method results; the request did not need it, and the work avoids these errors.
8. ACCEPTABLE ALTERNATIVES. Any sound route is fine: harmonic fit with inference, response or admittance method against OHB-1, or ratios taken from a year of OHB-1 data. Small differences in minor constituents do not matter. Forecasts may be centred anywhere from 0.09 to 0.13 m above epoch mean sea level. Probabilities may come from a normal distribution, from counts of past residuals, or from simulation.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Record too short (logger file, OHB-1 station sheet, expert knowledge). 46 days cannot separate K1 from P1 or S2 from K2, which need about 183 days. Fitted alone, K1 takes in P1 and comes out near 0.373 m at 225 deg. That fits July perfectly but is badly wrong by October, when the pair has drifted out of step. A professional infers P1, K2, T2 and NU2 from the OHB-1 ratios and phase differences, allowing for the 2026 node factors.
- Logger hung too high (logger file, barometer file). On the lowest tides it was in air and recorded only air pressure. After the barometer correction the floor is +0.035 m, not zero, because the office is 20 m up and the sensor has a small offset, so a test for depth below zero misses it. A professional leaves those readings out and lets the fit reconstruct the lows.
- Unreported slip (field log staff readings, logger file, OHB-1 hourly file). The sensor dropped 0.13 m at about 2:20 am PDT on 3 August, while a real rise in sea level of about 0.05 m was also under way. The staff offset is +0.095 m after the 21 July service but -0.035 m at recovery. Subtracting OHB-1 shows the jump to the nearest reading. The field log only mentions tugs and rust scuffing. The small 0.014 m change at the 21 July service is separate.
- Sea level now is above the published datum (OHB-1 hourly file, station sheet). Observed levels average about 0.107 m above the tide predicted about the 1983-2001 mean sea level, and 0.115 m during the record. Predicting about the book value gives too many tides and points to 21 September with no add-on (\$7,500). The seasonal SA and SSA terms cannot be fitted from 46 days and must come from OHB-1, without being counted twice in the record mean.
- The 90% rule (contractor letter, OHB-1 hourly file). It needs the spread of the non-tidal residual (about 0.046 m), not the fit error. Without a margin, 21 September with option C appears to give 14 tides for \$17,300. With the margin it gives 13, because 30 September is only about a 70% chance.
- Parts that interact (letter, permit, forecast). Option C only helps on days when the low falls near 6 pm; A and B help on other days. Start date, permit hours, the 12 October and 11 November holidays, Sundays and the clock change on 1 November all alter the count, so every start and combination must be tested. Counting 12 October as a work day makes 21 September with C look like 14.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | Constituent table: K1 and P1, S2 and K2 separated using OHB-1 relationships, not fitted alone or merged. | Workbook gives K1 amplitude 0.32-0.345 m at phase 209-216 deg (true 0.332 m, 212.5); P1 about 0.105 m near 210 deg; S2 0.18-0.20 m at 151-159 deg (true 0.190, 155); K2 about 0.054 m near 147 deg. It says the 46-day record is too short to separate these pairs (about 183 days needed), so they were inferred from OHB-1. Deriving the ratios from the 12 months of OHB-1 hourly data is equally good. |
| c2 | 7 | O1, K1 and M2 amplitudes have the 18.6-year node factor removed, matching the OHB-1 sheet. | O1 is 0.20-0.22 m (true 0.211) at about 198.5 deg and M2 is 0.48-0.495 m (true 0.487) at about 157.4 deg. Node correction is stated, with 2026 factors close to O1 1.17, K1 1.10, M2 0.97, K2 1.28. |
| c3 | 9 | Readings taken while the logger hung in air at low tide are found and excluded. | Data tab says the logger went dry on many of the lowest tides (some 20-25 lows, roughly 600-720 readings, 5-6.5% of the record), recognises the flat floor (about 101.3-101.5 kPa, or 0.03-0.04 m of apparent depth after barometer correction), and excludes those readings from the tidal fit. It also removes the in-air readings at install, service and recovery. |
| c4 | 9 | The unlogged drop of the sensor in early August is found, dated, sized and corrected. | Says the logger slipped down on 3 August 2026 at about 2:20 am PDT (within 6 hours), by 0.13 m, accept 0.11-0.15 m (about 0.43 ft). Uses separate staff offsets before and after. Supports it with the recovery staff readings or by comparison with OHB-1, which shows no such jump. |
| c5 | 5 | Raw pressure is turned into NAVD88 level with clock, barometer time zone, water density and staff zero right. | All four: logger clock drift corrected (0 at install, 112 s slow on 21 July, 272 s slow at recovery); barometer read as UTC-8 while logger is UTC-7; seawater density about 1,022-1,026 kg/m3; staff zero at -2.91 to -2.92 ft NAVD88 (9.084 or 9.086 minus 12.00). |
| c6 | 9 | Forecast sits on today's sea level, not the 1983-2001 mean sea level. | States that OHB-1 has been running about 0.10-0.12 m (0.35-0.4 ft) above its epoch mean sea level plus predicted tide, and carries this into the forecast together with the seasonal cycle, counted once. Check: average predicted level over 14 Sept-15 Nov is 3.0-3.3 ft NAVD88 (reference 3.15). |
| c7 | 8 | Six-minute forecast gives the right low-water heights and local times on four spot dates. | All four within 0.2 ft and 15 minutes, ft NAVD88: 28 Sept 5:24 pm PDT 0.27; 10 Oct 4:12 pm PDT 0.20; 26 Oct 4:33 pm PDT -0.45; 9 Nov 3:39 pm PST (clocks change 1 Nov) -0.28. |
| c8 | 9 | The 90% test is turned into a real allowance taken from how the sea departs from the predicted tide. | Uses OHB-1 observed-minus-predicted residuals (standard deviation about 0.045-0.05 m) to give each tide a probability. The total allowance over epoch-mean tide at 90% is about 0.15-0.21 m: the 0.10-0.12 m offset plus about 0.05-0.09 m. Equivalent simulation or empirical counts are fine. |
| c9 | 8 | The 15 firm tides for a 5 October start with extended hours are correctly listed. | Lists 6, 7, 8, 9, 10, 13, 14, 21, 22, 23, 24, 26, 27, 28 and 29 October, at most one wrong. 5, 15 and 20 October are not firm. No Sunday or 12 October appears. |
| c10 | 12 | Recommended start, add-on and total cost are the cheapest that give 14 firm tides. | Recommends Monday 5 October 2026 with option C only (extended-hours rider). Total \$32,300: \$22,500 carrying for three weeks plus \$9,800. |
| c11 | 4 | Comparison table shows correct firm-tide counts across start dates and add-ons. | Counts within 1 of these, for starts 14, 21, 28 Sept, 5, 12, 19 Oct. No add-on: 10, 10, 10, 12, 12, 16. C: 11, 13, 13, 15, 15, 18. A: 11, 12, 12, 13, 13, 16. B: 10, 11, 11, 13, 13, 16. A+C: 12, 14, 14, 15, 15, 18. Combinations are included. |
| c12 | 5 | Memo is honest about how thin the plan is and what else could be chosen. | Says all three: 15 firm tides for 14 panels leaves one spare; 21 October (then 6 October) is the tightest tide; and names the closest alternative with cost and spare count, such as 19 October, no add-on, \$37,500 with two spare, or 21 September with A and C, \$36,800 with none. |
| c13 | 2 | Memo can be used by a superintendent without tidal knowledge. | Two pages or less. Start date, add-on and total cost are in the first few lines. The working tides are listed with local start and end times, and there is no unexplained tidal jargon. |

Fatal mistakes:

- K1 and P1 (or S2 and K2) are left merged and the forecast is used for the decision: lows in September-October come out as much as 0.5-1.1 ft too high, and the memo wrongly says no start date works without heavy spending or a 19 October start.
- The forecast has a gross datum, unit or time error (more than 1 ft or 1 hour), so the listed tides are not real.
- The memo recommends a start the contractor cannot use (not a Monday, outside 14 September-19 October) or gives no start date.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
