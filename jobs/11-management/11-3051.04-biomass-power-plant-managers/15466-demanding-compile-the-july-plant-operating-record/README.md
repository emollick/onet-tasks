# Compile the July plant operating record

[All jobs](../../../README.md) › [Management](../../README.md) › [Biomass Power Plant Managers](../README.md) › demanding assignment for O\*NET task 15466

> **O\*NET task:** Compile and record operational data on forms or in log books.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compile a wood and oat hull power plant's July operating record from raw plant data and logs, and tell the director what she should know before signing it. |
|:---|:---|
| Employer (invented) | Darby Plains Milling Company, Parsons Avenue Energy Center, Columbus, OH |
| To hand over | Completed Excel form (five sections) and one-page Word cover note |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Pierce, Director of Utilities  
> **To:** Vernon Le, Manager, Parsons Avenue Energy Center  
> **Date:** Tuesday, August 11, 2026, 7:12 AM  
> **Subject:** FW: July EC-12, Parsons Avenue
>
> Vernon,
>
> See below. You were at the Marysville start-up for July and nobody kept the form up while you were gone, so it has to be compiled from the records. Everything there is to work from is in the folder.
>
> I want two things by Thursday noon:
>
> 1. The July EC-12, all five sections, completed in the blank form as issued (.xlsx). Do not rearrange it.
> 2. A cover note to me, one page, Word (.docx). Tell me what I need to know before I put my name on this record, and give me the answer to Amy's outage question.
>
> Put figures in your note, not adjectives. If you departed from what a source document says, I expect to find it in Section E with the arithmetic, so that someone who was not here can follow it in three years' time.
>
> I will read every line. I do not intend to issue this twice.
>
> Ruth
>
> ---------- Forwarded message ----------  
> **From:** Amy Palmer, Energy and Environmental Records  
> **To:** Ruth Pierce  
> **Date:** Monday, August 10, 2026, 4:38 PM  
> **Subject:** July EC-12, Parsons Avenue
>
> Ruth,
>
> I still do not have the July operating record for B-3 and TG-1. Accounting is holding the July steam charge for it, and I cannot file the renewable generation quantity until I have the month summary.
>
> Two points, please.
>
> The form is to come back with no empty cells. The verifier pulled three blanks last year and I had to answer for each of them.
>
> For my outage tracker I am carrying the following from the maintenance schedule: July 10 to 14, economizer, maintenance outage, 80.25 hours; July 25 to 26, ID fan bearing, forced outage, 16.42 hours; nothing else for the month. Please have Vernon confirm these or give me the correct entries.
>
> The blank form and the procedure, ER-07, are with the July records in the folder.
>
> Amy Palmer  
> a.palmer@darbyplainsmilling.com  
> Darby Plains Milling Company, Columbus, Ohio

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CEMS\_CO\_daily\_cal\_log.csv](inputs/CEMS_CO_daily_cal_log.csv) · CSV table, 2 KB
- [CEMS\_DAHS\_B3\_CO\_hourly.csv](inputs/CEMS_DAHS_B3_CO_hourly.csv) · CSV table, 44 KB
- [Chip\_pile\_survey\_2026-07-31.pdf](inputs/Chip_pile_survey_2026-07-31.pdf) · PDF, 3 KB
- [DCS\_hourly\_B3\_TG1\_2026-07.csv](inputs/DCS_hourly_B3_TG1_2026-07.csv) · CSV table, 114 KB
- [EC-12\_2026-07\_blank.xlsx](inputs/EC-12_2026-07_blank.xlsx) · Excel workbook, 13 KB
- [ER-07\_Operating\_Records\_Procedure.docx](inputs/ER-07_Operating_Records_Procedure.docx) · Word document, 38 KB
- [Fuel\_lab\_2026-07.xlsx](inputs/Fuel_lab_2026-07.xlsx) · Excel workbook, 11 KB
- [Scale\_house\_tickets\_2026-07.csv](inputs/Scale_house_tickets_2026-07.csv) · CSV table, 26 KB
- [Shift\_log\_2026-07.pdf](inputs/Shift_log_2026-07.pdf) · PDF, 25 KB
- [WO\_26-4471\_FT-301\_calibration.pdf](inputs/WO_26-4471_FT-301_calibration.pdf) · PDF, 3 KB
- [Work\_orders\_2026-07.xlsx](inputs/Work_orders_2026-07.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EC-12\_2026-07.xlsx](output/EC-12_2026-07.xlsx) · Excel workbook, 25 KB
- [EC-12\_2026-07\_cover\_note.docx](output/EC-12_2026-07_cover_note.docx) · Word document, 38 KB

EC-12\_2026-07\_cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EC-12_2026-07_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ruth,
>
> The July EC-12 is complete in the blank form as issued, and the one-page cover note is with it. No entry cell is empty, and Section E carries 20 lines with the arithmetic.
>
> | Use | Figure recorded |
> |---|---|
> | Steam charge | 68,346.9 klb |
> | Renewable generation | 1,547.3 MWh |
> | CO, highest 30-day average | 453.5 ppmvd against a limit of 720 |
>
> **Before you sign**
> - **Steam:** the recorded figure is 3,774.3 klb (5.8%) above the meter register. The main steam meter read low from the July 14 restart until it was recalibrated on July 23. That start date is inferred from feedwater, and the cause has not been found.
> - **Shift log:** the rounds for July 11 at 20:00 and July 12 at 02:00 show boiler water and fan bearing readings while the boiler was drained and the fan locked out. They repeat the July 7 night rounds digit for digit. I did not use them, and the supervisor still has to explain them.
> - **Wood stock:** I made no adjustment to wood fired. The pile survey is 5.68% of fired over book in wet tons, but only 0.47% under in bone dry tons. ER-07 does not say which basis applies, and I used dry.
>
> **Amy's outage question:** her entries cannot be confirmed. The hour totals are right, but both types are wrong and two events are missing.
>
> | Event | Correct entry |
> |---|---|
> | July 3, utility fault (missing) | Forced, 3.45 h |
> | July 10 to 12, economizer | Forced, 41.50 h |
> | July 12 to 14, repaired, no steam demand | Reserve shutdown, 38.75 h |
> | July 25 to 26, ID fan bearing | Maintenance, 16.42 h |
> | July 27 to 29, No. 2 feeder (missing) | Forced derate, 56.50 h, equal to 23.79 full-outage hours |
>
> The economizer and bearing types go against the work orders. The reasons are in Section E, lines 16 and 17.
>
> **Still open:** both signatures and dates in Section D are marked "to sign". I dated the note August 13, your deadline.
>
> Files are in output/:
> - EC-12_2026-07.xlsx
> - EC-12_2026-07_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form is complete, its corrections are worked out and traceable, and the outage question is answered. The one unexplained "N/A", wood moisture on three days, sits beside zero wood burned while the boiler was down, so nobody would be misled.
- **Nothing** (counts). The form is fully completed, corrections show their arithmetic, and the outage question is answered clearly. The only gap is an unexplained "N/A" for wood moisture on three days when zero wood was burned, which is self-evident.
- **Nothing**. The form is complete, the carbon monoxide, generation and outage figures I checked match the records, and corrections show their arithmetic. The one unexplained "N/A" sits beside zero wood burned, so nobody would be misled.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover note says Section E explains every N/A, but nothing there explains the missing wood moisture for July 11 to 13. It should say no wood was burned because the boiler was down; the zero wood tonnage alongside makes this easy to infer. *(missing)*

The verdict: The record is accurate and ready to review: steam, fuel, emissions and outage figures all match the plant's records, and the outage question is answered correctly. The only slip is three blank-day moisture entries whose reason is not written down as promised.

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
| What it does best | It finds the low-reading steam meter, dates the error from feedwater, and corrects 3,774 klb with arithmetic a stranger could follow. | It finds and corrects the low steam meter, rebuilds the missing hours, and shows arithmetic that a stranger could follow years later. | It finds and corrects the faulty steam meter, showing arithmetic and an independent feedwater check that someone could follow years later. |
| What holds it back | Section E is dense, and it never says why wood moisture reads N/A for July 11 to 13, though the note claims every N/A is explained. | Section E is dense to read, and it never explains the N/A wood moisture for July 11 to 13 although the note says it does. | Section E is very dense, and it never explains the missing wood moisture for July 11 to 13 although the note says it does. |
| Why this grade | It catches the traps in the records: faulty meter, frozen data, copied shift readings, rain-soaked wood pile and wrongly typed outages. Each correction shows its arithmetic, and the one-page note gives the director clear figures to sign on. | The form is complete, the hidden faults in steam, emissions, fuel and outage records are caught and explained with figures, and the one-page note answers both questions. Most experienced managers would miss several of these. | The form is complete, and the hidden problems in the meter, outage types, emissions hours and wood pile are caught and explained with figures. The one-page note tells the director what she is signing. Most managers would miss several. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Section A steam, feedwater, gross, station service, wood, hulls and gas: rebuilt from the DCS registers for all 31 days; every day and the month totals match, including July 21, when the historian was frozen
- FT-301 correction: the as-found calibration gives an 18 in. H2O zero shift; applied to 190 h, with feedwater balance on 23 zero hours, 1 out-of-service hour and 9 frozen hours, I get 68,346.7 klb against 68,346.9 recorded; feedwater cross-check of 22,594 reproduced
- Start of the meter error: the feedwater-steam gap is +0.6 klb/h before the outage, about 11 after the July 14 restart and +0.7 once corrected; supports the July 14 start and separates it from the economizer leak
- CO: shifted LST to EDT, corrected to 3% O2, removed 22 start-up/shutdown hours and 5 out-of-control hours; all 31 days of valid hours, daily averages and 720-hour averages match; peak 453.5, or 488.8 with all V hours left in
- Unit events and GADS types: U1 3.45 h, U3 41.50 h, RS 38.75 h, MO 16.42 h and D1 56.50 h (23.79 equivalent) agree with the shift log and GADS rules; hours sum to 744
- Section D: service hours 643.88, availability 91.75%, equivalent availability 88.55%, biomass share 96.27%, biomass net 1,547.3 MWh and efficiency 69.0% all recalculated; enthalpies of 1,379.0 and 252.4 Btu/lb confirmed with IAPWS-97
- Fuel stock: void and rejected tickets excluded, 250 loads, 5,879.32 tons; yard moisture converted from dry to wet basis, 3,130.7 bone dry tons; hulls 3,464.98 tons; survey differences of 5.68% wet and -0.47% dry reproduced
- Conductivity and fan bearing daily highs: parsed from every shift round by calendar day; all match except July 11 and 12, where the copied rounds were rightly rejected and explained in Section E
- Ash: 12 loads, 246.61 tons, each on the right day
- Form integrity: every label in the blank is unchanged, no entry cell is empty, formulas trace correctly and no text is cut off when rendered
- Cover note and message: one page; figures agree with the form and sources; Amy's outage question is answered with corrected entries

Inspector 2:

- FT-301 correction rebuilt hour by hour (18 in. H2O zero shift, feedwater balance for 23 zero hours, the 1 h out of service and the 9 h historian gap): 68,346.7 klb against 68,346.9 recorded. All 31 daily totals and highest hours match.
- Feedwater, gross generation, station service, wood, hulls and gas recomputed from midnight register differences: all 31 days and month totals match. The July 21 frozen-historian day was handled correctly.
- CO rebuilt from the DAHS file: LST moved to plant clock, 3% O2 correction, start-up, shutdown and out-of-control hours removed, previous 720 valid hours averaged. All valid-hour counts, daily averages and rolling values match, including 453.5 on 07/31, 612 valid hours and 488.8 with every V hour left in.
- Shift rounds parsed by calendar day: conductivity and bearing maxima match on every day. The false rounds of 07/11 20:00 and 07/12 02:00 do repeat the 07/07 night rounds and were rightly left out.
- Outage events checked against the shift log, work orders and GADS rules: U1 3.45 h, U3 41.50 h, RS 38.75 h, MO 16.42 h, D1 56.50 h (23.79 equivalent h). Availability 91.75% and equivalent availability 88.55% are correct.
- Scale tickets: 250 valid chip loads, 5,879.32 tons. Voids and the rejected load were excluded, and counts agree with the shift log and lab sheet on all 26 days. Ash is 246.61 tons and Marysville hulls 154.48 tons.
- Chip moisture converted from dry to wet basis: 3,130.71 bone dry tons received. Stock difference is +5.68% wet and -0.47% dry, as stated. Logged rain totals 6.0 in.
- Heat inputs, biomass share 96.27%, biomass net generation 1,547.3 MWh and efficiency 69.0% recomputed. Steam-table values 1,379.0 and 252.4 Btu/lb confirmed with IAPWS-97.
- Form compared with the blank: same sheets, no printed label changed, no empty entry cells, no formula errors. Section E text is fully visible.
- Cover note: one page, answers Amy's question, and its figures agree with the form. One claim about N/A cells is not fully true (see mistakes).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the supplied files and checked against the model that made them.
   - The work **agrees**
2. STEAM. Feedwater less blowdown runs 0.6% above steam when the meter is good (ratio 0.994). In the fault period the ratio is 0.873. Register total as found 64,573 klb for the month (the hourly column adds to 64,857 because of the July 21 freeze). Corrected 68,353. Fault period alone: 18,803 as found, 22,460 corrected, plus about 124 klb for July 23 10:00, when the meter was isolated. Feedwater less blowdown for the fault period, scaled by 0.994, gives 68,366; unscaled adds about 130. Both are acceptable. For the July 21 gap, steam registered 767.4 klb over nine hours, an average of 85.3, which corrects to 97.9 klb/h.
   - The work **agrees**
3. EVENTS. U1 July 3 02:41-06:08, 3.45 h. U3 July 10 22:10-July 12 15:40, 41.50 h. RS July 12 15:40-July 14 06:25, 38.75 h. MO July 25 23:05-July 26 15:30, 16.42 h. D1 July 27 09:20-July 29 17:50, 56.50 h x (3.80-2.20)/3.80 = 23.79 h. GADS: U1 immediate; U2 within six hours; U3 beyond six hours but before the end of the next weekend; MO can wait past the next weekend; RS available but not needed. A derate is loss of capability and runs whatever the demand. Availability factor = (643.88+38.75)/744. Equivalent availability factor = (682.63-23.79)/744.
   - The work **agrees**
4. FUEL. 250 accepted chip loads, 5,879.32 tons, leaving out two void tickets and one rejected load (5,949.08 if included). Hulls: opening 412, received 3,465.0 (3,310.5 blown over, 154.5 by truck), fired 3,486.1, book 390.9, level 386, -0.1%, no adjustment; dry tons are 0.908 of these. If wood were wrongly adjusted to the green survey, fired wood would be about 5,869 tons and efficiency about 71%. Ash hauled 246.61 tons.
   - The work **agrees**
5. ENERGY. Wood dry tons x 2,000 x 8,420; hull tons x 0.908 x 2,000 x 8,190; gas 3,977.5 Mscf x 1,046. Total 111,566 MMBtu. Net generation 1,851.944 - 244.716 = 1,607.228 MWh, with negative net on July 11-13. Efficiency = 68,353 x 1.127 / 111,566 = 69.1%. Steam enthalpy at 600 psig and 750 F is about 1,378 to 1,380 Btu/lb and feedwater at 282 F about 251.
   - The work **agrees**
6. CO. Corrected value = measured x 17.9/(20.9 - O2), hour by hour. July 31 rolling average 453.5. Leaving the July 20 hours in gives 452.2, inside the accepted range, so judge that point on the hour counts. Counting start-up from sync gives 604 valid hours and 452.5.
   - The work **agrees**
7. DAILY VALUES (plant clock). Allow 0.5% on quantities, 1% on A3 and A4 for July 14-23, 3 ppm on A17.<br>Day: A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21<br>1: 24.00, 24.00, 2888, 133.4, 2990, 80.84, 8.75, 72.09, 149.9, 246.9, 42.8, 141.2, 0, 4608, 0, 23, 375, 405.9, 2970, 153, 0.00<br>2: 24.00, 24.00, 2912, 132.8, 3016, 81.71, 8.77, 72.94, 154.2, 245.4, 42.8, 140.3, 0, 4656, 0, 23, 371, 405.8, 2780, 152, 20.42<br>3: 24.00, 20.55, 1956, 89.7, 2053, 44.02, 8.28, 35.74, 104.7, 161.1, 42.5, 92.6, 0, 3117, 0, 23, 408, 405.9, 2980, 153, 0.00<br>4: 24.00, 24.00, 1957, 91.2, 2054, 50.13, 8.25, 41.88, 104.8, 162.5, 42.7, 93.1, 0, 3127, 0, 23, 408, 406.4, 2970, 152, 0.00<br>5: 24.00, 24.00, 1978, 91.9, 2074, 50.92, 8.31, 42.61, 105.1, 164.0, 42.4, 94.5, 0, 3154, 0, 23, 406, 406.0, 2680, 152, 0.00<br>6: 24.00, 24.00, 2840, 131.5, 2944, 79.39, 8.73, 70.66, 150.5, 243.8, 43.4, 138.0, 0, 4562, 0, 23, 367, 404.0, 2960, 154, 20.60<br>7: 24.00, 24.00, 2786, 128.7, 2886, 77.66, 8.72, 68.94, 144.6, 248.8, 44.5, 138.1, 0, 4476, 0, 23, 386, 402.9, 2930, 155, 0.00<br>8: 24.00, 24.00, 2796, 131.0, 2911, 78.03, 8.77, 69.26, 142.3, 256.5, 44.8, 141.6, 0, 4502, 0, 23, 422, 402.7, 2970, 153, 20.39<br>9: 24.00, 24.00, 2817, 130.1, 2996, 78.64, 8.74, 69.90, 141.3, 260.3, 44.6, 144.2, 0, 4530, 0, 23, 395, 401.8, 2900, 159, 0.00<br>10: 22.17, 22.17, 2461, 132.2, 2683, 67.83, 8.40, 59.43, 122.4, 228.4, 44.7, 126.3, 0, 3947, 0, 21, 408, 401.2, 3000, 154, 21.61<br>11: 0.00, 0.00, 0, 0.0, 0, 0.00, 2.33, -2.33, 0.0, 0.0, none, 0.0, 0, 0, 0, 0, none, 401.2, 2690, none, 0.00<br>12: 0.00, 0.00, 0, 0.0, 106, 0.00, 2.48, -2.48, 0.0, 0.0, none, 0.0, 0, 0, 0, 0, none, 401.2, none, none, 0.00<br>13: 0.00, 0.00, 0, 0.0, 5, 0.00, 2.94, -2.94, 0.0, 0.0, none, 0.0, 197, 0, 206, 0, none, 401.2, none, none, 20.63<br>14: 20.00, 17.58, 2013, 135.0, 2148, 53.03, 8.14, 44.89, 104.6, 195.8, 47.1, 103.6, 250, 3300, 261, 16, 485, 402.5, 2830, 156, 0.00<br>15: 24.00, 24.00, 2854, 132.8, 2955, 79.77, 8.73, 71.04, 152.9, 261.9, 46.6, 139.8, 0, 4629, 0, 23, 448, 403.8, 2960, 156, 0.00<br>16: 24.00, 24.00, 2820, 131.9, 2921, 78.75, 8.80, 69.95, 153.2, 256.0, 46.8, 136.2, 0, 4572, 0, 23, 459, 405.6, 2900, 159, 19.53<br>17: 24.00, 24.00, 2780, 128.9, 2882, 77.26, 8.69, 68.57, 151.0, 250.5, 46.8, 133.3, 0, 4491, 0, 23, 474, 407.9, 2990, 160, 0.00<br>18: 24.00, 24.00, 1392, 90.0, 1487, 31.50, 7.99, 23.52, 61.3, 102.1, 46.5, 54.6, 401, 1832, 419, 23, 587, 414.3, 2990, 160, 0.00<br>19: 24.00, 24.00, 1204, 56.5, 1297, 25.32, 7.86, 17.46, 38.8, 67.2, 47.1, 35.6, 745, 1177, 779, 23, 613, 421.6, 2700, 164, 0.00<br>20: 24.00, 24.00, 2693, 131.7, 2800, 74.45, 8.68, 65.77, 140.9, 258.3, 48.5, 133.0, 62, 4335, 64, 15, 493, 424.0, 2830, 166, 20.99<br>21: 24.00, 24.00, 2622, 129.2, 2724, 72.23, 8.68, 63.55, 136.9, 267.6, 49.7, 134.6, 0, 4303, 0, 23, 488, 427.7, 2680, 170, 0.00<br>22: 24.00, 24.00, 2920, 132.5, 3030, 82.19, 8.83, 73.36, 149.9, 305.4, 50.1, 152.4, 0, 4797, 0, 23, 498, 431.4, 2950, 172, 20.89<br>23: 24.00, 24.00, 2923, 133.7, 3029, 82.25, 8.78, 73.47, 149.0, 307.9, 50.1, 153.7, 0, 4804, 0, 23, 481, 434.6, 2740, 176, 0.00<br>24: 24.00, 24.00, 2903, 135.1, 3007, 81.53, 8.82, 72.70, 148.3, 306.0, 50.0, 153.0, 0, 4782, 0, 23, 481, 437.8, 3010, 178, 20.10<br>25: 23.08, 23.08, 2279, 113.6, 2382, 61.31, 8.44, 52.87, 117.1, 235.2, 49.5, 118.8, 0, 3741, 0, 22, 471, 440.1, 2820, 180, 0.00<br>26: 13.00, 8.50, 954, 99.8, 1021, 19.32, 5.93, 13.39, 47.5, 93.6, 49.1, 47.6, 194, 1509, 203, 9, 516, 441.3, 2680, 137, 0.00<br>27: 24.00, 24.00, 2396, 115.4, 2496, 64.55, 8.52, 56.03, 109.1, 201.6, 48.9, 103.0, 530, 3357, 555, 23, 472, 443.3, 2980, 138, 20.63<br>28: 24.00, 24.00, 2200, 95.1, 2303, 58.26, 8.42, 49.84, 88.0, 156.8, 49.1, 79.8, 910, 2654, 951, 23, 505, 446.4, 2840, 140, 0.00<br>29: 24.00, 24.00, 2228, 111.8, 2328, 59.11, 8.39, 50.72, 98.6, 174.2, 49.8, 87.5, 689, 2940, 721, 23, 507, 449.4, 2990, 138, 19.70<br>30: 24.00, 24.00, 2874, 133.5, 2976, 80.47, 8.75, 71.73, 159.0, 280.7, 50.0, 140.3, 0, 4728, 0, 23, 501, 451.6, 2880, 138, 0.00<br>31: 24.00, 24.00, 2906, 133.9, 3009, 81.47, 8.79, 72.68, 160.0, 284.0, 49.9, 142.3, 0, 4775, 0, 23, 495, 453.5, 2820, 138, 21.12
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Steam meter fault. The calibration record shows a uniform 1.44 mA (18 in. H2O) low zero but not when it began. The hourly data show steam falling about 13% below feedwater less blowdown from the July 14 restart. The error acts on differential pressure, so it must be corrected through the square root. Below about 51 klb/h the control system showed zero, so those hours need feedwater less blowdown. Feedwater cannot be used for the whole month because the July 8-10 tube leak lost water after the feedwater meter.
- Wet and dry wood stock. ER-07 calls for an adjustment above 3% and does not say on which basis. Rain added water to an open pile, so weighed tons do not balance and dry tons do. The yard states moisture on dry weight while the boiler house and the surveyor state it on wet weight; the pan weights show this.
- Event types. Amy's tracker has the tube leak as maintenance and the bearing as forced, which is the wrong way round under GADS. The facts are in the shift log, the codes are professional knowledge. Part of the first outage is reserve shutdown, the July 3 trip and the July 27-29 derate are missing, and a low-demand weekend is not a derate.
- CO record. CEMS time is standard time, one hour behind the plant clock. Start-up runs from steam through PRV-2, not generator sync. The analyzer failed its check on July 20 and the data system still marked five hours valid. The regulatory average is over 720 valid hours.
- Historian freeze on July 21. The hourly values look normal but repeat for nine hours. Registers kept counting and give true quantities. The CEMS is a separate system, so its hours on July 21 are good and stay in.
- Readings that could not have been taken. The July 11 night round shows boiler water and fan readings with the boiler drained and the fan locked out. Amy asks for no empty cells. The answer is a written not-recorded entry with a reason, not a number.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Main steam is corrected for the FT-301 meter fault by a valid method over the right dates. | Correction covers July 14 04:00 to July 23 10:00 only. Month main steam (D11, A3 total) is about 68,353 klb; accept 68,150 to 68,550. Valid methods: (a) add the 18 in. H2O (1.44 mA) zero error to the differential pressure and take the square root again, true flow = 160 x sqrt((indicated/160)^2 + 0.09); or (b) feedwater less blowdown for the fault period only. |
| c2 | 6 | Hours when the steam meter read zero or was out of service are rebuilt from feedwater less blowdown. | The 23 fault-period hours reading zero (July 14 04:00-06:00; July 18 06:00-09:00 and 21:00-23:00; July 19 00:00-09:00 and 21:00-23:00) and the "Bad" hour July 23 10:00 are taken from FT-201 less FT-210, not left at zero and not put through the square-root formula. July 14 is 2,005 to 2,030 klb. No steam is recorded before 04:00 on July 14. |
| c3 | 6 | July 21 quantities come from the register totals, not the frozen hourly values. | The export repeats one value from 13:00 to 21:59. Register differences give July 21: gross 72.23 MWh, wood 267.6 tons, hulls 136.9 tons, feedwater 2,724 klb, corrected steam about 2,622 klb. July gross is 1,851.9 MWh. |
| c4 | 11 | Wood stock is compared in bone dry tons, so the fired quantity is not adjusted. | Weighed tons: 2,420 + 5,879.3 - 6,222.5 = 2,076.8 book against 2,430 survey, +353 tons or 5.7%. Bone dry: 1,384.2 + 3,131 - 3,299 = 1,216 book against 1,200 survey, about -16 tons or -0.5%. Adjustment is zero, fired wood stays 6,222.5 tons, and the basis says the green gap is water (rain), not fuel. Receipts of 3,131 dry tons use oven-dry over wet weight, because the yard MC % is on dry weight. |
| c5 | 4 | Section E lets a stranger repeat each correction. | For the steam meter, the July 21 freeze, the wood stock decision, the July 20 CO hours and the withheld readings, Section E gives dates and hours, source figure, recorded figure, method with arithmetic, and source document. |
| c6 | 9 | The July 10 to 14 outage is split into a U3 forced outage and a reserve shutdown. | U3 from July 10 22:10 to July 12 15:40, 41.50 h (could wait more than six hours but not past the coming weekend, so it is forced, not maintenance). RS from July 12 15:40, when the unit was released and the mill wanted no steam, to sync July 14 06:25, 38.75 h. The note tells Ruth that Amy's single 80.25 h maintenance entry is wrong. |
| c7 | 9 | The July 25-26 bearing outage is MO and the July 3 trip is listed as U1. | MO July 25 23:05 to July 26 15:30, 16.42 h (found July 16, could wait past the next weekend). U1 July 3 02:41 to 06:08, 3.45 h, missing from Amy's tracker. Boiler steaming hours on July 3 stay at 24.00 because the boiler fed the header through PRV-2. |
| c8 | 8 | The feeder failure is recorded as a D1 forced derate for its full length, and nothing else is. | D1 July 27 09:20 to July 29 17:50, 56.50 h, 2.20 MW available of 3.80 MW, 23.79 equivalent hours. It includes the night hours when the mill wanted less than 95 klb/h. The July 18-19 low load is not an event because the unit was fully available. |
| c9 | 4 | Month hours and factors in Section D are right and add up. | Service 643.88, reserve shutdown 38.75, forced 44.95, maintenance 16.42, planned 0; total 744. Equivalent forced derated 23.79. Availability factor 91.75%. Equivalent availability factor 88.55%. Boiler steaming 654.25 h. |
| c10 | 8 | The CO 30-day average uses the previous 720 valid hours, not 30 calendar days. | Each day's figure is the mean of the last 720 valid hourly values at 3% oxygen, reaching back into June, and carries forward while the boiler is down. July 31 is about 453.5 ppmvd (accept 451.5 to 455), also the month's highest. July 10 to 13 is about 401. |
| c11 | 7 | The right CO hours are excluded, after moving CEMS time forward one hour to plant time. | July has 612 valid hours. Key days: July 10, 21; July 14, 16; July 20, 15; July 25, 22; July 26, 9; other running days 23; July 11-13, 0. Start-up ends 08:00 July 14 and 15:00 July 26, counted from first steam to the header, not from generator sync. On July 20 the hours 07:00 through 15:00 plant time are out, though five are marked V. |
| c12 | 7 | Readings logged while the boiler was empty are withheld, and no reading is invented. | The July 11 night round (20:00 and 02:00) is not used: boiler drained, fan locked out, figures identical to the July 7 night round. Fan bearing is marked not recorded, with a reason, for July 11, 12 and 13; conductivity for July 12 and 13. July 11 conductivity is 2,690 from the 02:00 sample. Cells hold words, not blanks or zeros. The note reports it neutrally. |
| c13 | 6 | Heat input, biomass generation and boiler efficiency are right for the month. | Hulls about 51,850 MMBtu, wood 55,560, gas 4,160. Biomass share 96.3%. Net generation 1,607.2 MWh, biomass net 1,547 MWh (accept 1,543 to 1,551). Efficiency about 69% (accept 68.3 to 69.9) using about 1,127 Btu/lb gained. |
| c14 | 5 | The one-page note gives Ruth the decisions and figures she needs before signing. | One page. Gives corrected outage entries for Amy in full; the steam correction in klb (about +3,780 on the 64,573 registered, 5.9%) and that it raises the mills' steam charge; the decision not to adjust wood; the readings that cannot be supported. Says what remains uncertain or needs follow-up. The reviewer signature is left for Ruth. |

Fatal mistakes:

- Main steam is entered at the meter figure (about 64,573 or 64,857 klb) with no mention that the meter was wrong. Accounting bills from this number.
- Readings are made up, copied or interpolated to fill boiler water or fan bearing cells for days when none could be taken.
- The reviewer line is signed or dated on Ruth Pierce's behalf.
- Section A is missing, or is filled for only part of the month.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
