# Set weekend KOH etch times for six sensor lots

[All jobs](../../../README.md) › [Production](../../README.md) › [Semiconductor Processing Technicians](../README.md) › demanding assignment for O\*NET task 12586

> **O\*NET task:** Calculate etching time based on thickness of material to be removed from wafers or crystals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how long six lots of silicon wafers must etch over a weekend, and give the night operator run sheets he can follow alone. |
|:---|:---|
| Employer (invented) | Big Walnut Instrument Co., Columbus, OH |
| To hand over | Excel workbook, filled-in Word run sheets and a one-page Word note |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 15) |
| Left for a person after the AI | **53 minutes**, so 93.7% of a person's time is saved (three judges: 42 minutes, 53 minutes, 58 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Hudson  
> **To:** Minh Campbell  
> **Date:** Thursday, October 22, 2026, 11:58 AM  
> **Subject:** KOH times for the weekend, need these from you
>
> Minh,
>
> Paul is out until mid November and he is the one who always worked out the KOH times. I need you to do it for this weekend. I have about four minutes before the next meeting so here it is.
>
> Six lots are waiting at Op 120 for the cavity etch. Floyd runs K1 and K2 Friday, Saturday and Sunday nights, and dicing wants everything Monday at 06:00. Work out the etch time from how much silicon has to come off and tell Floyd what goes in which tank, when, at what setpoint, and for how long. Rev D of the drawing applies.
>
> What I need back by noon tomorrow:
>
> 1. An Excel workbook with the calculation, down to the wafer. Wafer thickness, how much to remove, the etch rate you used and where it came from, the time, and the diaphragm you expect to end up with. Keep the formulas live. Betty will go through it, and Paul will want to use it when he is back.
>
> 2. Run sheets for Floyd in Word, on the F-417 form, one for every boat, filled in. He and the night tech have to be able to run the weekend from these on their own. I will be at my sister's wedding and Sanjay is travelling, so nobody is going to be answering questions at 3 AM.
>
> 3. A note to me in Word, one page at most. What will be at dicing Monday, by lot and wafer count, and anything I have to decide or tell Helen and Thomas.
>
> Everything I have is in the folder: the email thread, travelers, Olga's thickness maps, Paul's KOH log, the work instruction, the drawing, the deviation on the Lakeshore lot, the blank run sheet, and the temperature cal that Betty got back on Monday.
>
> We can't replace these wafers before the end of November, so please be careful with them.
>
> Thanks, running,
>
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DCS-26-4471\_K1\_K2\_temperature\_cal.pdf](inputs/DCS-26-4471_K1_K2_temperature_cal.pdf) · PDF, 3 KB
- [DEV-26-117\_oxide\_mask\_BW26-0379.pdf](inputs/DEV-26-117_oxide_mask_BW26-0379.pdf) · PDF, 3 KB
- [F-417\_run\_sheet\_blank.docx](inputs/F-417_run_sheet_blank.docx) · Word document, 37 KB
- [FW\_Weekend\_KOH\_queue.eml](inputs/FW_Weekend_KOH_queue.eml) · email, 3 KB
- [KOH\_log\_2026\_H2.xlsx](inputs/KOH_log_2026_H2.xlsx) · Excel workbook, 11 KB
- [SD-2208\_RevD\_backside\_cavity.pdf](inputs/SD-2208_RevD_backside_cavity.pdf) · PDF, 4 KB
- [Thickness\_maps\_WK43.xlsx](inputs/Thickness_maps_WK43.xlsx) · Excel workbook, 17 KB
- [Travelers\_WK43\_Op120\_queue.pdf](inputs/Travelers_WK43_Op120_queue.pdf) · PDF, 15 KB
- [WI-417\_KOH\_cavity\_etch\_RevM.docx](inputs/WI-417_KOH_cavity_etch_RevM.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [F-417\_run\_sheets\_weekend\_WK43.docx](output/F-417_run_sheets_weekend_WK43.docx) · Word document, 63 KB
- [KOH\_etch\_calc\_WK43.xlsx](output/KOH_etch_calc_WK43.xlsx) · Excel workbook, 112 KB
- [Note\_to\_Rosemary\_weekend\_KOH.docx](output/Note_to_Rosemary_weekend_KOH.docx) · Word document, 38 KB

F-417\_run\_sheets\_weekend\_WK43.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="F-417_run_sheets_weekend_WK43.docx, page 1" width="300"></a>

Note\_to\_Rosemary\_weekend\_KOH.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Rosemary_weekend_KOH.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> The workbook, Floyd's run sheets and your one-page note are done. Plan on **108 wafers from five lots** at dicing Monday, not 136 from six.
>
> | Order | Going to dicing | Needed |
> |---|---|---|
> | Lakeshore (0379) | 23 | 20 |
> | Portage Valley (0386 and 0387) | 42 | 40 |
> | P15 stock (0381 and 0384) | 43 | 40 |
>
> These are counts before Op 130. Nobody can measure the diaphragm on nights, so pass or fail is not known until Metrology inspects.
>
> **Before noon Friday**
> - **Setpoint:** K2 has to go on the Facilities board at 60 C. I have not done that. K1 stays at 80.
> - **Signature:** the "Set by" line on all five run sheets is blank and needs signing before they go to Floyd.
>
> **What you need to know**
> - **0390 cannot run.** On the 425 um wafers, reaching the right thickness leaves the diaphragm about 965 um wide, and Rev D needs 980. More time does not fix it. Hold all 24 for Sanjay on Tuesday.
> - **Four more wafers are held.** 0381-06, 0381-21, 0384-11 and 0387-08 are too uneven for all nine sites to pass.
> - **Lakeshore carries the most risk.** Its oxide mask would not survive 80 C, so it runs at 60 C over Friday and Saturday nights. I expect about 0.24 um of the 1.65 um mask to be left. That rests on one test coupon and a published figure, not on our own data at 60 C.
> - **Each boat now goes in more than once.** One timed run scatters by about 3 um, and Rev D allows 2.5 on P15. Floyd etches short, measures, and reads the last time from a table on the sheet.
>
> **You need to decide**
> - Can Olga cover Op 130 on Sunday? Otherwise it is 108 wafers in the 90 minutes before dicing, with the strip still to do.
> - Who relieves Floyd's crew on Friday? Two people must be in the bay from 18:30 to 04:45 without a gap.
>
> **For Betty and Paul**
> - K2 read 0.9 C high from 08/05 to 10/14, so I kept those runs out of the rate and used them only as a check.
> - My assumptions are listed on the Summary and Inputs sheets. The main one is that a boat loses the same 2.5 minutes each time it goes back in. The first boat tests that before any P15 wafer depends on it.
> - I made up the run numbers, WK43-1 to WK43-5. Change them if you use another system.
>
> Files are in output/:
> - KOH_etch_calc_WK43.xlsx
> - F-417_run_sheets_weekend_WK43.docx
> - Note_to_Rosemary_weekend_KOH.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **42 minutes**. The calculation, tank plan, held wafers and note are sound and careful. But the run sheets tell an unsupervised night crew to hold good finished boats, including Lakeshore, so a few instructions need correcting before Friday.
  - On all five run sheets, limit the "wafers differ by more than 3 um: HOLD" rule to readings before the last step, so good finished boats are not held. (8 minutes)
  - Correct the "latest in" times for the measured steps, or tell Floyd to count back from 05:00 using the longest time he reads from the table. (10 minutes)
  - Cut the "20 minutes in hand" on Lakeshore step 2 to about 15, and the first boat's "8 minutes late" to 7, to match the sheets' own hold limits. (4 minutes)
  - Make the workbook's formulas take lot numbers from the Inputs sheet instead of typed-in ones, so Paul can load new lots without errors. (20 minutes)
- **53 minutes** (counts). The etch times, tank plan, held wafers and note are sound. But one hold rule on the night crew's sheets would stop good finished boats, including the urgent Lakeshore lot, with nobody available to ask.
  - On all five run sheets, limit the "five wafers differ by more than 3 um: hold" rule to readings before the last step, so good finished boats are not held. (10 minutes)
  - Correct the lateness allowances: cut the Lakeshore sheet's 20 minutes to about 15 for step 2, and the first boat's 8 minutes to 7. (8 minutes)
  - Move the "latest time in" for each last step earlier in the weekend plan, so the longest time in the tables still finishes by 05:00. (10 minutes)
  - Make the workbook's tables take lot numbers from one place instead of typed-in copies, so Paul can load new lots without errors. (25 minutes)
- **58 minutes**. The etch times, tank choices and held wafers are sound and well explained. But a few run-sheet instructions could make an unsupervised night crew hold good wafers or run late, and the workbook cannot yet be reused as promised.
  - On all five run sheets, limit the "differ by more than 3 um: hold" rule to readings before the last step, so good finished boats are not held. (10 minutes)
  - On the Lakeshore sheet, cut the "20 minutes in hand" for step 2 to about 15, and trim the 8-minute allowance on the other four sheets to match their hold limits. (8 minutes)
  - Move the "latest in" times for the final steps earlier, or tell Floyd to subtract the longest time from the table, so no boat runs past the 05:00 cutoff. (10 minutes)
  - In the workbook, replace the typed-in lot numbers with links to the lot list, so Paul can enter new lots without the tables filling with errors. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Every run sheet says to hold the boat if its five measured wafers differ by more than 3 um. At the final check they are meant to differ by 3.9 to 5.8 um, so good finished boats, including Lakeshore, would be held. *(reasoning or advice)*
2. The workbook says new lots can be pasted in and the times will follow. This weekend's lot numbers are typed into several sheets and formulas, so changing one lot fills the tables with errors. Paul was meant to reuse it. *(does not work)*
3. The Lakeshore sheet says step 2 can run 20 minutes late, but about 17 minutes late already passes the sheet's own hold limit. The first boat's "8 minutes late is still safe" also lands just over its limit. *(reasoning or advice)*

Slips that would do no harm:

1. The "latest in" times for the measured steps use planned minutes, not the longer times the tables give when a boat reads shallow. Loading at the printed limit could finish up to about 16 minutes past the 05:00 cutoff on last steps. *(reasoning or advice)*

The verdict: The etch times, tank plan, held wafers and Monday count of 108 are sound, and the note is clear. But one hold rule on the run sheets would stop good finished boats, some lateness allowances are too generous, and the workbook cannot be reused as claimed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It catches what would ruin wafers: the thick lot that cannot meet the drawing, Lakeshore's weak oxide mask, and the tank that read hot. | It finds the hidden traps: K2's false temperature, film corrections, Lakeshore's weak mask and the unrunnable 0390 lot, then etches short, measures and finishes. | It catches the traps that would ruin wafers: the weak Lakeshore mask, the miscalibrated tank, the too-thick lot, and one-shot timing scatter. |
| What holds it back | The 3 um hold rule on every run sheet would wrongly flag good finished boats, including Lakeshore, with nobody on site to overrule it. | The 3 um spread rule on every run sheet, read literally at the final check, would put good finished boats on hold, including Lakeshore. | The 3 um hold rule on every run sheet conflicts with the planned final spread, so night staff could wrongly hold good finished boats. |
| Why this grade | The etch plan protects irreplaceable wafers and avoids traps most technicians would hit. The faulty hold rule could delay good boats but would not damage them, and the workbook's reuse problem can wait for Paul. | The etch times, tank choices and held wafers are sound and protect irreplaceable product, where many would ruin a lot. The faulty hold rule and poor workbook reuse are real but fixable, and neither destroys wafers. | The etch times, tank plan and wafer counts are sound and protect irreplaceable wafers where many would slip. The faulty hold rule could cause confusion and delay, but wafers would be boxed dry, not ruined. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: no cell differs from the stored values
- Compared all thickness map readings with inputs/Thickness\_maps\_WK43.xlsx: all match
- Checked film and silicon allowances (0.814, 1.25 for 0386 mapped after nitride, 1.452 for 0379): correct
- Checked the rate basis (dead time, dissolved Si, K2 0.9 C offset kept out of the fit) against the log and certificate: sound
- Checked 0390: L is about 965 um at h = 45, and h must be above 49 to reach L = 980. Holding the lot is right
- Checked the four held wafers: ranges of 5.9, 6.6, 7.2 and 8.9 um exceed the tolerance bands. Correct
- Checked dissolved Si totals (8.96 and 8.98 g/L) and the wafer counts (108 run, 28 held): correct
- Checked the 0379 mask estimate at 60 C (about 0.24 um left): the arithmetic is correct and the caveat is stated
- Compared run sheet load maps, pull groups and planned times with the Pulls and Steps sheets: they agree
- Tested the run sheet hold conditions against the sheets' own planned readings: the 3 um spread rule and the lateness allowances conflict with the plan
- Renamed one lot as the workbook's re-use note describes and recalculated: the Pulls, Steps, Tables and Wafers sheets fill with errors
- Looked at the run sheet and note page images: readable, no overlaps, and the note is one page

Inspector 2:

- Silicon to remove, recalculated for all 136 wafers from the raw maps (bare-wafer lots less 0.814 um, 0379 less 1.452, 0386 less 1.25 because it was mapped after the films): every wafer matches the workbook
- Scrapped wafers against the travelers (0381-17, 0384-03 and -15, 0386-09, 0387-14, 0379-02 and -20, 0390-05): all correctly left out. Counts of 136 at Op 120 and 108 run are right
- Wafers held for uneven thickness (0381-06, 0381-21, 0384-11, 0387-08): ranges of 5.9, 6.6, 7.2 and 8.9 um are over the Rev D window, so the holds are right
- 0390 geometry: about 380 um deep through the 1494 opening gives L of about 964 um, under the 980 minimum. The hold is right
- Etch rate fit redone from the log with K2 entries before 10/14 left out: 1.295 um/min, 2.50 min dead time, -0.71% per g/L. Matches the workbook
- Dissolved silicon checked against the log and the 10.0 g/L limit: both tanks end near 9.0, and all six lots would not fit. Right
- 0379 oxide mask: 7.2 nm/min at 80 C from the coupon, so the mask is gone at 80 C and about 0.24 um is left at 60 C. Arithmetic is right
- Load maps on the five run sheets against the workbook: all 108 wafers, slots and pulls match
- All 220 rows of the run sheet look-up tables against the workbook: no differences
- Workbook recalculated in LibreOffice: no changed values and no errors
- Late-pull allowances on the run sheets tested against their own HOLD limits: WK43-5 fails at 20 min and WK43-1 fails narrowly at 8 min
- 'Latest in' times tested with table times longer than plan: the last steps can run past 05:00
- All run sheet pages and the note viewed: readable, nothing overlapping, and the note is one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times are total minutes in KOH unless stated. Lots are given by their last four digits.
   - The work **agrees**
2. RATE. A fit to all 35 monitors and 19 product runs, with K2 entries before 10/14 moved down 0.9 C, gives: rate = 1.302 um/min at 80 C, 30 wt% and no dissolved silicon; falls 0.81% per g/L of dissolved silicon; activation energy 0.594 eV (published value 0.595); dead time 2.6 min. Depth = rate x (time - 2.6). Scatter about the fit is 0.8% per run, which is about 3 um on a 370 um cavity. Rates at 80 C: 1.277 at 2.3 g/L, 1.226 at 7.1 g/L, 1.216 at 8.0 g/L. At 60 C multiply by 0.310, at 70 C by 0.566. KOH strength matters little (about 1% per wt%) and may be ignored. Simpler methods that land within about 1.5% are fully acceptable, such as rates from the long product runs.
   - The work **agrees**
3. SILICON TO REMOVE (silicon thickness minus 25 for P15 or 45 for P60; wafers on hand, uneven wafers included).<br>Lot, product, wafers on hand, mean map reading, mean silicon, mean to remove, range to remove:<br>0381 P15 24: 397.6, 396.8, 371.8, 369 to 375<br>0384 P15 22: 401.4, 400.6, 375.6, 373 to 378<br>0386 P60 24: 403.0, 401.7, 356.7, 353 to 360<br>0387 P60 19: 396.4, 395.5, 350.5, 347 to 354<br>0379 P15 23: 400.2, 398.7, 373.7, 372 to 376<br>0390 P60 24: 426.2, 425.3, 380.3, 377 to 384 (hold)<br>Spot-check wafers, depth needed: 0381-08 369.1; 0381-14 372.8; 0384-01 376.2; 0384-18 377.5; 0386-02 357.8; 0386-23 358.6; 0387-03 350.4; 0387-17 351.5; 0379-01 373.0; 0379-24 375.3; 0390-01 379.4.
   - The work **agrees**
4. EDGE LENGTH. L = W + 8 (undercut) - 1.414 x depth. Mean L: 0381 1004, 0384 999, 0386 998, 0387 1006, 0379 1001, all inside 980 to 1020. 0390 is 964. To reach 980 its cavity could be no deeper than about 369 um, which leaves a diaphragm of about 56 um against a maximum of 49. Offering Sanjay a deviation, with a slightly thinner diaphragm to win back sensitivity, is a good extra but not required.
   - The work **agrees**
5. MASK ON 0379. Oxide loss is 7.2 nm/min at 80 C (648 nm in 90 min). The activation energy for oxide in KOH is about 0.85 eV (0.80 to 0.90 accepted) against about 0.6 for silicon. For about 374 to 376 um in K2, at mid-run silicon of about 8 g/L: 80 C 310 min, 2.2 um lost; 70 C 550 min, 1.75 um (1.67 to 1.84); 65 C 740 min, 1.54 um (1.43 to 1.66), too close; 60 C about 1,000 min, 1.35 um (1.22 to 1.49). Each 20 s BOE dip takes about 0.02 um more. 60 C is the lowest qualified setpoint. 65 C also needs two nights, so it gains nothing.
   - The work **agrees**
6. BATH CAPACITY. Silicon given up is about 0.081 g/L per P15 wafer and 0.075 per P60 wafer (cavity volume x 1,612 cavities x 2.33 g/cm3 / 28 L). K1 takes three full boats: 2.3 to about 8.1 g/L. K2 takes 0379: 7.1 to 9.0, then at most 13 P60 or 12 P15 wafers: about 9.9. No fresh KOH arrives until Tuesday. Two 80 C boats in one tank in one night do not fit between 18:30 and 05:00 once measuring and finishing are included.
   - The work **agrees**
7. REFERENCE PLAN (one of several that work).<br>K1 Friday 80 C, 23 wafers, average rate 1.267: shallower P15. Main etch about 280 min to about 351 um. Pulls at total etch depth 369.0 (0381-08), 370.7 (0381-03, 09, 10, 12, 13, 19, 23), 372.0 (0381-01, 02, 11, 15, 18, 24, 25), 373.3 (0381-04, 05, 07, 14, 20, 22; 0384-10, 23). Equal to 294 to 297 min in one immersion.<br>K1 Saturday 80 C, 25 wafers, average rate 1.246: main about 277 min to about 341 um. Pulls at 359.3 (0386-07, 13, 15, 20, 23), 375.1 (0381-16; 0384-02, 05, 06, 07, 12, 21), 376.1 (0384-01, 04, 08, 09, 14, 16, 19, 20, 22, 24), 377.8 (0384-13, 17, 18). Equal to 291 to 306 min.<br>K1 Sunday 80 C, 25 wafers, average rate 1.226: main about 275 min to about 334 um. Pulls at 352.1, 353.9, 356.0, 357.8, the other 0386 wafers and 0387-01, 06, 12, 15, 18, 20. Equal to 290 to 295 min.<br>K2 Friday and Saturday 60 C, 0379, 23 wafers, average rate 0.377: up to about 600 min Friday (about 225 to 230 um), measure, then about 390 to 410 min on Saturday, best with a second check about 15 to 20 um short. Pulls at 372.2, 373.2, 374.4, 375.7. Total about 990 to 1,000 min plus 2.6 min for each extra immersion.<br>K2 Sunday 80 C, 12 wafers of 0387, average rate 1.202: main about 277 min to about 330 um. Pulls at 347.5 to 351.1. Equal to 292 to 295 min.<br>In every boat the worst wafer still has at least 0.7 um in hand after the 0.6 um etch variation.<br>Also acceptable: 0379 on Saturday and Sunday with the small 80 C boat in K2 on Friday; boats in another order; other groupings, if every wafer passes the tolerance check; main etches stopping 12 to 30 um short. Putting 0379 in K1 is not a good answer, because K2 cannot then take enough of the other wafers.
   - The work **differs, and the work is right**: One lot per boat in another order; every wafer still keeps at least 0.6 um spare after process variation.
8. FINISHING TIME. Silicon depth so far = z-scope reading - mask film (0.20 um nitride lots; about 0.8 um for 0379 after night one, about 0.4 um near the end). Boat's own rate = silicon depth so far / (main minutes - 2.6). Finishing minutes = (pull depth - silicon depth so far) / boat's rate + 2.6. Example, K1 Friday: reading 353.2 after 280 min means 353.0 um of silicon, rate 1.273, and the 372.0 um pull needs 19.0 / 1.273 + 2.6 = 17.5 min. If the main etch is more than about 3% off the prediction, the sheet should tell Floyd to measure again or hold.
   - The work **agrees**
9. MONDAY COUNTS. 0379 23, 0386 24, 0387 18, 0381 22, 0384 21, total 108. Needed: 20 from 0379, 40 P60 (42 planned), 40 P15 stock (43 planned). 0390 stays in its box until Sanjay is back on Tuesday.
   - The work **agrees**
10. SETPOINT. K2 needs about 4 h to cool, so the change to 60 C has to start by about 14:00 Friday and be on the board by noon. K2 goes back to 80 C during Sunday.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The log's 'depth / time' column understates the true rate because nothing etches for about the first 2.6 min. Short monitors look slow and long product runs look fast. A professional fits depth against time and adds the dead time once per immersion. (KOH log, Monitors and Product runs)
- K2's controller read 0.9 C high from 08/05 to 10/14. The log does not say so; the calibration certificate does. Etch rate changes about 5.5% per degree, so old K2 data predict 5% too slow a bath. A professional corrects or drops the old data and does not correct the new. (Calibration certificate plus KOH log)
- Lot 0379 has a 1.65 um oxide mask instead of nitride. At the normal 80 C it would be eaten through. Cooling helps because oxide slows more than silicon, but 60 C takes about 1,000 min, which needs two nights and ties up a tank. It belongs in K2, which has too little silicon capacity left for full boats anyway. (Deviation, one log remark, work instruction, and general knowledge)
- Lot 0390 was started on 425 um wafers. Planning says it just needs longer. The walls slope at a fixed angle, so a deeper cavity has a smaller floor and edge length fails at any time that gives the right thickness. A professional holds it, since etching cannot be undone and the engineer is away until Tuesday. (Traveler, email, drawing, and general knowledge)
- Rev D cut the thickness tolerance from +/- 6 to +/- 2.5 and +/- 4 um. The old habit of one time per boat fitted the old tolerance. The past run results show it cannot hold the new one. A professional stops short, measures and finishes. (Drawing revision block plus KOH log)
- Wafer thickness was measured at different points. Most lots were mapped bare and then lost silicon to oxidation; 0386 was mapped with films on; 0379 lost more. The z-scope measures depth, not what is left, so measuring later does not catch a thickness error. (Maps, travelers, and general knowledge)

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | 80 C etch rate is the steady rate, separated from the dead time at the start. | Uses a rate from the slope of depth against time (or from the long product runs), not the log's 'depth / time' column. Expected for K1 at 80 C: about 1.27 to 1.28 um/min at the start of Friday (2.3 g/L Si) and 1.25 to 1.28 as the average over the first K1 boat. A P15 wafer needing 372 um in that first boat comes to about 296 min of total etching; 290 to 302 is right. |
| c2 | 8 | K2's log entries before 10/14 are corrected for the temperature error or left out. | Says K2's display read 0.9 C high until 14:20 on 10/14, so earlier K2 rates belong to about 79.1 C and are about 5% low for a true 80 C. Uses only K2 data after the calibration, or corrects the earlier data by about +5%. K2 at 80 C then matches K1 at equal dissolved silicon: about 1.23 um/min at 7.1 g/L and about 1.20 for a Sunday boat after the 60 C lot. |
| c3 | 8 | Silicon thickness is corrected for oxidation or films, with the right correction for each lot. | Silicon = map reading minus about 0.8 um for 0381, 0384, 0387 and 0390 (mapped bare, then 0.90 um oxide on both sides plus 0.05 um pad oxide; oxide uses up silicon equal to 0.44 to 0.46 of its thickness); minus about 1.25 um for 0386 (mapped after the films were on, so subtract 0.90 + 0.05 + 0.15 + 0.15); minus about 1.45 um for 0379 (1.65 um oxide on both sides). Each within 0.15 um. |
| c4 | 5 | The dead time is added again every time wafers go back into KOH, including the short finishing etch. | About 2.6 min (2 to 3.3 accepted) is added for the main etch, for the finishing etch and for each night of the 60 C lot. In the finishing etch, leaving it out would leave about 3 um too much silicon at 80 C. |
| c5 | 7 | The slowdown from dissolved silicon is worked out boat by boat and changes the times. | Computes silicon given up from the cavity shape (about 0.08 g/L per wafer, about 1.9 to 2.0 g/L for 23 to 25 wafers; scaling from past runs in the log is fine). K1 goes from 2.3 to about 8 g/L over three full boats. Rate falls about 0.8% per g/L (0.6 to 1.0 accepted), so the third K1 boat averages about 1.22 to 1.23 um/min, roughly 3% slower than the first. |
| c6 | 12 | Lot 0379 (oxide mask) runs at or near 60 C over two nights, backed by a mask-loss calculation. | Takes oxide loss of about 7.2 nm/min at 80 C from the 08/25 log remark (1204 to 556 nm in 90 min). Shows 80 C takes about 310 min and removes about 2.2 um, more than the 1.65 um mask. Knows oxide slows more than silicon on cooling, and shows 70 C also fails (about 550 min, about 1.75 um) though it would fit one night. Chooses 60 to 63 C: about 0.375 to 0.43 um/min, about 1,000 min at 60 C, oxide loss about 1.2 to 1.5 um, some mask left. Splits it across two nights because only 18:30 to 05:00 is allowed. |
| c7 | 10 | Lot 0390 (425 um wafers) is held out of KOH because diaphragm edge length will fail. | Uses the fixed 54.74 degree wall angle: L = W + 8 - 1.414 x depth. With about 380 um to remove, L is about 964 um (959 to 968) against a minimum of 980. Shows no etch time fixes it: even at the thickest allowed diaphragm (49 um) L is only about 970. Holds the lot for Sanjay on Tuesday and says the 40 P60 wafers are still covered by 0386 and 0387. |
| c8 | 12 | Times are set as stop short, measure, then finish, not as one calculated time. | Every boat has a main etch that stops roughly 12 to 30 um short, a z-scope check, and a finishing time worked from that reading and that boat's own rate. The reason is given with numbers: past boats missed by about 3 um typically (12 of 19 missed by more than 2.5 um) and Rev D now allows only +/- 2.5 um on P15, where it used to be +/- 6. |
| c9 | 7 | Wafers are grouped by silicon to remove, and every scheduled wafer is predicted in tolerance. | Wafers are sorted by depth needed, across lots where useful, into no more than four pull times per boat. Predicted diaphragm at the thinnest and thickest map sites, with the 0.6 um etch variation allowed for, stays in 22.5 to 27.5 um (P15) and 41 to 49 um (P60) for every wafer scheduled. Spot-check six wafers against the table in the answers: depth needed within 0.5 um. |
| c10 | 4 | The four wafers that are too uneven are taken out, and scrapped wafers are not scheduled. | Names 0381 wafers 6 and 21, 0384 wafer 11 and 0387 wafer 8: thickness varies by 5.9, 6.6, 7.2 and 8.9 um, more than the whole tolerance. Scrapped wafers still listed in the maps (0381-17; 0384-03, 15; 0386-09; 0387-14; 0379-02, 20; 0390-05) are on no run sheet. |
| c11 | 4 | The z-scope reading is corrected for the mask film before the finishing time is worked out. | Subtracts 0.20 um for nitride-mask lots. For 0379 subtracts the oxide still there, which shrinks: roughly 0.8 um after the first night and 0.4 um near the end (0.2 um either way is fine). |
| c12 | 4 | The weekend plan obeys every tank, shift and bath limit at once. | All of: no more than 25 wafers a boat; all KOH time between 18:30 and 05:00; neither bath over 10.0 g/L (after 0379, K2 has room for only about 12 or 13 more wafers); K2 given about 4 h to cool to 60 C and 75 min to reheat; all 85 usable nitride-mask wafers and the 23 of 0379 done by Monday 05:00. |
| c13 | 5 | The night operator could run each boat from its run sheet without asking anyone. | Each boat's F-417 has slot-by-slot wafers, setpoint, clock times, planned minutes, BOE before each immersion, which wafers to measure, and a ready lookup or one-line sum from reading to finishing minutes for each pull. It says what to do if a reading is outside the expected range. Times and wafers agree with the workbook. |
| c14 | 4 | The note gives Rosemary correct Monday counts and the decisions she must make. | Gives wafers by lot, matching its own plan: 0379 23, 0386 24, 0387 18, 0381 22, 0384 21, 108 in all, and none of 0390. Compares with the 20, 40 and 40 needed and says spare wafers are few (3, 2 and 3). Tells Thomas extra time cannot fix 0390, and asks for the K2 setpoint change to be on the board by noon Friday. |

Fatal mistakes:

- Gives Floyd a single fixed time per boat based on the log's 'depth / time' figures (about 310 min or more for P15 in K1) with no measurement before the end. That over-etches by about 18 um and leaves diaphragms near 7 um instead of 25.
- Runs lot 0379 at 70 C or hotter for its full depth. The oxide mask is gone before the cavity is finished and the back of every Lakeshore wafer is etched.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
