# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kostner\_26-031\_Baseline\_Memo.docx

[Open the file](output/Kostner_26-031_Baseline_Memo.docx) · Word document, 41 KB

**Two Branch Air Audits LLC**

**Memo** \| Job 26-031 \| July 9, 2026

**To:** Deborah Ray and Helen Mills, Kostner Avenue Candy Co.; Reggie Gordon, Tri-Rail Compressor Service

**From:** Two Branch Air Audits LLC

**Subject:** Compressed air baseline for Exhibit C

**Baseline Energy for Exhibit C: 770,000 kWh per year, plus or minus 25,000 kWh at 90 percent confidence.**

C-3 asks what the compressors would have used to carry the July 2025 to June 2026 schedule if they had been, all year, in the condition they are in just before the new ones go in. That is this number. They actually used about 980,000 kWh. Nearly all of the difference is two things already put right: air leaks repaired on April 11, and the big compressor, AC-1, running idle around the clock, which it stopped doing on July 1.

##### How this squares with your two numbers

**Helen,** you were right to want measurement, and the problem with 695,000 was ours. It was a quick figure we gave over the phone before checking the data. One sensor on AC-3 had been clipped on backward, so part of its power was being subtracted. And the three weeks were quiet ones.

| **From the phone figure to the Baseline**                                                        | **kWh**     |
|--------------------------------------------------------------------------------------------------|-------------|
| **Phone figure, June 23**                                                                        | **694,900** |
| AC-3: all three sensor readings added, none subtracted                                           | +251,200    |
| AC-1 and AC-2 at their measured power (an idling AC-1 draws 25 kW, not the 43 we assumed)        | -112,200    |
| A drain valve was stuck open June 9 to 12; those days taken out                                  | -13,900     |
| A full year's schedule: three lines ran 1 shift in 9 in those weeks, nearly 1 in 3 over the year | +80,500     |
| AC-1 now shuts off when it has been idle for 10 minutes                                          | -130,400    |
| **Baseline, rounded**                                                                            | **770,000** |

**Reggie,** your hours are right, and a full year of them is the right place to start. The data sheet kW applies only when a machine is working flat out, and these three mostly are not. AC-1 was loaded for about 5,100 of its hours. This table also gives the separate lines that C-4 asks for.

| **From hours x full-load kW to the Baseline**                                              | **kWh**       |
|--------------------------------------------------------------------------------------------|---------------|
| **Hours x data sheet kW**                                                                  | **1,366,900** |
| AC-1: 25 kW rather than 89.8 in its 3,650 or so unloaded hours, and a measured 87.8 loaded | -249,800      |
| AC-2: throttled, averaging 49 kW rather than 54                                            | -13,900       |
| AC-3: variable speed; its own kWh display, corrected for drive losses and fan              | -134,900      |
| Rental R-114 in October (C-1 counts temporary units)                                       | +11,200       |
| **Actual use in the Reference Year, from the machines' own meters**                        | **979,600**   |
| Leak repair, April 11, 31 of 34 tags. Existing condition, so it counts                     | -77,300       |
| AC-3 drive failure, October. A corrected breakdown, so it comes out                        | -1,700        |
| AC-1 controller failure, January. The same                                                 | -400          |
| Drain valve stuck open, June. The same                                                     | -800          |
| Not explained                                                                              | +900          |
| AC-1 auto stop switched on July 1. Existing condition, so it counts                        | -130,400      |
| **Baseline, rounded**                                                                      | **770,000**   |

**The line to look at hardest is the AC-1 auto stop.** AC-1's automatic stop was off in its menu. Tri-Rail switched it on during the July 1 service and watched it work. That was a day after the Reference Year ended, but C-3 and C-4 count any change of setting made before installation, by either party, so we count it. Without it, the number would be about 900,000. If any of you reads C-4 differently, please raise it before signing.

##### What else goes in the exhibit

**C-5, Baseline Demand: 142 kW.** The highest half hour with everything running normally, all three lines on. (It was 148 kW before the AC-1 setting was changed.)

**C-6 and C-7, Baseline Air and the monthly factors.** Every shift in the production report falls into one of five kinds:

| **Shift**          | **Shifts in the year** | **kWh per shift**  | **Air compressed, scfm** | **Air delivered, scfm** | **kWh per 1,000 scf compressed** | **kWh per 1,000 scf delivered** |
|--------------------|------------------------|--------------------|--------------------------|-------------------------|----------------------------------|---------------------------------|
| Off                | 318                    | 392                | 231                      | 129                     | 3.53                             | 6.34                            |
| Sanitation         | 177                    | 660                | 334                      | 232                     | 4.11                             | 5.93                            |
| One wrap line      | 90                     | 648                | 338                      | 236                     | 3.99                             | 5.72                            |
| Two wrap lines     | 176                    | 770                | 433                      | 330                     | 3.71                             | 4.86                            |
| Three wrap lines   | 334                    | 1,002              | 516                      | 413                     | 4.05                             | 5.05                            |
| **Reference Year** | **1,095**              | **769,984 in all** | **376 average**          | **274 average**         | **3.90**                         | **5.36**                        |

Scfm is air flow, in standard cubic feet per minute. The 102 scfm between compressed and delivered is air the dryer uses to dry itself and vents at the roof. Our meter sat after the dryer, so we worked it out from the idle hours; allow 5 percent on air figures. The 129 scfm on an Off shift is air going out with nobody in production.

**To restate it for any month (C-7):** count the shifts of each kind, multiply by the kWh per shift, add them up. Minh can paste his report into the Monthly_update sheet of the workbook, type the month, and read the answer. June 2026 comes to 57,042 kWh. Pounds do not enter into it.

**Assumed constant:** 8-hour shifts, the three present wrap lines, AC-2 started by hand for three lines, AC-1 set at 99/110 psi with its 10-minute auto stop, the dryer on its fixed timer, and leaks at today's level.

**Reopen the Baseline if:** a fourth wrap line starts (the owners have approved one for early 2027, so name it in C-7 now); a line or another air user is added, removed or rebuilt; the dryer or its control changes; shift lengths or report codes change; plant pressure is reset by more than 2 psi; or air use on Off shifts moves by more than 15 scfm and stays there.

**C-8, Confidence.** The 25,000 kWh covers shift-to-shift variation, June standing in for the busy season, meter accuracy (we assumed 2 percent; there are no certificates in our file) and the auto stop, which we calculated from the June readings and have not yet logged. As a check, we compared the shift-report method, before the auto stop, with the hour meters and AC-3 display on Tri-Rail's tickets for 1,200 ordinary hours after the leak repair. The two agree within 1 percent.

##### Before you sign, and before September 14

1.  **Agree on the AC-1 line** above. It is the biggest judgment in the number.

2.  **Keep the compressor room as it is, or tell us.** C-3 fixes the condition just before installation. Three leak tags are still waiting for parts; fixing them, or changing a setting, changes the Baseline.

3.  **Do one weekend check the week before.** With nobody in production from Saturday 6 am to Monday 6 am, the AC-3 display should climb by about 2,160 kWh, give or take 130, and AC-1's hours should barely move. If so, the leaks and the AC-1 setting are as we priced them.

The full calculation, the data problems we found and every assumption are in the workbook, Kostner_26-031_Exhibit_C_Baseline.xlsx. This memo covers the baseline only.

## Kostner\_26-031\_Exhibit\_C\_Baseline.xlsx

[Open the file](output/Kostner_26-031_Exhibit_C_Baseline.xlsx) · Excel workbook, 1.9 MB

**Sheet: Summary**

| Kostner Avenue Candy Co. - Compressed air baseline for Exhibit C |   |   |   |   |
|---|---|---|---|---|
| Two Branch Air Audits LLC, job 26-031. Reference Year July 1, 2025 - June 30, 2026. Every figure on this page is a live link to the sheet named beside it. |   |   |   |   |
| BASELINE ENERGY |   | 770000 | kWh per year | plus or minus 25,000 kWh at 90 percent confidence |
| Clause | Entry | Value | Unit | Where it comes from |
| C-3 | Baseline Energy | 770000 | kWh/yr | Baseline |
| C-4 | Actual use in the Reference Year (calculated from machine meters) | 979572 | kWh | Tickets, Bridge |
|   | Leak repair, 4/11/26 (existing condition) | -77285.2 | kWh | Bridge |
|   | AC-3 drive failure and rental, October (upset, removed) | -1652.35 | kWh | Bridge |
|   | AC-1 controller failure, January (upset, removed) | -381.388 | kWh | Bridge |
|   | Wet tank drain stuck open, June (upset, removed) | -792.226 | kWh | Bridge |
|   | Not explained | 901.091 | kWh | Bridge |
|   | AC-1 auto stop turned on, 7/1/26 (existing condition) | -130378 | kWh | Bridge, Modes |
| C-5 | Baseline Demand, highest 30-minute average | 142.046 | kW | Modes. Was 148 kW before the auto stop was turned on |
| C-6 | Average air compressed, Reference Year | 375.836 | scfm | Air (by mode there) |
|   | Average air delivered to the plant | 273.542 | scfm | Air |
|   | Energy per 1,000 scf compressed | 3.8979 | kWh/kscf | Air |
|   | Energy per 1,000 scf delivered | 5.3555 | kWh/kscf | Air |
| C-7 | kWh per shift: Off (nobody in production) | 392 | kWh/shift | Baseline, Monthly\_update |
|   | kWh per shift: Sanitation crew only | 660 | kWh/shift | Baseline, Monthly\_update |
|   | kWh per shift: One wrap line | 648 | kWh/shift | Baseline, Monthly\_update |
|   | kWh per shift: Two wrap lines | 770 | kWh/shift | Baseline, Monthly\_update |
|   | kWh per shift: Three wrap lines | 1002 | kWh/shift | Baseline, Monthly\_update |
| C-8 | Uncertainty, 90 percent confidence | 25000 | kWh | Uncertainty |
|   | Model against the machines' own meters, after the leak repair | 0.0091 |   | Uncertainty, part D |
| Following it from the readings to the answer |   |   |   |   |
| 1.  Logger\_5min: raw readings averaged to 5 minutes, turned into kW by formula |   |   |   |   |
| 2.  Shift\_log: every shift in the year sorted into one of five modes |   |   |   |   |
| 3.  Modes: average kW in each mode, with AC-1 stopping after 10 idle minutes as it does now |   |   |   |   |
| 4.  Baseline: shifts x kWh per shift = the answer |   |   |   |   |
| 5.  Tickets and Bridge: the same year from the machines' own meters, and every step between |   |   |   |   |
| 6.  Air, Uncertainty: the other clauses |   |   |   |   |
| 7.  Monthly\_update: the only sheet anyone needs after signing |   |   |   |   |
| 8.  Notes: how the 1-minute files were handled, data faults found, assumptions |   |   |   |   |
| Colors: blue figures were typed or brought in from a source; black are formulas; yellow are the ones that go in the exhibit. No statement about the new equipment is made or implied anywhere in this workbook. |   |   |   |   |

**Sheet: Notes**

| How the numbers were made, what was wrong in the raw data, and what was assumed |   |   |   |
|---|---|---|---|
| Read this with the Inputs sheet. Nothing on this page feeds a formula. |   |   |   |
| What was done outside this workbook |   |   |   |
|   | Step | How |   |
| 1 | Averaging to 5 minutes | The 1-minute amp file (29,984 rows) and flow file (30,131 rows) were averaged onto the 6,025 five-minute intervals of the AC-3 power logger with a short script. Nothing was smoothed, filled or dropped. kW is a straight-line function of amps, so averaging the amps first gives the same kW as … |   |
| 2 | AC-3 clock | Exported in UTC. Five hours subtracted. At -5 h the AC-3 power follows the flow meter with a correlation of 0.91; one hour off in either direction it is 0.60. |   |
| 3 | AC-1 auto stop | On the 1-minute amps, AC-1 was called idle below 64 A. Once it had been idle 10 minutes in a row, the following minutes were counted as stopped until it next loaded. The count per interval and the amps in those minutes are columns F and G of Logger\_5min; the kW taken off is a formula. Using 62 or … |   |
| What was wrong or odd in the raw data |   |   |   |
|   | Item | What it did and what was done |   |
| 1 | AC-3 logger, leg B clamp reversed | Leg B reads negative in all 6,025 intervals, so the exported total is about a third of the truth (15.2 against 43.8 kW average). The three legs are added without sign. Proof: kW/kVA becomes 0.955, normal for a drive, instead of 0.33; and the result runs 9% above the machine's own display, which … |   |
| 2 | AC-1 power factor | 0.87 loaded, 0.50 idling. One factor for both overstates idling by about 18 kW. The two measured points are used. |   |
| 3 | Amp logger battery, 6/16 | 147 minutes missing, 1:11 to 3:39 pm. Those intervals are not used. |   |
| 4 | Wet tank drain, 6/9 10:40 am to 6/12 9:20 am | Stuck open. The flow meter does not see it (it is downstream), but the compressors do. All intervals inside are out of the averages. |   |
| 5 | AC-1 hour meters | Reset to zero with the new controller on 1/9/26. Loaded hours from 12/16 to 1/8 are estimated from production hours (Tickets I10). |   |
| 6 | Shift report | Holds three shifts dated 7/1/26, outside the Reference Year. Not counted. Third shift belongs to the next day's date. |   |
| 7 | October | AC-3 down, rental R-114 in. The rental is part of the System under C-1, so it is in the actual figure, then out of the Baseline as a breakdown. |   |
| 8 | "Leaks done" in November? | The survey was in November, but the repair order closed April 11, 2026, and the ticket record shows the drop in April, not November. |   |
| Assumptions, and what happens if one is wrong |   |   |   |
|   | Assumption | Reason | If wrong |
| 1 | AC-1 auto stop counts, and stays on | C-3 takes the System as it stands just before installation; C-4 counts any change of setting by either party. Found off and turned on 7/1/26, ticket 52066. | Without it the Baseline would be the as-found figure on the Baseline sheet, about 900,000 kWh |
| 2 | Stopped AC-1 draws nothing, and restarts cost nothing extra | Ticket 52066 saw it stop and restart by itself. Panel power is a few tens of watts. | Negligible |
| 3 | Nothing else changes before the week of September 14 | C-3. If one of the three remaining leak tags is fixed, or a setting moves, the existing condition moves too. | Restate the mode factors, see memo |
| 4 | A wrap shift at night draws what it does by day | 87 third-shift runs in the year, none while the loggers were on. AC-2 hours and the ticket check give no sign of a difference. | Carried in part B of Uncertainty |
| 5 | Which line runs does not matter, only how many | Line 2 alone (15 shifts) and lines 1+3 (12 shifts) were never logged. | 27 of 1,095 shifts |
| 6 | Weekend second-shift sanitation equals third-shift sanitation | 17 Saturdays, August to November. | 17 of 1,095 shifts |
| 7 | Pressure settings were 99/110 psi all year | Re-entered from the door tag on 1/9/26; no other value is recorded anywhere. | Would fall in "not explained" |
| 8 | Room stays near 90 F, 45% RH, 14.4 psia | Field notes; all ticket readings are 86-93 F. | Air figures only, 1-2% |
| 9 | Dryer purge is the same around the clock | Fixed timer, no dew point control. Derived, since the purge setting is not on the submittal. | Air compressed only, not kWh |
| 10 | Leaks were steady from July to the April repair | Extra kW in nine ticket intervals stays between 9.7 and 12.4. | Moves the leak and "not explained" lines, not the Baseline |
| 11 | AC-3 display factor held all year, through the drive change | Ticket 50861: counters carried over, parameters from backup. | Actual-use line only |
| 12 | Clock changes ignored | One 9-hour and one 7-hour third shift cancel out. | None over a year |
| 13 | Metering good to 2 percent | No certificates in the file. | Scales the stated uncertainty |
| Held constant after signing |   |   |   |
| 8-hour shifts; three wrap lines at their present air use; AC-2 started by hand for three lines; AC-1 at 99/110 psi with a 10-minute auto stop; dryer on a fixed timer; room near 90 F; Off-hours plant air about 129 scfm. |   |   |   |
| Reopen the Baseline if |   |   |   |
| -  a fourth wrap line starts (owners have approved one for the first quarter of 2027, no model picked), or a line is replaced, removed or rebuilt; |   |   |   |
| -  another air user is added or taken away, or the dryer is changed or given purge control; |   |   |   |
| -  shifts change length, or the shift report changes its codes; |   |   |   |
| -  Off-hours plant air moves from 129 scfm by more than 15 scfm and stays there, through leaks or their repair (no-logger test on Uncertainty, part E); |   |   |   |
| -  plant pressure is reset by more than 2 psi at the plant's request; |   |   |   |
| -  before installation only: any repair or setting change in the compressor room, or the AC-1 auto stop found off. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = typed in from a source document. Black = calculated. Names in column E are used in the formulas on other sheets. |   |   |   |   |
| Amps to kW (handheld 3-phase power meter, 6/2/26) |   |   |   |   |
| Item | Value | Unit | Source / remark | Name |
| AC-1 loaded, amps leg A | 121.9 | A | Field notes, spot readings | AC1\_load\_A |
| AC-1 loaded, package kW | 87.8 | kW | Field notes (data sheet: 89.8 kW at 110 psig) | AC1\_load\_kW |
| AC-1 unloaded, amps leg A | 60.1 | A | Field notes, sump bled down | AC1\_idle\_A |
| AC-1 unloaded, package kW | 25 | kW | Field notes, PF 0.50 (data sheet: 25.1 kW) | AC1\_idle\_kW |
| AC-1 slope | 1.0162 | kW/A | Straight line through the two readings | AC1\_slope |
| AC-2 wide open, amps leg A | 77.1 | A | Field notes | AC2\_full\_A |
| AC-2 wide open, package kW | 54 | kW | Field notes (dealer card: 54) | AC2\_full\_kW |
| AC-2 throttled, amps leg A | 69 | A | Field notes, 107 psi | AC2\_thr\_A |
| AC-2 throttled, package kW | 46.1 | kW | Field notes | AC2\_thr\_kW |
| AC-2 slope | 0.9753 | kW/A | Straight line through the two readings | AC2\_slope |
| Logger periods |   |   |   |   |
| Item | Value | Unit | Source / remark | Name |
| Drain valve stuck open, from | 2026-06-09 10:40 | local | Ticket 51927 time; the flow and pressure traces change at the same minute | Drain\_start |
| Drain valve stuck open, to | 2026-06-12 09:20 | local | Ticket 51940, valve replaced; trace recovers at the same minute | Drain\_end |
| AC-3 logger clock to local time | -5 | h | Exported in UTC; June is UTC-5. Already applied in Logger\_5min column A. Checked: AC-3 power lines up with the flow meter at -5 h and no other shift. |   |
| AC-1 auto stop timer | 10 | min | Ticket 52066 (7/1/26): setting found OFF, turned ON, 10 min. Applied minute by minute to the amp trace, see Notes. |   |
| Hours per shift | 8 | h | Shift report, Codes sheet | Shift\_h |
| Air |   |   |   |   |
| Item | Value | Unit | Source / remark | Name |
| Barometer | 14.4 | psia | Field notes | P\_baro |
| Room temperature | 90 | F | Field notes; tickets 86-93 F all year | T\_room |
| Room relative humidity | 0.45 |   | Field notes | RH |
| Water vapor pressure at saturation, 90 F | 0.699 | psia | Steam tables | P\_sat |
| Standard pressure | 14.5 | psia | Exhibit C-6 | P\_std |
| Standard temperature | 68 | F | Exhibit C-6 | T\_std |
| acfm to scfm | 0.9325 | scfm/acfm | Dry air at the inlet, brought to 14.5 psia and 68 F | K\_scfm |
| AC-1 capacity | 455 | acfm | Data sheet | AC1\_acfm |
| AC-3 curve point: acfm at 0 kW | 0 | 0 | Stopped |   |
| AC-3 curve point: acfm at 21.1 kW | 95 | 21.1 | Data sheet, 105 psig |   |
| AC-3 curve point: acfm at 32.8 kW | 160 | 32.8 | Data sheet, 105 psig |   |
| AC-3 curve point: acfm at 45.6 kW | 230 | 45.6 | Data sheet, 105 psig |   |
| AC-3 curve point: acfm at 56.9 kW | 290 | 56.9 | Data sheet, 105 psig |   |
| AC-3 curve point: acfm at 70.3 kW | 360 | 70.3 | Data sheet, 105 psig |   |
| Dryer rated flow | 700 | scfm | Dryer submittal; heatless, fixed timer | Dryer\_scfm |
| Upsets and repairs |   |   |   |   |
| Item | Value | Unit | Source / remark | Name |
| Leak repair finished (31 of 34 tags) | 2026-04-11 15:00 | local | WO-25050: opened 11/13/25, lines down Saturday, done 3 pm, closed 4/11/26 | Leak\_fix |
| AC-1 controller failed | 2026-01-08 05:30 | local | Ticket 51188 ("about 5:30 am on the 8th") | Jan\_start |
| AC-1 back in service | 2026-01-09 13:50 | local | Ticket 51188 | Jan\_end |
| Rental R-114 total hours | 331.2 | h | Tickets 50803 out 4,418.3; 50861 in 4,749.5 | R114\_h |
| Rental R-114 loaded hours | 104.3 | h | Tickets 50803 out 2,960.1; 50861 in 3,064.4 | R114\_ld |
| Rental R-114 loaded / unloaded kW | 66 | kW | Ticket 50803, per its sheet | R114\_load\_kW |
| Rental R-114 unloaded kW | 19 | kW | Ticket 50803 | R114\_idle\_kW |
| Earlier figures |   |   |   |   |
| Item | Value | Unit | Source / remark | Name |
| Reggie Gordon: AC-1 | 786648 | kWh | E-mail 7/7/26: 8,760 h x 89.8 kW | RG1 |
| Reggie Gordon: AC-2 | 145206 | kWh | 2,689 h x 54 kW | RG2 |
| Reggie Gordon: AC-3 | 435087 | kWh | 6,189 h x 70.3 kW | RG3 |
| Phone figure (Helen Mills): average AC-1 amps | 80.6299 | A | Average of all 29,984 one-minute readings | HM\_A1 |
| Phone figure: average AC-2 amps | 8.0729 | A | Same | HM\_A2 |
| Phone figure: AC-3 kW total column | 15.1648 | kW | Average of the exported column, reversed leg subtracted | HM\_3 |
| Phone figure: power factor used for every condition | 0.87 |   | Field notes, 6/23. Right for a loaded machine; an unloaded one is 0.50 | HM\_PF |

**Sheet: Logger\_5min**

| Logger readings, one row per 5-minute interval of the AC-3 power logger, June 2-23, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns D-N are averages of the raw files (blue). Columns B, C and O onward are live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval start (local) | Mode | Shift started | AC-1/2 minutes logged | AC-1 amps, avg | AC-1 minutes past the 10-min timer | AC-1 amps in those minutes | AC-2 minutes on | AC-2 amps while on | AC-3 kW leg A | AC-3 kW leg B (clamp reversed) | AC-3 kW leg C | Flow, scfm | Header, psig | Use (1/0) | AC-1 kW |
| 2026-06-02 11:35 | RUN2 | 2026-06-02 06:00 | 5 | 122.54 | 0 |   | 0 |   | 3.92 | -3.8 | 3.89 | 335.2 | 101.86 | 1 | 88.4504 |
| 2026-06-02 11:40 | RUN2 | 2026-06-02 06:00 | 5 | 122.58 | 0 |   | 0 |   | 0.74 | -0.72 | 0.73 | 327.2 | 102.32 | 1 | 88.491 |
| 2026-06-02 11:45 | RUN2 | 2026-06-02 06:00 | 5 | 121.68 | 0 |   | 0 |   | 0.12 | -0.12 | 0.12 | 325 | 101.1 | 1 | 87.5764 |
| 2026-06-02 11:50 | RUN2 | 2026-06-02 06:00 | 5 | 122.34 | 0 |   | 0 |   | 3.04 | -2.93 | 2.97 | 333.4 | 101.7 | 1 | 88.2471 |
| 2026-06-02 11:55 | RUN2 | 2026-06-02 06:00 | 5 | 121.94 | 0 |   | 0 |   | 3.35 | -3.25 | 3.34 | 347.4 | 101.22 | 1 | 87.8406 |
| 2026-06-02 12:00 | RUN2 | 2026-06-02 06:00 | 5 | 121.98 | 0 |   | 0 |   | 4.6 | -4.46 | 4.6 | 356 | 101.36 | 1 | 87.8813 |
| 2026-06-02 12:05 | RUN2 | 2026-06-02 06:00 | 5 | 122.22 | 0 |   | 0 |   | 0.82 | -0.79 | 0.81 | 309 | 102.36 | 1 | 88.1252 |
| 2026-06-02 12:10 | RUN2 | 2026-06-02 06:00 | 5 | 123.02 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 323.8 | 103.64 | 1 | 88.9381 |
| 2026-06-02 12:15 | RUN2 | 2026-06-02 06:00 | 5 | 123.2 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 313.2 | 104.58 | 1 | 89.121 |
| 2026-06-02 12:20 | RUN2 | 2026-06-02 06:00 | 5 | 123.24 | 0 |   | 0 |   | 0.12 | -0.12 | 0.12 | 322 | 104.24 | 1 | 89.1617 |
| 2026-06-02 12:25 | RUN2 | 2026-06-02 06:00 | 5 | 123.3 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 329.4 | 103.08 | 1 | 89.2227 |
| 2026-06-02 12:30 | RUN2 | 2026-06-02 06:00 | 5 | 123.06 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 312.8 | 102.92 | 1 | 88.9788 |
| 2026-06-02 12:35 | RUN2 | 2026-06-02 06:00 | 5 | 123.46 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 322.8 | 104.76 | 1 | 89.3852 |
| 2026-06-02 12:40 | RUN2 | 2026-06-02 06:00 | 5 | 123.08 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 312.2 | 103.64 | 1 | 88.9991 |
| 2026-06-02 12:45 | RUN2 | 2026-06-02 06:00 | 5 | 123.34 | 0 |   | 0 |   | 0.12 | -0.12 | 0.12 | 326.4 | 105.04 | 1 | 89.2633 |
| 2026-06-02 12:50 | RUN2 | 2026-06-02 06:00 | 5 | 121.96 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 332.4 | 101.6 | 1 | 87.861 |
| 2026-06-02 12:55 | RUN2 | 2026-06-02 06:00 | 5 | 121.82 | 0 |   | 0 |   | 0.12 | -0.12 | 0.12 | 323.2 | 100.84 | 1 | 87.7187 |
| 2026-06-02 13:00 | RUN2 | 2026-06-02 06:00 | 5 | 121.9 | 0 |   | 0 |   | 2.03 | -1.98 | 2.02 | 337.8 | 101.16 | 1 | 87.8 |
| 2026-06-02 13:05 | RUN2 | 2026-06-02 06:00 | 5 | 122.2 | 0 |   | 0 |   | 3.71 | -3.59 | 3.66 | 330.4 | 101.7 | 1 | 88.1049 |
| 2026-06-02 13:10 | RUN2 | 2026-06-02 06:00 | 5 | 122.86 | 0 |   | 0 |   | 1.75 | -1.7 | 1.74 | 328.6 | 103.3 | 1 | 88.7755 |
| 2026-06-02 13:15 | RUN2 | 2026-06-02 06:00 | 5 | 122.7 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 317.8 | 101.94 | 1 | 88.6129 |
| 2026-06-02 13:20 | RUN2 | 2026-06-02 06:00 | 5 | 122.32 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 330.2 | 102 | 1 | 88.2268 |
| 2026-06-02 13:25 | RUN2 | 2026-06-02 06:00 | 5 | 122.14 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 321.6 | 101.24 | 1 | 88.0439 |
| 2026-06-02 13:30 | RUN2 | 2026-06-02 06:00 | 5 | 121.82 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 326.4 | 100.46 | 1 | 87.7187 |
| 2026-06-02 13:35 | RUN2 | 2026-06-02 06:00 | 5 | 122.84 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 304.4 | 103.16 | 1 | 88.7552 |
| 2026-06-02 13:40 | RUN2 | 2026-06-02 06:00 | 5 | 123.48 | 0 |   | 0 |   | 0.12 | -0.11 | 0.12 | 327.2 | 103.94 | 1 | 89.4056 |
| 2026-06-02 13:45 | RUN2 | 2026-06-02 06:00 | 5 | 122.4 | 0 |   | 0 |   | 0.12 | -0.12 | 0.12 | 328.4 | 101.14 | 1 | 88.3081 |
| 2026-06-02 13:50 | RUN2 | 2026-06-02 06:00 | 5 | 122.44 | 0 |   | 0 |   | 3.12 | -3.02 | 3.12 | 338 | 101.44 | 1 | 88.3487 |
| 2026-06-02 13:55 | RUN2 | 2026-06-02 06:00 | 5 | 122.68 | 0 |   | 0 |   | 0.76 | -0.74 | 0.75 | 300.6 | 102.24 | 1 | 88.5926 |
| 2026-06-02 14:00 | RUN1 | 2026-06-02 14:00 | 5 | 65.32 | 0 |   | 0 |   | 18.53 | -18.08 | 18.58 | 187.4 | 100.18 | 1 | 30.3045 |
| 2026-06-02 14:05 | RUN1 | 2026-06-02 14:00 | 5 | 60 | 0 |   | 0 |   | 20.86 | -20.31 | 20.63 | 192 | 100.04 | 1 | 24.8984 |
| 2026-06-02 14:10 | RUN1 | 2026-06-02 14:00 | 5 | 60.14 | 4 | 60.125 | 0 |   | 22.19 | -21.5 | 21.95 | 211.8 | 99.98 | 1 | 25.0406 |
| 2026-06-02 14:15 | RUN1 | 2026-06-02 14:00 | 5 | 60.1 | 5 | 60.1 | 0 |   | 23.33 | -22.72 | 23.1 | 228 | 99.98 | 1 | 25 |
| 2026-06-02 14:20 | RUN1 | 2026-06-02 14:00 | 5 | 60.16 | 5 | 60.16 | 0 |   | 23.68 | -22.95 | 23.67 | 244.8 | 98.42 | 1 | 25.061 |
| 2026-06-02 14:25 | RUN1 | 2026-06-02 14:00 | 5 | 60.1 | 5 | 60.1 | 0 |   | 23.81 | -22.97 | 23.52 | 234 | 97.32 | 1 | 25 |
| 2026-06-02 14:30 | RUN1 | 2026-06-02 14:00 | 5 | 60.26 | 5 | 60.26 | 0 |   | 23.83 | -23 | 23.48 | 237.8 | 97.74 | 1 | 25.1626 |
| 2026-06-02 14:35 | RUN1 | 2026-06-02 14:00 | 5 | 60.2 | 5 | 60.2 | 0 |   | 23.8 | -23.07 | 23.43 | 238.6 | 96.9 | 1 | 25.1016 |
| 2026-06-02 14:40 | RUN1 | 2026-06-02 14:00 | 5 | 60.2 | 5 | 60.2 | 0 |   | 23.75 | -22.98 | 23.58 | 231.6 | 96.22 | 1 | 25.1016 |
| 2026-06-02 14:45 | RUN1 | 2026-06-02 14:00 | 5 | 60.18 | 5 | 60.18 | 0 |   | 23.72 | -23.01 | 23.57 | 232 | 98.5 | 1 | 25.0813 |
| 2026-06-02 14:50 | RUN1 | 2026-06-02 14:00 | 5 | 60.02 | 5 | 60.02 | 0 |   | 23.81 | -22.91 | 23.59 | 241.4 | 97.96 | 1 | 24.9187 |
| 2026-06-02 14:55 | RUN1 | 2026-06-02 14:00 | 5 | 60.12 | 5 | 60.12 | 0 |   | 23.73 | -23.08 | 23.5 | 236 | 96.58 | 1 | 25.0203 |
| 2026-06-02 15:00 | RUN1 | 2026-06-02 14:00 | 5 | 60.4 | 5 | 60.4 | 0 |   | 23.91 | -22.86 | 23.53 | 237 | 96.74 | 1 | 25.3049 |
| 2026-06-02 15:05 | RUN1 | 2026-06-02 14:00 | 5 | 76.24 | 3 | 60.033 | 0 |   | 19.21 | -18.62 | 19.11 | 248.6 | 97.46 | 1 | 41.4012 |
| 2026-06-02 15:10 | RUN1 | 2026-06-02 14:00 | 5 | 65.68 | 0 |   | 0 |   | 21.99 | -21.19 | 21.73 | 250.4 | 96.94 | 1 | 30.6703 |
| 2026-06-02 15:15 | RUN1 | 2026-06-02 14:00 | 5 | 79.24 | 0 |   | 0 |   | 18.14 | -17.47 | 17.87 | 245.6 | 98.62 | 1 | 44.4497 |
| 2026-06-02 15:20 | RUN1 | 2026-06-02 14:00 | 5 | 60.06 | 0 |   | 0 |   | 23.85 | -23 | 23.45 | 242.8 | 96.14 | 1 | 24.9594 |
| 2026-06-02 15:25 | RUN1 | 2026-06-02 14:00 | 5 | 82.42 | 0 |   | 0 |   | 17.15 | -16.55 | 17.04 | 251.8 | 98.62 | 1 | 47.6812 |
| 2026-06-02 15:30 | RUN1 | 2026-06-02 14:00 | 5 | 80.24 | 0 |   | 0 |   | 17.78 | -17.24 | 17.67 | 249.8 | 98.18 | 1 | 45.4659 |
| 2026-06-02 15:35 | RUN1 | 2026-06-02 14:00 | 5 | 60.24 | 0 |   | 0 |   | 23.7 | -23.24 | 23.36 | 238.4 | 98 | 1 | 25.1423 |
| 2026-06-02 15:40 | RUN1 | 2026-06-02 14:00 | 5 | 60.02 | 0 |   | 0 |   | 23.6 | -23.05 | 23.66 | 236.6 | 97.68 | 1 | 24.9187 |
| 2026-06-02 15:45 | RUN1 | 2026-06-02 14:00 | 5 | 60.34 | 5 | 60.34 | 0 |   | 23.65 | -23.18 | 23.48 | 231.2 | 97.8 | 1 | 25.2439 |
| 2026-06-02 15:50 | RUN1 | 2026-06-02 14:00 | 5 | 60.18 | 5 | 60.18 | 0 |   | 23.76 | -22.91 | 23.64 | 240 | 98.28 | 1 | 25.0813 |
| 2026-06-02 15:55 | RUN1 | 2026-06-02 14:00 | 5 | 60.14 | 5 | 60.14 | 0 |   | 23.81 | -22.97 | 23.53 | 242.2 | 96.82 | 1 | 25.0406 |
| 2026-06-02 16:00 | RUN1 | 2026-06-02 14:00 | 5 | 60.2 | 5 | 60.2 | 0 |   | 23.78 | -23 | 23.53 | 232.8 | 97.4 | 1 | 25.1016 |
| 2026-06-02 16:05 | RUN1 | 2026-06-02 14:00 | 5 | 60.1 | 5 | 60.1 | 0 |   | 23.85 | -22.9 | 23.56 | 231.6 | 98.9 | 1 | 25 |
| 2026-06-02 16:10 | RUN1 | 2026-06-02 14:00 | 5 | 60.14 | 5 | 60.14 | 0 |   | 23.71 | -23.02 | 23.57 | 235.2 | 99.12 | 1 | 25.0406 |
| 2026-06-02 16:15 | RUN1 | 2026-06-02 14:00 | 5 | 60.04 | 5 | 60.04 | 0 |   | 23.83 | -23.01 | 23.48 | 237 | 99.28 | 1 | 24.939 |

… (5,968 more rows and more columns in the original file)

**Sheet: Shift\_log**

| Shift production report, as pulled 7/7/26, with the operating mode added |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A-K are copied unchanged from the shift report. Columns L-S are live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | OFF | SAN |
| Prod date | Day | Shift | Status | W1 | W2 | W3 | Wrapped lbs | Kettle lbs | Lead | Remarks | Mode | Shift starts | In Ref. Year | Hrs before: OFF | SAN |
| 2025-07-01 | Tue | 3rd | SAN |   |   |   |   |   | OV |   | SAN | 2025-06-30 22:00 | 1 | 0 | 0 |
| 2025-07-01 | Tue | 1st | RUN | X | X |   | 9060 | 10950 | MG |   | RUN2 | 2025-07-01 06:00 | 1 | 0 | 8 |
| 2025-07-01 | Tue | 2nd | RUN | X |   |   | 4080 | 12200 | KP |   | RUN1 | 2025-07-01 14:00 | 1 | 0 | 8 |
| 2025-07-02 | Wed | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-01 22:00 | 1 | 0 | 8 |
| 2025-07-02 | Wed | 1st | RUN | X |   |   | 5800 | 19250 | MG |   | RUN1 | 2025-07-02 06:00 | 1 | 0 | 16 |
| 2025-07-02 | Wed | 2nd | RUN | X |   |   | 5850 | 11500 | KP |   | RUN1 | 2025-07-02 14:00 | 1 | 0 | 16 |
| 2025-07-03 | Thu | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-02 22:00 | 1 | 0 | 16 |
| 2025-07-03 | Thu | 1st | RUN | X | X |   | 11630 | 16500 | MG |   | RUN2 | 2025-07-03 06:00 | 1 | 0 | 24 |
| 2025-07-03 | Thu | 2nd | RUN | X |   |   | 5270 | 5500 | JL | QA hold 1 pallet | RUN1 | 2025-07-03 14:00 | 1 | 0 | 24 |
| 2025-07-04 | Fri | 3rd | OFF |   |   |   |   |   |   | PLANT HOLIDAY | OFF | 2025-07-03 22:00 | 1 | 0 | 24 |
| 2025-07-04 | Fri | 1st | OFF |   |   |   |   |   |   | PLANT HOLIDAY | OFF | 2025-07-04 06:00 | 1 | 8 | 24 |
| 2025-07-04 | Fri | 2nd | OFF |   |   |   |   |   |   | PLANT HOLIDAY | OFF | 2025-07-04 14:00 | 1 | 16 | 24 |
| 2025-07-05 | Sat | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-04 22:00 | 1 | 24 | 24 |
| 2025-07-05 | Sat | 1st | OFF |   |   |   |   |   |   |   | OFF | 2025-07-05 06:00 | 1 | 24 | 32 |
| 2025-07-05 | Sat | 2nd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-05 14:00 | 1 | 32 | 32 |
| 2025-07-06 | Sun | 3rd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-05 22:00 | 1 | 40 | 32 |
| 2025-07-06 | Sun | 1st | OFF |   |   |   |   |   |   |   | OFF | 2025-07-06 06:00 | 1 | 48 | 32 |
| 2025-07-06 | Sun | 2nd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-06 14:00 | 1 | 56 | 32 |
| 2025-07-07 | Mon | 3rd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-06 22:00 | 1 | 64 | 32 |
| 2025-07-07 | Mon | 1st | RUN | X | X | X | 15120 | 23850 | RB | metal detector recal | RUN3 | 2025-07-07 06:00 | 1 | 72 | 32 |
| 2025-07-07 | Mon | 2nd | RUN |   | X |   | 5870 | 10350 | KP |   | RUN1 | 2025-07-07 14:00 | 1 | 72 | 32 |
| 2025-07-08 | Tue | 3rd | SAN |   |   |   |   |   | OV |   | SAN | 2025-07-07 22:00 | 1 | 72 | 32 |
| 2025-07-08 | Tue | 1st | RUN |   | X |   | 4910 | 22650 | MG |   | RUN1 | 2025-07-08 06:00 | 1 | 72 | 40 |
| 2025-07-08 | Tue | 2nd | RUN | X | X |   | 8010 | 10550 | JL |   | RUN2 | 2025-07-08 14:00 | 1 | 72 | 40 |
| 2025-07-09 | Wed | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-08 22:00 | 1 | 72 | 40 |
| 2025-07-09 | Wed | 1st | RUN | X | X |   | 8900 | 10900 | RB | cust. trial | RUN2 | 2025-07-09 06:00 | 1 | 72 | 48 |
| 2025-07-09 | Wed | 2nd | RUN | X |   |   | 5550 | 20200 | JL |   | RUN1 | 2025-07-09 14:00 | 1 | 72 | 48 |
| 2025-07-10 | Thu | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-09 22:00 | 1 | 72 | 48 |
| 2025-07-10 | Thu | 1st | RUN | X | X |   | 9250 | 19000 | RB |   | RUN2 | 2025-07-10 06:00 | 1 | 72 | 56 |
| 2025-07-10 | Thu | 2nd | RUN | X | X |   | 12270 | 21950 | JL | cust. trial | RUN2 | 2025-07-10 14:00 | 1 | 72 | 56 |
| 2025-07-11 | Fri | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-10 22:00 | 1 | 72 | 56 |
| 2025-07-11 | Fri | 1st | RUN | X | X | X | 16540 | 25550 | MG | QA hold 1 pallet | RUN3 | 2025-07-11 06:00 | 1 | 72 | 64 |
| 2025-07-11 | Fri | 2nd | RUN | X | X |   | 11310 | 18950 | KP | cust. trial | RUN2 | 2025-07-11 14:00 | 1 | 72 | 64 |
| 2025-07-12 | Sat | 3rd | SAN |   |   |   |   |   | OV |   | SAN | 2025-07-11 22:00 | 1 | 72 | 64 |
| 2025-07-12 | Sat | 1st | OFF |   |   |   |   |   |   |   | OFF | 2025-07-12 06:00 | 1 | 72 | 72 |
| 2025-07-12 | Sat | 2nd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-12 14:00 | 1 | 80 | 72 |
| 2025-07-13 | Sun | 3rd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-12 22:00 | 1 | 88 | 72 |
| 2025-07-13 | Sun | 1st | OFF |   |   |   |   |   |   |   | OFF | 2025-07-13 06:00 | 1 | 96 | 72 |
| 2025-07-13 | Sun | 2nd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-13 14:00 | 1 | 104 | 72 |
| 2025-07-14 | Mon | 3rd | OFF |   |   |   |   |   |   |   | OFF | 2025-07-13 22:00 | 1 | 112 | 72 |
| 2025-07-14 | Mon | 1st | RUN | X | X |   | 9910 | 22750 | MG |   | RUN2 | 2025-07-14 06:00 | 1 | 120 | 72 |
| 2025-07-14 | Mon | 2nd | RUN | X |   |   | 5790 | 12000 | KP |   | RUN1 | 2025-07-14 14:00 | 1 | 120 | 72 |
| 2025-07-15 | Tue | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-14 22:00 | 1 | 120 | 72 |
| 2025-07-15 | Tue | 1st | RUN | X | X |   | 10080 | 22400 | MG |   | RUN2 | 2025-07-15 06:00 | 1 | 120 | 80 |
| 2025-07-15 | Tue | 2nd | RUN |   | X |   | 4860 | 5050 | JL |   | RUN1 | 2025-07-15 14:00 | 1 | 120 | 80 |
| 2025-07-16 | Wed | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-15 22:00 | 1 | 120 | 80 |
| 2025-07-16 | Wed | 1st | RUN | X | X |   | 11470 | 18300 | MG |   | RUN2 | 2025-07-16 06:00 | 1 | 120 | 88 |
| 2025-07-16 | Wed | 2nd | RUN | X |   |   | 5170 | 9400 | KP | short 2 ppl | RUN1 | 2025-07-16 14:00 | 1 | 120 | 88 |
| 2025-07-17 | Thu | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-16 22:00 | 1 | 120 | 88 |
| 2025-07-17 | Thu | 1st | RUN | X |   |   | 5050 | 5350 | RB |   | RUN1 | 2025-07-17 06:00 | 1 | 120 | 96 |
| 2025-07-17 | Thu | 2nd | RUN | X |   |   | 4570 | 14150 | KP | late start, sugar truck | RUN1 | 2025-07-17 14:00 | 1 | 120 | 96 |
| 2025-07-18 | Fri | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 2025-07-17 22:00 | 1 | 120 | 96 |
| 2025-07-18 | Fri | 1st | RUN | X | X | X | 14590 | 29350 | RB |   | RUN3 | 2025-07-18 06:00 | 1 | 120 | 104 |
| 2025-07-18 | Fri | 2nd | RUN | X | X |   | 9910 | 20100 | JL |   | RUN2 | 2025-07-18 14:00 | 1 | 120 | 104 |
| 2025-07-19 | Sat | 3rd | SAN |   |   |   |   |   | OV |   | SAN | 2025-07-18 22:00 | 1 | 120 | 104 |
| 2025-07-19 | Sat | 1st | OFF |   |   |   |   |   |   |   | OFF | 2025-07-19 06:00 | 1 | 120 | 112 |

… (1,042 more rows and more columns in the original file)

**Sheet: Modes**

| Average power and air in each operating mode |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live averages of the usable intervals on Logger\_5min. The drain-valve days and the battery gap are left out (Use = 0). |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating mode | Code | Usable hours logged | AC-1 kW | AC-2 kW | AC-3 kW | Total kW as found in June | AC-1 idle kW the timer removes | Total kW, existing condition | Delivered air, scfm | Header, psig | AC-1 running, h per shift | kWh per shift as found |
| Off (nobody in production) | OFF | 160 | 25.0417 | 0 | 48.9794 | 74.0212 | 25.0088 | 49.0123 | 128.921 | 99.9977 | 0.0092 | 592.169 |
| Sanitation crew only | SAN | 88 | 33.1201 | 0 | 61.0415 | 94.1616 | 11.6217 | 82.54 | 232.115 | 98.4524 | 4.2864 | 753.293 |
| One wrap line | RUN1 | 70.3333 | 30.8413 | 0.3055 | 64.0844 | 95.2312 | 14.2026 | 81.0286 | 236.153 | 98.4845 | 3.4616 | 761.849 |
| Two wrap lines | RUN2 | 70.5833 | 82.2457 | 0.3397 | 14.8171 | 97.4026 | 1.1945 | 96.208 | 330.207 | 101.611 | 7.6184 | 779.22 |
| Three wrap lines | RUN3 | 40 | 48.6632 | 48.175 | 42.7613 | 139.6 | 14.3371 | 125.262 | 413.404 | 100.372 | 3.42 | 1116.8 |
| "Existing condition" is the June record with AC-1 stopped once it has idled for 10 minutes, which is how it has run since July 1, 2026. "As found" is how it ran all through the Reference Year. |   |   |   |   |   |   |   |   |   |   |   |   |
| Column L is a check anyone can make: between two service tickets, AC-1 total hours should grow by about this much per shift, not by 8. |   |   |   |   |   |   |   |   |   |   |   |   |
| Baseline Demand (C-5): highest 30-minute average, all compressors, drain-valve days excluded |   |   |   |   |   |   |   |   |   |   |   |   |
| Existing condition | 142.046 | kW | 2026-06-05 06:50 | start of the last 5-minute interval in that half hour |   |   |   |   |   |   |   |   |
| As found, before the timer | 148.479 | kW | 2026-06-22 11:10 |   |   |   |   |   |   |   |   |   |
| AC-2 average kW while running | 48.8362 | kW | all minutes it ran in the three weeks; used with its hour meter on Tickets |   |   |   |   |   |   |   |   |   |
| Shift by shift (drives the sampling part of the uncertainty) |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift started | Mode | Usable hours | Total kW as found | Total kW, existing condition | Delivered scfm | AC-1 kW, existing condition |   |   |   |   |   |   |
| 2026-06-06 06:00 | OFF | 8 | 74.0121 | 48.9831 | 128.96 | 0 |   |   |   |   |   |   |
| 2026-06-06 14:00 | OFF | 8 | 74.0215 | 48.9929 | 129.058 | 0 |   |   |   |   |   |   |
| 2026-06-06 22:00 | OFF | 8 | 74.0235 | 48.9844 | 128.91 | 0 |   |   |   |   |   |   |
| 2026-06-07 06:00 | OFF | 8 | 74.0076 | 48.9775 | 128.954 | 0 |   |   |   |   |   |   |
| 2026-06-07 14:00 | OFF | 8 | 74.0277 | 48.986 | 128.902 | 0 |   |   |   |   |   |   |
| 2026-06-07 22:00 | OFF | 8 | 74.0295 | 48.984 | 128.869 | 0 |   |   |   |   |   |   |
| 2026-06-13 14:00 | OFF | 8 | 74.0709 | 49.5848 | 129.165 | 0.6578 |   |   |   |   |   |   |
| 2026-06-13 22:00 | OFF | 8 | 74.0284 | 48.9867 | 128.819 | 0 |   |   |   |   |   |   |
| 2026-06-14 06:00 | OFF | 8 | 74.016 | 48.9728 | 128.771 | 0 |   |   |   |   |   |   |
| 2026-06-14 14:00 | OFF | 8 | 74.0112 | 48.9723 | 128.856 | 0 |   |   |   |   |   |   |
| 2026-06-14 22:00 | OFF | 8 | 74.0008 | 48.9726 | 128.84 | 0 |   |   |   |   |   |   |
| 2026-06-18 22:00 | OFF | 8 | 74.0447 | 48.9879 | 128.771 | 0 |   |   |   |   |   |   |
| 2026-06-19 06:00 | OFF | 8 | 74.0088 | 48.9843 | 128.965 | 0 |   |   |   |   |   |   |
| 2026-06-19 14:00 | OFF | 8 | 73.9922 | 48.9688 | 128.812 | 0 |   |   |   |   |   |   |
| 2026-06-20 06:00 | OFF | 8 | 74.0255 | 48.9821 | 128.963 | 0 |   |   |   |   |   |   |
| 2026-06-20 14:00 | OFF | 8 | 74.0281 | 48.9959 | 129.185 | 0 |   |   |   |   |   |   |
| 2026-06-20 22:00 | OFF | 8 | 73.9999 | 48.9794 | 128.827 | 0 |   |   |   |   |   |   |
| 2026-06-21 06:00 | OFF | 8 | 74.0243 | 48.9775 | 128.835 | 0 |   |   |   |   |   |   |
| 2026-06-21 14:00 | OFF | 8 | 74.0207 | 48.9805 | 128.921 | 0 |   |   |   |   |   |   |
| 2026-06-21 22:00 | OFF | 8 | 74.0296 | 48.9932 | 129.029 | 0 |   |   |   |   |   |   |
| 2026-06-02 22:00 | SAN | 8 | 94.5721 | 84.187 | 234.625 | 24.8872 |   |   |   |   |   |   |
| 2026-06-03 22:00 | SAN | 8 | 94.4917 | 85.1045 | 234.006 | 25.5874 |   |   |   |   |   |   |
| 2026-06-04 22:00 | SAN | 8 | 95.0711 | 88.2337 | 238.421 | 31.8551 |   |   |   |   |   |   |
| 2026-06-05 22:00 | SAN | 8 | 93.99 | 81.2662 | 230.881 | 18.7796 |   |   |   |   |   |   |
| 2026-06-08 22:00 | SAN | 8 | 94.0158 | 83.409 | 231.496 | 21.9837 |   |   |   |   |   |   |
| 2026-06-12 22:00 | SAN | 8 | 92.798 | 71.7352 | 223.342 | 5.5444 |   |   |   |   |   |   |
| 2026-06-15 22:00 | SAN | 8 | 94.7579 | 85.879 | 235.681 | 26.7319 |   |   |   |   |   |   |
| 2026-06-16 22:00 | SAN | 8 | 93.7013 | 80.401 | 229.023 | 17.6689 |   |   |   |   |   |   |
| 2026-06-17 22:00 | SAN | 8 | 93.7321 | 79.9216 | 229.108 | 17.1521 |   |   |   |   |   |   |
| 2026-06-19 22:00 | SAN | 8 | 94.2766 | 84.0602 | 233.242 | 23.7076 |   |   |   |   |   |   |
| 2026-06-22 22:00 | SAN | 8 | 94.3712 | 83.7422 | 233.446 | 22.5851 |   |   |   |   |   |   |
| 2026-06-02 14:00 | RUN1 | 8 | 94.6165 | 75.7881 | 232.456 | 8.7233 |   |   |   |   |   |   |
| 2026-06-03 14:00 | RUN1 | 8 | 96.3768 | 90.0029 | 244.846 | 31.1686 |   |   |   |   |   |   |
| 2026-06-04 14:00 | RUN1 | 8 | 95.3101 | 80.0806 | 236.654 | 15.2105 |   |   |   |   |   |   |
| 2026-06-08 14:00 | RUN1 | 8 | 94.0573 | 72.8086 | 228.892 | 5.2313 |   |   |   |   |   |   |
| 2026-06-12 14:00 | RUN1 | 8 | 95.4248 | 84.492 | 237.86 | 21.0346 |   |   |   |   |   |   |
| 2026-06-15 14:00 | RUN1 | 8 | 95.453 | 84.239 | 238.071 | 21.1311 |   |   |   |   |   |   |
| 2026-06-16 14:00 | RUN1 | 6.3333 | 94.624 | 79.0752 | 233.155 | 13.4876 |   |   |   |   |   |   |
| 2026-06-18 14:00 | RUN1 | 8 | 95.8636 | 83.4621 | 238.694 | 19.9603 |   |   |   |   |   |   |
| 2026-06-22 14:00 | RUN1 | 8 | 95.2281 | 78.902 | 234.125 | 13.1446 |   |   |   |   |   |   |
| 2026-06-02 06:00 | RUN2 | 2.4167 | 91.5433 | 91.5433 | 325.614 | 88.4812 |   |   |   |   |   |   |
| 2026-06-03 06:00 | RUN2 | 8 | 95.2621 | 93.5902 | 315.502 | 78.6991 |   |   |   |   |   |   |
| 2026-06-05 14:00 | RUN2 | 8 | 97.437 | 97.1249 | 330.073 | 82.4496 |   |   |   |   |   |   |
| 2026-06-08 06:00 | RUN2 | 8 | 97.9935 | 96.636 | 330.312 | 80.9673 |   |   |   |   |   |   |

… (13 more rows in the original file)

**Sheet: Baseline**

| Baseline Energy: shifts in the Reference Year x kWh per shift |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| C-3 and C-7. This is the calculation that goes in the exhibit. |   |   |   |   |   |   |   |   |
| Operating mode | Code | Average kW, existing condition | kWh per shift (rounded, goes in the exhibit) | Shifts in Reference Year | Baseline kWh | Share of kWh | As found: kWh | Timer removes: kWh |
| Off (nobody in production) | OFF | 49.0123 | 392 | 318 | 124656 | 0.1619 | 188310 | 63653.8 |
| Sanitation crew only | SAN | 82.54 | 660 | 177 | 116820 | 0.1517 | 133333 | 16512.9 |
| One wrap line | RUN1 | 81.0286 | 648 | 90 | 58320 | 0.0757 | 68566.4 | 10246.4 |
| Two wrap lines | RUN2 | 96.208 | 770 | 176 | 135520 | 0.176 | 137143 | 1622.8 |
| Three wrap lines | RUN3 | 125.262 | 1002 | 334 | 334668 | 0.4346 | 373010 | 38341.8 |
| Reference Year |   |   |   | 1095 | 769984 | 1 | 900362 | 130378 |
| BASELINE ENERGY (nearest 1,000 kWh) |   |   |   |   | 770000 | kWh per year |   |   |
| Check: shifts in the year |   |   |   | OK, 1,095 |   |   |   |   |
| Month by month (shifts from the report x the factors above) |   |   |   |   |   |   |   |   |
| Month | OFF | SAN | RUN1 | RUN2 | RUN3 | Shifts | Baseline kWh | Shifts = 3 x days? |
| 2025-07-01 | 27 | 19 | 16 | 18 | 13 | 93 | 60378 | OK |
| 2025-08-01 | 19 | 5 | 0 | 10 | 59 | 93 | 77566 | OK |
| 2025-09-01 | 19 | 4 | 0 | 13 | 54 | 90 | 74206 | OK |
| 2025-10-01 | 16 | 4 | 0 | 7 | 66 | 93 | 80434 | OK |
| 2025-11-01 | 27 | 5 | 0 | 8 | 50 | 90 | 70144 | OK |
| 2025-12-01 | 43 | 16 | 5 | 21 | 8 | 93 | 54842 | OK |
| 2026-01-01 | 34 | 20 | 10 | 15 | 14 | 93 | 58586 | OK |
| 2026-02-01 | 22 | 20 | 2 | 10 | 30 | 84 | 60880 | OK |
| 2026-03-01 | 26 | 21 | 5 | 11 | 30 | 93 | 65822 | OK |
| 2026-04-01 | 27 | 21 | 20 | 20 | 2 | 90 | 54808 | OK |
| 2026-05-01 | 31 | 22 | 18 | 22 | 0 | 93 | 55276 | OK |
| 2026-06-01 | 27 | 20 | 14 | 21 | 8 | 90 | 57042 | OK |
| Total | 318 | 177 | 90 | 176 | 334 | 1095 | 769984 |   |
| The formula, for any month:  Baseline kWh = the sum over the five modes of (shifts in that mode) x (kWh per shift). Monthly\_update does this from the pasted shift report. |   |   |   |   |   |   |   |   |
| Pounds are not used. Kettle pounds include bulk and contract base that never reaches a wrap line, and the compressors follow how many lines are running, not how full they are. |   |   |   |   |   |   |   |   |

**Sheet: Tickets**

| What the System actually used: Tri-Rail hour meters and the AC-3 kWh display |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings from the service tickets (blue). Used for the actual Reference Year kWh and as the check independent of the temporary loggers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Read | AC-1 total h | AC-1 loaded h | AC-2 run h | AC-3 run h | AC-3 kWh display |   | AC-3 display to true input kWh |   |   |   |   |   |   |   |
| 50218 | 2025-07-01 08:10 | 58222.2 | 45385.2 | 71830.4 | 21070.4 | 1184369 |   | 22009.1 | kWh at the input by power logger, 6/2 11:35 to 6/23 09:40 |   |   |   |   |   |   |
| 50391 | 2025-07-30 13:20 | 58923.3 | 45842.1 | 71916.9 | 21526.2 | 1205125 |   | 20254 | kWh counted by the display, 6/2 10:55 to 6/23 09:50 (field notes) |   |   |   |   |   |   |
| 50544 | 2025-08-27 09:45 | 59591.8 | 46347.3 | 72342.4 | 22017 | 1222571 |   | 1.0867 | factor. The display counts at the inverter output, so it misses drive losses and the fan |   |   |   |   |   |   |
| 50702 | 2025-09-24 10:30 | 60264.5 | 46841.2 | 72747.8 | 22513 | 1240740 |   |   |   |   |   |   |   |   |   |
| 50799 | 2025-10-13 08:05 | 60718.1 | 47176.9 | 73017.2 | 22853.6 | 1252975 |   | AC-1 loaded share of production hours, before the leak repair |   |   |   |   |   |   |   |
| 50861 | 2025-10-27 11:00 | 61057 | 47433.9 | 73250.3 | 22853.6 | 1252975 |   | 0.9336 | loaded hours / hours that were not OFF, nine ordinary intervals; fills in the hours lost with the old controller (12/16 - 1/8) |   |   |   |   |   |   |
| 50977 | 2025-11-19 14:15 | 61612.3 | 47863.9 | 73625.3 | 23260.3 | 1267053 |   |   |   |   |   |   |   |   |   |
| 51120 | 2025-12-16 09:30 | 62255.5 | 48256.6 | 73800.7 | 23738.9 | 1288074 |   |   |   |   |   |   |   |   |   |
| 51188 | 2026-01-09 13:50 | 0 | 0 | 73849 | 24228.4 | 1314473 |   |   |   |   |   |   |   |   |   |
| 51246 | 2026-01-28 10:10 | 452.3 | 281.4 | 73920.9 | 24538.4 | 1328636 |   |   |   |   |   |   |   |   |   |
| 51390 | 2026-02-25 13:40 | 1127.8 | 732.7 | 74183.8 | 24997.8 | 1348275 |   |   |   |   |   |   |   |   |   |
| 51533 | 2026-03-25 09:15 | 1795.4 | 1196.3 | 74399.9 | 25444.5 | 1366959 |   |   |   |   |   |   |   |   |   |
| 51702 | 2026-04-28 10:50 | 2613 | 1561.2 | 74455.7 | 26040.5 | 1396833 |   |   |   |   |   |   |   |   |   |
| 51848 | 2026-05-27 14:30 | 3312.7 | 1753.9 | 74455.7 | 26594.3 | 1426496 |   |   |   |   |   |   |   |   |   |
| 51927 | 2026-06-09 10:40 | 3620.8 | 1829.1 | 74479.5 | 26842.1 | 1439870 |   |   |   |   |   |   |   |   |   |
| Field notes | 2026-06-23 09:50 | 3956 | 1948.7 | 74519.8 | 27112.9 | 1452885 |   |   |   |   |   |   |   |   |   |
| 52066 | 2026-07-01 08:30 | 4146.7 | 2011.4 | 74519.8 | 27259.6 | 1460663 |   |   |   |   |   |   |   |   |   |
| Interval by interval |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval | From | To | Hours | AC-1 total h | AC-1 loaded h | AC-2 h | AC-3 h | AC-3 display kWh | Rental kWh | AC-1 kWh | AC-2 kWh | AC-3 kWh | Actual kWh | h OFF | h SAN |
| 1 | 2025-07-01 08:10 | 2025-07-30 13:20 | 701.167 | 701.1 | 456.9 | 86.5 | 455.8 | 20756 | 0 | 46220.8 | 4224.34 | 22554.6 | 72999.8 | 216 | 144 |
| 2 | 2025-07-30 13:20 | 2025-08-27 09:45 | 668.417 | 668.5 | 505.2 | 425.5 | 490.8 | 17446 | 0 | 48439.1 | 20779.8 | 18957.8 | 88176.7 | 128 | 32 |
| 3 | 2025-08-27 09:45 | 2025-09-24 10:30 | 672.75 | 672.7 | 493.9 | 405.4 | 496 | 18169 | 0 | 47834.4 | 19798.2 | 19743.5 | 87376.1 | 144 | 32 |
| 4 | 2025-09-24 10:30 | 2025-10-13 08:05 | 453.583 | 453.6 | 335.7 | 269.4 | 340.6 | 12235 | 0 | 32422 | 13156.5 | 13295.2 | 58873.7 | 96 | 24 |
| 5 | 2025-10-13 08:05 | 2025-10-27 11:00 | 338.917 | 338.9 | 257 | 233.1 | 0 | 0 | 11194.9 | 24612.1 | 11383.7 | 0 | 47190.7 | 64 | 16 |
| 6 | 2025-10-27 11:00 | 2025-11-19 14:15 | 555.25 | 555.3 | 430 | 375 | 406.7 | 14078 | 0 | 40886.5 | 18313.6 | 15297.9 | 74498 | 96 | 24 |
| 7 | 2025-11-19 14:15 | 2025-12-16 09:30 | 643.25 | 643.2 | 392.7 | 175.4 | 478.6 | 21021 | 0 | 40741.6 | 8565.88 | 22842.6 | 72150 | 224 | 104 |
| 8 | 2025-12-16 09:30 | 2026-01-09 13:50 | 580.333 | 548 | 190.449 | 48.3 | 489.5 | 26399 | 0 | 25660.2 | 2358.79 | 28686.6 | 56705.7 | 344 | 72 |
| 9 | 2026-01-09 13:50 | 2026-01-28 10:10 | 452.333 | 452.3 | 281.4 | 71.9 | 310 | 14163 | 0 | 28979.4 | 3511.33 | 15390.3 | 47881.1 | 152 | 104 |
| 10 | 2026-01-28 10:10 | 2026-02-25 13:40 | 675.5 | 675.5 | 451.3 | 262.9 | 459.4 | 19639 | 0 | 45229.1 | 12839 | 21340.8 | 79409 | 184 | 160 |
| 11 | 2026-02-25 13:40 | 2026-03-25 09:15 | 667.583 | 667.6 | 463.6 | 216.1 | 446.7 | 18684 | 0 | 45804.1 | 10553.5 | 20303.1 | 76660.7 | 168 | 160 |
| 12 | 2026-03-25 09:15 | 2026-04-28 10:50 | 817.583 | 817.6 | 364.9 | 55.8 | 596 | 29874 | 0 | 43355.7 | 2725.06 | 32462.8 | 78543.6 | 264 | 184 |
| 13 | 2026-04-28 10:50 | 2026-05-27 14:30 | 699.667 | 699.7 | 192.7 | 0 | 553.8 | 29663 | 0 | 29594.1 | 0 | 32233.5 | 61827.5 | 208 | 168 |
| 14 | 2026-05-27 14:30 | 2026-06-09 10:40 | 308.167 | 308.1 | 75.2 | 23.8 | 247.8 | 13374 | 0 | 12425.1 | 1162.3 | 14532.9 | 28120.3 | 96 | 72 |
| 15 | 2026-06-09 10:40 | 2026-06-23 09:50 | 335.167 | 335.2 | 119.6 | 40.3 | 270.8 | 13015 | 0 | 15890.9 | 1968.1 | 14142.8 | 32001.8 | 112 | 72 |
| 16 | 2026-06-23 09:50 | 2026-07-01 08:30 | 190.667 | 190.7 | 62.7 | 0 | 146.7 | 7778 | 0 | 8705.06 | 0 | 8452.01 | 17157.1 | 48 | 48 |
| Reference Year |   |   | 8760.33 | 8728 | 5073.25 | 2689.4 | 6189.2 | 276294 | 11194.9 | 536800 | 131340 | 300237 | 979572 | 2544 | 1416 |
| Hours by mode in other windows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AC-1 down, January | 2026-01-08 05:30 | 2026-01-09 13:50 | 32.3333 |   |   |   |   |   |   |   |   |   |   | 0 | 8.5 |
| Before the leak repair | 2025-07-01 08:10 | 2026-04-11 15:00 | 6822.83 |   |   |   |   |   |   |   |   |   |   | 1945 | 968 |
| Drain stuck open | 2026-06-09 10:40 | 2026-06-12 09:20 | 70.6667 |   |   |   |   |   |   |   |   |   |   | 0 | 24 |
| Whole logger period | 2026-06-02 11:35 | 2026-06-23 09:40 | 502.083 |   |   |   |   |   |   |   |   |   |   | 160 | 112 |
| Interval 5 includes the AC-3 drive failure and rental R-114. Interval 8 includes the AC-1 controller failure; its loaded hours died with the old board and are estimated (cell I10 x production hours). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval 12 spans the leak repair. Interval 15 is mostly the stuck drain. The 5/27-6/9 interval is clean and overlaps the first week of the loggers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The sixteen intervals run 7/1/25 8:10 am to 7/1/26 8:30 am: 8,760.3 hours against 8,760 in the Reference Year. No correction made. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AC-2 run hours match the three-line shifts almost to the hour all year (last column), except January, when it carried the plant. That is the evidence that "hand start with three lines" is the normal manner of operation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Bridge**

| From what the System used to the Baseline, and from each of the two earlier figures |   |   |   |   |
|---|---|---|---|---|
| C-4. Each repair, setting change and upset is shown on its own line. |   |   |   |   |
| 1. From actual use to the Baseline (C-4) | kWh | Running total | Basis |   |
| Actual use, 7/1/25 - 6/30/26 (three compressors and rental R-114) | 979572 | 979572 | Tickets: hour meters and AC-3 display, priced at measured kW. No single meter exists for the year, so this is calculated, not read. |   |
| Leaks fixed 4/11/26 (31 of 34 tags). A repair: counts as existing condition | -77285.2 | 902287 | Extra kW seen in the nine ordinary ticket intervals before the repair, x the hours before it |   |
| October: AC-3 drive failure 10/13-10/27, rental in. A breakdown: taken out | -1652.35 | 900634 | Actual for the interval less what the intervals on either side say it would have been |   |
| January: AC-1 controller failure 1/8-1/9. A breakdown: taken out | -381.388 | 900253 | AC-2 at its usual kW and AC-3 flat out for 32 hours, less normal operation. Small, and an upper estimate |   |
| June: wet tank drain stuck open 6/9-6/12. Abnormal, corrected: taken out | -792.226 | 899461 | Loggers: each mode during the fault against the same mode without it (lines below) |   |
| Not explained | 901.091 | 900362 | What is left between the ticket record and the logger-based model. Shown, not spread |   |
| Reference Year schedule, System as it ran in June 2026 | 900362 | 900362 | Baseline sheet, as-found column |   |
| AC-1 auto stop turned on 7/1/26. A change of setting: counts as existing condition | -130378 | 769984 | AC-1 used to idle at 25 kW around the clock. It now stops after 10 minutes idle. Timer applied to the June amp record |   |
| BASELINE ENERGY, before rounding | 769984 | 769984 | Equals Baseline sheet total |   |
| Check against Baseline sheet | OK |   |   |   |
| Leak repair: extra kW before 4/11/26 | 11.3274 | kW | Ranges 9.7 to 12.4 kW over the nine intervals; about zero after the repair |   |
| Stuck drain: extra kWh, 6/9-6/12 | 792.226 | kWh |   |   |
| Stuck drain by mode | Hours of fault | kW during fault | kW normally | Extra kWh |
| Off (nobody in production) | 0 | 0 | 74.0212 | 0 |
| Sanitation crew only | 24 | 101.315 | 94.1616 | 171.689 |
| One wrap line | 8 | 101.716 | 95.2312 | 51.8788 |
| Two wrap lines | 22.6667 | 113.784 | 97.4026 | 371.316 |
| Three wrap lines | 16 | 151.933 | 139.6 | 197.342 |
| 2. From Reggie Gordon's figure | kWh | Running total | Why |   |
| Reggie's figure, hours x full-load kW | 1,366,940.70 | 1,366,940.70 | His hours are right; the tickets confirm all three |   |
| AC-1: about 5,100 hours loaded, the rest idling at 25 kW rather than 89.8 | -249848 | 1,117,092.76 | Loaded-hour meter on the tickets. The line also carries 87.8 kW measured against 89.8 rated, and the 32 hours it was down |   |
| AC-2: runs throttled, about 49 kW rather than 54 | -13865.8 | 1,103,226.96 | Amp logger and handheld readings |   |
| AC-3: variable speed, rarely at full power | -134850 | 968377 | Its own kWh display for the year, corrected for drive losses and fan |   |
| Rental R-114, not in his list | 11194.9 | 979572 | C-1 includes any temporary unit |   |
| Repairs and upsets: leaks, October, January, drain, and the small unexplained piece | -79210 | 900362 | Block 1 |   |
| AC-1 auto stop, on since 7/1/26 | -130378 | 769984 | Block 1 |   |
| Baseline |   | 769984 | OK, ties |   |
| Subtotal after the rental line = actual Reference Year use |   | OK, ties |   |   |
| 3. From Helen Mills's figure (our phone number of 6/23) | kWh | Running total | Why |   |
| Three weeks of loggers, first pass, x 8,760 h | 694861 | 694861 | Rebuilds the figure exactly |   |
| AC-3: one of the three clamps faced backward, so its power was subtracted instead of added | 251156 | 946017 | Leg B reads negative in every interval. All three legs added, the meter reports the right power factor, 0.955 |   |
| AC-1 and AC-2: measured kW instead of one power factor for every condition | -112229 | 833788 | An idling motor draws half the amps but well under a third of the kW |   |
| Stuck drain taken out | -13948.1 | 819840 | What is left after the lines above and below; the drain, plus the short logger gap |   |
| From three slow weeks to the full year's schedule | 80521.5 | 900362 | Three-line shifts: 7 of 63 in the logger weeks, 334 of 1,095 in the year |   |
| AC-1 auto stop, on since 7/1/26 | -130378 | 769984 | Block 1 |   |
| Baseline |   | 769984 | OK, ties |   |
| June schedule at the as-found mode averages, x 8,760 h | 819840 |   |   |   |
| Three-line shifts in the logger period / shifts in the logger period | 7 | 62.7604 |   |   |

**Sheet: Air**

| Baseline Air: compressed and delivered, and kWh per thousand standard cubic feet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| C-6. Standard conditions 14.5 psia, 68 F, dry. |   |   |   |   |   |   |   |
| Dryer purge, from the Off hours (AC-1 idling, AC-2 off, AC-3 alone and steady) |   |   |   |   |   |   |   |
| AC-3 power in Off hours | 48.9794 | kW |   |   |   |   |   |
| AC-3 output at that power | 247.944 | acfm, data sheet curve between 45.6 and 56.9 kW |   |   |   |   |   |
| Same, standard air | 231.215 | scfm compressed |   |   |   |   |   |
| Flow meter after the dryer | 128.921 | scfm delivered |   |   |   |   |   |
| Dryer purge | 102.295 | scfm, used in every mode because the timer is fixed |   |   |   |   |   |
| Cross-check: purge / dryer rating | 0.1461 | Heatless dryers on a fixed timer normally take about 15%. The submittal does not give the setting. |   |   |   |   |   |
| Baseline Air by mode and for the Reference Year |   |   |   |   |   |   |   |
| Operating mode | Shifts in Ref. Year | Delivered to plant, scfm | Compressed, scfm | kWh per 1,000 scf compressed | kWh per 1,000 scf delivered | Check: AC-1 + AC-3 by data sheet, scfm | Check vs compressed |
| Off (nobody in production) | 318 | 128.921 | 231.215 | 3.533 | 6.3362 | 231.678 | 0.002 |
| Sanitation crew only | 177 | 232.115 | 334.41 | 4.1137 | 5.9266 | 345.372 | 0.0328 |
| One wrap line | 90 | 236.153 | 338.448 | 3.9902 | 5.7186 | 344.856 | 0.0189 |
| Two wrap lines | 176 | 330.207 | 432.501 | 3.7074 | 4.856 | 452.385 | 0.046 |
| Three wrap lines | 334 | 413.404 | 515.698 | 4.0483 | 5.05 | AC-2 on |   |
| Reference Year | 1095 | 273.542 | 375.836 | 3.8979 | 5.3555 |   |   |
| Compressed = delivered + purge. The flow meter sits after the dryer (see the one-line sketch), so it never sees the purge air that blows off at the roof. |   |   |   |   |   |   |   |
| Flow is as logged after the 4/11/26 leak repair. Average flow earlier in the Reference Year was higher; Baseline Air is stated for the existing condition, like Baseline Energy. |   |   |   |   |   |   |   |
| The check columns use rated capacities. Being a few percent high is ordinary for data-sheet numbers and an 18-year-old AC-1. Allow about 5 percent on any air figure here. |   |   |   |   |   |   |   |

**Sheet: Uncertainty**

| Uncertainty at 90 percent confidence, and the independent check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| C-8. |   |   |   |   |   |   |
| A. Sampling: how much shifts in the same mode differ from one another |   |   |   |   |   |   |
| Mode | Shifts logged | Std. dev., kW | t, 90% | +/- kW on the mode average | Ref. Year hours | +/- kWh |
| Off (nobody in production) | 20 | 0.1349 | 1.7291 | 0.0522 | 2544 | 132.732 |
| Sanitation crew only | 11 | 4.3263 | 1.8125 | 2.3642 | 1416 | 3347.72 |
| One wrap line | 9 | 5.1601 | 1.8595 | 3.1985 | 720 | 2302.9 |
| Two wrap lines | 11 | 2.4498 | 1.8125 | 1.3387 | 1408 | 1884.95 |
| Three wrap lines | 5 | 4.3516 | 2.1318 | 4.1488 | 2672 | 11085.5 |
| B. Do June three-line shifts stand for busy-season ones? |   |   |   |   |   |   |
| Before the leak repair, the gap between the tickets and the June model should be the same kW whatever the schedule. The slope against the three-line share is what June might be missing. |   |   |   |   |   |   |
| Ordinary ticket interval before the repair | Three-line share of hours | Actual minus model, kW |   |   |   |   |
| 7/1/25 to 7/30/25 | 0.1246 | 9.7183 |   |   |   |   |
| 7/30/25 to 8/27/25 | 0.6409 | 12.103 |   |   |   |   |
| 8/27/25 to 9/24/25 | 0.6076 | 11.9973 |   |   |   |   |
| 9/24/25 to 10/13/25 | 0.5943 | 12.435 |   |   |   |   |
| 10/27/25 to 11/19/25 | 0.683 | 12.1287 |   |   |   |   |
| 11/19/25 to 12/16/25 | 0.2732 | 11.9803 |   |   |   |   |
| 1/9/26 to 1/28/26 | 0.1592 | 10.5668 |   |   |   |   |
| 1/28/26 to 2/25/26 | 0.3903 | 10.845 |   |   |   |   |
| 2/25/26 to 3/25/26 | 0.3241 | 10.5213 |   |   |   |   |
| Slope | 3.6973 | kW per three-line hour |   |   |   |   |
| Part of this is surely the line 3 cylinder leaks, since fixed. All of it is carried as uncertainty and none is added to the Baseline. |   |   |   |   |   |   |
| C. All together |   |   |   |   |   |   |
| Source | +/- kWh | Basis |   |   |   |   |
| Shift-to-shift sampling (root sum of squares of A) | 11957 | Three-line shifts are most of it: five clean ones logged |   |   |   |   |
| June standing in for the busy season (B) | 9879.14 | Ticket intervals July 2025 - March 2026 |   |   |   |   |
| Metering | 15399.7 |   | 0.02 | ASSUMED: 2% of the Baseline for clamps, handheld and power logger together. No calibration certificates in the file |   |   |
| AC-1 auto stop, calculated and not yet logged | 6518.89 |   | 0.05 | ASSUMED: 5% of what it removes. Moving the timer 2 minutes either way changes the Baseline by 3,000 kWh |   |   |
| Combined, 90 percent confidence | 22808.2 | 0.0296 |   |   |   |   |
| STATED IN EXHIBIT C (rounded up to the next 5,000) | 25000 | 0.0325 |   |   |   |   |
| D. Check against records independent of the temporary loggers |   |   |   |   |   |   |
| Ordinary intervals after the leak repair, before the timer was turned on. Model = shift report x June as-found mode averages. |   |   |   |   |   |   |
| Ticket interval | Hours | By the machines' own meters, kWh | By the model, kWh | Model vs meters | Same, data-sheet kW only |   |
| 4/28/26 to 5/27/26 | 699.667 | 61827.5 | 62427.7 | 0.0097 | 0.0458 |   |
| 5/27/26 to 6/9/26 | 308.167 | 28120.3 | 28430.5 | 0.011 | 0.043 |   |
| 6/23/26 to 7/1/26 | 190.667 | 17157.1 | 17218.6 | 0.0036 | 0.0359 |   |
| Together | 1198.5 | 107105 | 108077 | 0.0091 | 0.0435 |   |
| The hour meters, the AC-3 display and the shift report owe nothing to our loggers. The kW put on each hour is from the handheld readings, and the display is scaled by the factor on Tickets. |   |   |   |   |   |   |
| Last column: the same check with nothing of ours in it, manufacturer kW and the raw display. The raw display leaves out drive losses and fan, so the model should read a few percent above it, and does. |   |   |   |   |   |   |
| Over the whole year the unexplained difference is on the Bridge sheet. |   |   |   |   |   |   |
| The timer itself cannot be checked yet. The next service ticket will do it: AC-1 total hours per shift against column L of Modes. |   |   |   |   |   |   |
| E. Is the System still in the condition priced here? A check for the week before installation, no loggers needed |   |   |   |   |   |   |
| AC-3 kWh display, gain per hour with nobody in the plant | 45.0735 | kWh |   |   |   |   |
| Same, Saturday 6 am to Monday 6 am | 2163.53 | kWh on the display |   |   |   |   |
| AC-1 total hours, gain over the same 48 hours | 0 | h, because it should be stopped |   |   |   |   |
| Act if the display gain is off by more than | 132.517 | kWh either way: 3 kW, about 15 scfm of leaks, about 26,000 kWh in a year, the size of the stated uncertainty |   |   |   |   |

**Sheet: Monthly\_update**

| Monthly baseline update |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For Minh. Paste the shift report below, type the month, read the answer. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Clear the old report from row 23 down (columns A to K only), then copy the shift report, with its heading row, and paste it at cell A23. One month or the whole report, either works. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Type the first day of the month here: |   |   |   |   | 2026-06-01 |   |   |   |   |   |   |   |
| 3. If the three checks say OK, this is the baseline for that month: |   |   |   |   |   |   | 57042 |   |   |   |   |   |
| Mode |   | Shifts | kWh / shift | kWh |   |   |   |   |   |   |   |   |
| OFF |   | 27 | 392 | 10584 |   |   |   |   |   |   |   |   |
| SAN |   | 20 | 660 | 13200 |   |   |   |   |   |   |   |   |
| RUN1 |   | 14 | 648 | 9072 |   |   |   |   |   |   |   |   |
| RUN2 |   | 21 | 770 | 16170 |   |   |   |   |   |   |   |   |
| RUN3 |   | 8 | 1002 | 8016 |   |   |   |   |   |   |   |   |
| Month |   | 90 |   | 57042 |   |   |   |   |   |   |   |   |
| Every shift is there (3 per day) |   |   |   |   |   |   | OK |   |   |   |   |   |
| Every row makes sense |   |   |   |   |   |   | OK |   |   |   |   |   |
| Report has the same columns (no fourth line) |   |   |   |   |   |   | OK |   |   |   |   |   |
| Paste below at A23. June 2026 is in there now as the example. Columns M and N work themselves out; leave them alone. |   |   |   |   |   |   |   |   |   |   |   |   |
| Production days start at 10 pm, so for the C-9 comparison read the electric meter at 10 pm on the last day of the month. |   |   |   |   |   |   |   |   |   |   |   |   |
| Prod date | Day | Shift | Status | W1 | W2 | W3 | Wrapped lbs | Kettle lbs (incl. bulk/contract) | Lead | Remarks | Mode | kWh |
| 2026-06-01 | Mon | 3rd | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-01 | Mon | 1st | RUN | X | X | X | 19740 | 35550 | MG | film change W1 40 min | RUN3 | 1002 |
| 2026-06-01 | Mon | 2nd | RUN | X | X |   | 9630 | 16600 | JL |   | RUN2 | 770 |
| 2026-06-02 | Tue | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-02 | Tue | 1st | RUN | X | X |   | 8100 | 39800 | MG | late start, sugar truck | RUN2 | 770 |
| 2026-06-02 | Tue | 2nd | RUN | X |   |   | 4690 | 26050 | KP |   | RUN1 | 648 |
| 2026-06-03 | Wed | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-03 | Wed | 1st | RUN | X | X |   | 11310 | 34550 | MG |   | RUN2 | 770 |
| 2026-06-03 | Wed | 2nd | RUN | X |   |   | 4370 | 28050 | KP |   | RUN1 | 648 |
| 2026-06-04 | Thu | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-04 | Thu | 1st | RUN | X | X | X | 18060 | 29250 | MG |   | RUN3 | 1002 |
| 2026-06-04 | Thu | 2nd | RUN | X |   |   | 5170 | 28800 | JL |   | RUN1 | 648 |
| 2026-06-05 | Fri | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-05 | Fri | 1st | RUN | X | X | X | 14600 | 36700 | MG | W2 jaw heater swap | RUN3 | 1002 |
| 2026-06-05 | Fri | 2nd | RUN | X | X |   | 9110 | 27500 | KP |   | RUN2 | 770 |
| 2026-06-06 | Sat | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-06 | Sat | 1st | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-06 | Sat | 2nd | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-07 | Sun | 3rd | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-07 | Sun | 1st | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-07 | Sun | 2nd | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-08 | Mon | 3rd | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-08 | Mon | 1st | RUN | X | X |   | 11560 | 29250 | MG |   | RUN2 | 770 |
| 2026-06-08 | Mon | 2nd | RUN | X |   |   | 4580 | 31550 | JL |   | RUN1 | 648 |
| 2026-06-09 | Tue | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-09 | Tue | 1st | RUN | X | X |   | 9760 | 41900 | RB |   | RUN2 | 770 |
| 2026-06-09 | Tue | 2nd | RUN | X | X |   | 10920 | 30500 | KP | short 2 ppl | RUN2 | 770 |
| 2026-06-10 | Wed | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-10 | Wed | 1st | RUN | X | X | X | 16470 | 32350 | MG |   | RUN3 | 1002 |
| 2026-06-10 | Wed | 2nd | RUN | X |   |   | 5850 | 31800 | KP |   | RUN1 | 648 |
| 2026-06-11 | Thu | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-11 | Thu | 1st | RUN | X | X | X | 14230 | 34500 | MG |   | RUN3 | 1002 |
| 2026-06-11 | Thu | 2nd | RUN | X | X |   | 9310 | 28100 | KP | film change W1 40 min | RUN2 | 770 |
| 2026-06-12 | Fri | 3rd | SAN |   |   |   |   |   | TS |   | SAN | 660 |
| 2026-06-12 | Fri | 1st | RUN | X | X |   | 8930 | 39050 | MG |   | RUN2 | 770 |
| 2026-06-12 | Fri | 2nd | RUN | X |   |   | 5220 | 31050 | KP |   | RUN1 | 648 |
| 2026-06-13 | Sat | 3rd | SAN |   |   |   |   |   | TS | Sat. make-up run, retail display order | SAN | 660 |
| 2026-06-13 | Sat | 1st | RUN | X | X |   | 9540 | 34950 | MG | Sat. make-up run, retail display order | RUN2 | 770 |
| 2026-06-13 | Sat | 2nd | OFF |   |   |   |   |   |   | Sat. make-up run, retail display order | OFF | 392 |
| 2026-06-14 | Sun | 3rd | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-14 | Sun | 1st | OFF |   |   |   |   |   |   |   | OFF | 392 |
| 2026-06-14 | Sun | 2nd | OFF |   |   |   |   |   |   |   | OFF | 392 |

… (1,228 more rows in the original file)
