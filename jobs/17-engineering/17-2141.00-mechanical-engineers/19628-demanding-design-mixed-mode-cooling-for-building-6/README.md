# Design mixed-mode cooling for Building 6

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › demanding assignment for O\*NET task 19628

> **O\*NET task:** Design integrated mechanical or alternative systems, such as mechanical cooling systems with natural ventilation systems, to improve energy efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a combined natural ventilation and air handler system for a power converter assembly hall in Atlanta, and report what it can do and save. |
|:---|:---|
| Employer (invented) | Etowah Power Conversion Company, Atlanta, GA |
| To hand over | Word design report with plan, section and sequence of operations, plus a live Excel calculation workbook |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 76) |
| Left for a person after the AI | **1 hour 45 minutes**, so 97.1% of a person's time is saved (three judges: 1 hour 45 minutes, 1 hour 45 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **3**, and 7 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Building 6 cooling: meeting notes and action item**
>
> Tuesday, March 10, 2026, Conference Room 2B, Fulton Industrial campus, Atlanta  
> Present: Diana Ward (Facilities Engineering), Gerald Clark (Operations), Fatima King (Capital Projects), Ryan Willis (Burn-In and Test), Minh Tesfaye (Process Engineering), Agnieszka Richardson (Energy Program, notes)
>
> **What we talked about**
>
> - Building 6 runs its air handlers all day, every day. Gerald wants to use outside air through the walls and the old roof monitor whenever the weather allows, with the air handlers covering the rest.
> - Larkmoor's pre-study is the only set of numbers the Capital Committee has seen. Diana wants our own design and our own numbers before anything goes into the FY27 request.
> - Gerald would like Building 6 to run on natural ventilation up to 75 F outside with burn-in at full load. He asked to be told plainly what it can do.
> - Fatima's VFD project stays on schedule.
>
> **Action item 4: mixed-mode design for Building 6**
>
> Owner: mechanical engineer, Facilities Engineering. Due Thursday, March 26.
>
> Design the combined natural and mechanical system for Building 6 and tell us what it will save. Please send:
>
> 1. **Design report (Word, about 8 to 12 pages).** The first page should give Gerald and the committee the answer: what the system can do, what it saves in a year, and whether to put it in the FY27 request and in what form. The rest is for Diana and for Darnell Stephens, who will program it. It needs:
>    - which parts of the building are ventilated and how
>    - the opening schedule, bay by bay, with sizes and the reason for any bay left out
>    - a plan and a section, drawn to scale, showing openings and air paths
>    - a sequence of operations complete enough to program, covering changeover, every mode, interlocks and failures
>    - yearly hours and energy savings, with the basis
> 2. **Calculation workbook (Excel).** Opening sizing, the hour-by-hour check on the 2025 data and the savings. Diana will change inputs and expects the results to follow.
>
> Everything we have is in the project folder. Fatima needs the report as it will go to the committee on April 9, so please make the decisions and state any assumptions.
>
> Agnieszka Richardson  
> Energy Program Manager, Etowah Power Conversion Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B6\_A-601\_plan\_section.dxf](inputs/B6_A-601_plan_section.dxf) · CAD drawing (DXF), 63 KB
- [B6\_A-601\_plan\_section.pdf](inputs/B6_A-601_plan_section.pdf) · PDF, 7 KB
- [B6\_ZoneB\_BAS\_trend\_2025.csv](inputs/B6_ZoneB_BAS_trend_2025.csv) · CSV table, 826 KB
- [B6\_heat\_gain\_basis\_rev3.xlsx](inputs/B6_heat_gain_basis_rev3.xlsx) · Excel workbook, 11 KB
- [B6\_opening\_survey\_SV-6-114.xlsx](inputs/B6_opening_survey_SV-6-114.xlsx) · Excel workbook, 10 KB
- [CP-26-031\_AHU\_fan\_VFDs\_project\_sheet.pdf](inputs/CP-26-031_AHU_fan_VFDs_project_sheet.pdf) · PDF, 3 KB
- [Larkmoor\_LV6\_louver\_data.pdf](inputs/Larkmoor_LV6_louver_data.pdf) · PDF, 3 KB
- [Larkmoor\_prestudy\_Building6\_natural\_ventilation.pdf](inputs/Larkmoor_prestudy_Building6_natural_ventilation.pdf) · PDF, 3 KB
- [M-6-SCH\_mechanical\_schedules\_rev7.docx](inputs/M-6-SCH_mechanical_schedules_rev7.docx) · Word document, 38 KB
- [PS-2210\_rev\_F\_production\_environment.docx](inputs/PS-2210_rev_F_production_environment.docx) · Word document, 38 KB
- [RE\_Building\_6\_open\_questions.eml](inputs/RE_Building_6_open_questions.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [B6\_mixed\_mode\_calculations.xlsx](output/B6_mixed_mode_calculations.xlsx) · Excel workbook, 4.9 MB
- [B6\_mixed\_mode\_design\_report.docx](output/B6_mixed_mode_design_report.docx) · Word document, 784 KB

B6\_mixed\_mode\_design\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="B6_mixed_mode_design_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="B6_mixed_mode_design_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> The design report (Word, 10 pages, with scaled plan and section) and the calculation workbook (Excel) are ready. The report is written to go to the committee on April 9 as it stands.
>
> **Recommendation:** leave the louver system out of the FY27 request, and repair the outdoor air damper on AHU-4 instead.
>
> | | Larkmoor pre-study | Our design |
> |---|---|---|
> | Area ventilated | Zones A and B | Zone B only |
> | Hours a year with air handlers off | 4,223 | 1,540 |
> | Energy saved a year | 776,000 kWh | 47,200 kWh (\$4,000) |
> | Cost | \$635,360 | about \$279,000 |
> | Simple payback | 9.7 years | about 70 years |
>
> - **Gerald's question:** natural ventilation cannot carry Building 6 at 75 F outside with burn-in at full load. It holds the hall up to about 61 F at full load, and about 65 F at the average 2025 load.
> - **AHU-4 damper:** the 2025 data shows it stuck at about 30 % open whatever it is told. That wastes 52,400 kWh (\$4,400) a year, more than the louvers would save. It is not on Bruce's open work order list. It should be fixed before the VFD work starts July 13, or the exhaust hoods could run short of make-up air.
> - **Why our number is lower:**
>   - Zone A cannot be opened under PS-2210.
>   - Rain, humidity and heat rule out most of Larkmoor's hours.
>   - Fatima's VFD project already claims much of the fan saving.
>
> **Please confirm**
> 1. **Diana:** the distances I kept between openings and fumes or exhaust come from ASHRAE 62.1 as I know it. The standard was not in the folder. Changes could move which bays are used, but not the recommendation.
> 2. **Bruce:** a price for the damper repair. None was in the folder. At \$13,000 it would still pay back in three years.
> 3. **Minh:** on the outdoor data, Zone B probably sits below the 30 % humidity limit for about 2,500 hours a year already. The hall sensor records would settle it.
>
> **Assumptions**
> - I designed to 78 F and 32–58 % humidity, slightly inside the PS-2210 limits. Using the full limits, payback is still 48 years.
> - The cost uses Larkmoor's unit prices plus my \$5,000 allowance for two items they did not price. Their prices expire September 30, the day before FY27 starts.
>
> In the workbook, Diana can change the yellow cells and the results follow. The Scenarios sheet is the exception: it holds fixed values and is marked that way.
>
> Files are in output/:
> - B6_mixed_mode_design_report.docx
> - B6_mixed_mode_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The advice not to buy the louvers is sound and survives every fault found. But the control rules contradict themselves and the stated hours, and two workbook inputs do nothing, though Diana and the programmer rely on both.
  - Correct the hall humidity start rule so it matches the yearly calculation, or rerun the hours, savings and payback with it included and update the report, workbook and message. (50 minutes)
  - Rewrite the stop rule so only the faults meant to end natural ventilation do so, and add what to do when only exhaust fan EF-8 is running. (30 minutes)
  - Link the rack count and power per rack to the full-load heat figure in the workbook, or mark them clearly as information only, and correct the wording. (25 minutes)
- **1 hour 45 minutes** (counts). The advice to reject the louvers and repair the damper is sound and survives every error found. But the control rules contradict each other and the published hours, and two workbook inputs do nothing when changed.
  - Make the written humidity start rule match the yearly calculation: drop or reword the rule, or add it and correct hours, savings and payback throughout the report, workbook and message. (60 minutes)
  - Rewrite the stop rule so it lists only the faults that should end natural ventilation, removing its conflict with the failure table, which says to carry on for some. (15 minutes)
  - Link the rack count and rack power cells to the full-load heat figure and test them, or mark them clearly as not driving the results. (20 minutes)
  - Add a cooling capacity line for exhaust fan EF-8 running alone, or tell the programmer to use the safer fans-off line. (10 minutes)
- **1 hour 45 minutes**. The advice not to buy the louvers is sound and survives every fault found. But the control rules contradict the savings figures and each other, and two workbook inputs Diana may change do nothing.
  - Make the written start rule on indoor humidity match the yearly calculation, by rewording the rule or rerunning the year and correcting hours, savings and payback throughout. (60 minutes)
  - Reword the stop rule so only the listed serious faults shut natural ventilation, and add the missing capacity line for exhaust fan EF-8 running alone. (25 minutes)
  - Link the workbook's full-load heat to the number of test racks and power per rack, so changing those inputs changes the results as promised. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says its start and stop rules were run on every 2025 hour, but the hall humidity start rule was left out. Programmed as written, the system would run about 1,260 hours and save about 38,700 kWh, not 1,540 and 47,200. *(fact or figure)*
2. The workbook and message say changing any yellow cell updates the results. The number of burn-in racks and the power per rack change no result, because full-load heat is typed separately. Diana could test a new load and wrongly see no effect. *(does not work)*
3. The stop rules shut natural ventilation on any fault in the failure table, yet that table says to carry on for a failed exhaust fan, a lost power meter or one lost sensor. The programmer cannot follow both. *(reasoning or advice)*

Slips that would do no harm:

1. If exhaust fan EF-7 fails while EF-8 runs, the programmer is sent to a matching line in the capacity table. No line exists for EF-8 alone. One should be added, or a safe default named. *(missing)*
2. The headline limit of 61 F at full load, and the 17 % carried at 75 F, assume both exhaust fans are off. In 2025 both ran in every near-full-load hour, so 63 F and 23 % fit better. The message omits 63 F. *(reasoning or advice)*
3. The payback row called 'Half the openings' is really 10 of the 17 openings, about 60 % of the area. A true half gives about 742 hours and 16,500 kWh, not 991 and 23,100. *(wording)*
4. The scenario with 5 % more heat leaves fan power at the original heat level. Done consistently, it saves about \$3,970 a year with a 70-year payback, not \$3,690 and 76 years. *(fact or figure)*
5. The report presents 1,040 kBtu/h as the sum of the hall's full-load heat sources. The workbook's own sum is 1,054; 1,040 is the fan-drive project's figure. The result barely moves. *(fact or figure)*
6. The failure table says to shut a single faulty louver, but the control points command louvers only in groups. The same step stops natural ventilation and shuts them all, so little harm follows. *(does not work)*
7. The plan draws keep-out zones around the other sources but none around the EF-8 exhaust stack, though the schedule holds it to 30 ft and one opening clears it by only 2 ft. *(layout or craft)*

The verdict: The main advice is sound and well supported: skip the louvers, repair the stuck damper. However, the stated hours and savings omit one of its own start rules, two control tables conflict, and two workbook inputs do nothing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives a plain, well-supported "no" to the louvers and finds a stuck damper whose repair would save more than the whole system. | It gives a blunt, well-supported no, avoids double-counting the fan-drive savings, and finds a stuck damper in the data worth more than the louvers. | It gives the committee a clear, well-supported no, and finds a stuck AHU-4 damper that wastes more energy than the louvers would save. |
| What holds it back | The control rules contradict each other on faults, and the hall humidity start rule was never run, so hours and savings are overstated by about a fifth. | The control sequence contradicts itself on faults, and its hall humidity start rule was never run in the hourly check, so hours and savings are overstated. | The hours and savings leave out one of its own start rules, and the fault rules contradict each other, so the programmer must ask. |
| Why this grade | It avoids traps many engineers would miss, such as double-counted fan savings and returned burn-in power. The errors need a short correction before programming, but they only strengthen its advice not to fund the louvers. | The committee gets a clear, correct decision, a real bay-by-bay design and scaled drawings. Its errors need a short correction before programming, but fixing them only strengthens the advice not to buy. Most engineers would miss more. | It answers every question, avoids double-counting savings and finds a real equipment fault many would miss. Savings are overstated by about a fifth and some control rules conflict, but correcting them only strengthens the recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the hourly model independently from the CSV, heat gain basis, survey and louver data: 1,539 NV hours, 36,576 kWh fans, 10,583 kWh chilled water, \$3,961 a year and 230 starts. All match.
- Re-ran the report's Table 11 operating cases (full limits, no humidity floor, 20 % less air, half openings, all bays). All match, as do the costs and paybacks. 'No version under 45 years' holds (lowest is 48).
- AHU-4 damper fault: outdoor air share is about 30 % at every command, in every month except July. The excess is 52,379 kWh. Confirmed.
- VFD saving (231,089 kWh), Larkmoor hours (4,223) and Larkmoor kWh (387,910) reproduce. The waterfall closes.
- Capability at full load: 61.3 F with fans off, 63.5 F with both on, 17 % at 75 F, 6.4 times the area. Table 4 values all match.
- Checked 3D separation distances and part-bay claims against survey coordinates. All correct. ASHRAE 62.1 distances agree with what I know of the standard.
- Assisted mode (fans at 60 % with openings): I get 93 hours and about 4,400 kWh, against about 90 hours and 4,100 kWh stated. Supported.
- SK-1 and SK-2 measured: 1 in = 30 ft and 1 in = 20 ft are right. Stacks, bays and stack height are placed correctly.
- Recalculated the workbook in LibreOffice with changed limits, bays and rain hold. Results follow with no errors. Changing the rack inputs does not move the results.
- Read the sequence tables against each other and against PS-2210, the EHS email and the points list. The limits are respected, but there are some internal conflicts.
- Cost table, actuator count (33), point count (29) and Table 8 hours all add up.

Inspector 2:

- Rebuilt the hourly model from the CSV, HG-6B tables and LV6 data: 1,539 NV hours, 230 starts and 47,159 kWh all match the report.
- VFD saving (231,089 kWh), AHU-4 damper excess (52,379 kWh) and Larkmoor recomputation (4,223 h, 775,821 kWh) all match.
- Stack-flow capacity (Table 4, 61.3 F / 63.5 F at full load, 17 % at 75 F) re-derived: correct.
- AHU-4 outdoor air share checked by month at high damper command: about 30 % every month with data, while AHU-3 follows its command. Finding is sound.
- Separation distances re-measured from survey coordinates; the 62.1 Table 5-1 distances match what I know of the standard. Bay decisions hold.
- Cost build-up (\$279,143; \$424,013 for all bays) and payback arithmetic: correct.
- Table 11 scenarios rerun: all reproduce, except that the 'Half the openings' row is 5 + 5 bays, not half the area.
- Start rules in Table 6 compared with the formulas in the Hourly sheet: the hall humidity, hall temperature and DP-601 rules are not modelled.
- Recalculated the workbook in LibreOffice with changed inputs: limits flow through; rack count and rack kW change nothing on Summary.
- SK-1 and SK-2 scales measured: 1 in = 30 ft and 1 in = 20 ft are right. EF-8 has no keep-out circle.
- DDC-6 point count (29), actuator count (33) and the 2,500 dry hours: correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE METHOD. Zone B sensible gain each hour = (EM-61 minus EM-62) x 3.412 + other gains + solar, from the heat gain workbook. Average 731 kBtu/h, 99th percentile 1,003, maximum 1,071. Subtract 3,200 Btu/h-F x (indoor minus outdoor) for the envelope; leaving this out changes hours by about 2 %.
   - The work **agrees**
2. OPENINGS. Wall: 8 full bays of 20 x 6 ft plus one of 10 x 6 ft = 1,020 sq ft face, 510 free, 214 after the 0.60 coefficient and 0.70 screen factor. Monitor: 14 openings of 20 x 4 ft = 1,120 face, 560 free, 235 after factors. With 8 openings (EF-7 bays left out): 640 face, 134 after factors.
   - The work **agrees**
3. AIRFLOW. Still air, 32 ft between centers: (wall velocity squared) + (monitor velocity squared) = 2 x 32.2 x 32 x (Ti - To) / Ti in degrees Rankine. Wall inflow = monitor outflow + fan flow. Heat removed = 1.08 x wall inflow x (Ti - To). Using 1.04 to 1.10 for the air constant is fine (1.04, for Atlanta's altitude, lowers hours to 2,328).
   - The work **agrees**
4. FULL LOAD. At 1,000 kBtu/h with both fans on: 14 monitor openings give a 12.3 F rise, 72,600 cfm in, limit 67.7 F outdoors. 8 openings give 14.2 F, 62,400 cfm, limit 65.8 F. At average load the limits are 70.2 F and 68.7 F. Carrying full load at 75 F needs about 184,000 cfm and 4.25 times the area.
   - The work **agrees**
5. MINIMUM WALL OPENING TO PREVENT REVERSAL, both fans on, as a share of installed wall area: 41 % at a 3 F rise, 32 % at 5 F, 23 % at 10 F, 18 % at 15 F, 16 % at 20 F. Stack pressure at 10 F rise: about 0.009 in. w.c.
   - The work **does not give this**: The sequence sets a 20 % wall minimum but gives no reversal table. The brief did not ask for one.
6. HOURLY TEST. An hour counts if outdoor dry bulb is at least 50 F, rain is zero, wind is 20 mph or less, indoor temperature with everything open is 80 F or less, humidity at 80 F is 60 % or less (outdoor dew point up to about 64.8 F), and humidity at the coolest reachable indoor temperature is 30 % or more. Ten hours on June 17 have no data.
   - The work **differs, and the work is right**: It uses tighter stated margins (78 F, 32 to 58 %, 18 mph, rain hold) and shows the full-limit case.
7. RESULTS, kWh a year, Zone B. All 14 monitor openings: 2,369 hours (2,325 if runs of one hour are dropped). Fans at today's speed 122,700; fans after VFD 57,500. Chilled water with AHU-4 as found 68,500; with AHU-4 repaired 39,000. Net saving 96,500 kWh, about \$8,100. With 8 openings: 2,107 hours, fans after VFD 50,800, chilled water 27,100, net 77,900 kWh, about \$6,500. One monitor side only (leeward): 1,998 hours, 71,100 kWh. All of these are acceptable bases.
   - The work **differs, and the work is right**: Removing its stated margins gives exactly 2,107 hours and 77,900 kWh. The gap is disclosed design margin.
8. COMMON WRONG RESULTS. 4,223 hours: dry bulb 50 to 75 F only. 2,628 hours: no screen factor. 2,006 hours: no throttling. 895 hours: gross burn-in meter. 190,000 kWh or so: today's fans plus the AHU-4 fault.
   - The work **agrees**
9. AHU-4 FAULT. The outdoor air damper is stuck near its 30 % minimum whatever the command. Annual waste is 52,400 kWh, about \$4,400. Use AHU-3 tons for both units to get a repaired baseline, because the schedule says they share the load equally.
   - The work **agrees**
10. VFD. CP-26-031 saves 231,000 kWh on AHU-3 and AHU-4 and is already committed to FY26, so it cannot be claimed here. After VFD and repair, Zone B uses about 589,000 kWh a year, and natural ventilation saves about 13 to 16 % of that.
   - The work **agrees**
11. PRICE at Larkmoor's unit prices with 10 % general conditions: about \$328,000 for 8.5 wall bays and 14 monitor openings, about \$274,000 with 8 (a half-width opening is two thirds of the unit price). Payback about 40 years in both cases. Not counting the fixed controls cost separately, or rounding to 9 full bays (\$333,000), is fine.
   - The work **agrees**
12. RECOMMENDATION. Repair the AHU-4 damper now. Change the economizer so it runs above 65 F when the dew point allows, and let Zone B float toward 80 F in those hours. With filtered air and no new openings that captures roughly 16,000 kWh of the 39,000 kWh chilled water saving. Do not put the louver scheme into FY27 as an energy project. Keep the design on file, or fund it only for other stated reasons such as resilience. A worker may reasonably propose a small pilot if the payback is shown.
   - The work **agrees**
13. EF-7 ON STANDBY POWER. The mechanical schedule (section 6) puts EF-7 on standby power, and EHS wants openings shut on power loss. With the air handlers also off, EF-7 has no make-up air. Any reasoned answer is fine: one wall louver on standby power, an alarm and oven shutdown, or a question to EHS with an interim setting.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Dirty air sources near the wall bays. The survey lists positions with no comment. The worker must know the ASHRAE 62.1 Table 5-1 separation distances, which also apply to natural ventilation openings, and work out each distance. N 11-12 is a close one: it clears the tower basin (15.4 ft) but is only 21 ft from the fan discharge. The driveway (8 ft, limit 5 ft), the boulevard (96 ft) and EF-8 are not problems.
- Exhaust fans and stack flow act together. PS-2210 and the mechanical schedule give two fans that must run. With the walls throttled, they pull air backward through the monitor, next to the stack that carries styrene and xylene vapor. A professional balances the flows, sets a minimum wall opening and throttles at the monitor.
- Filters and natural ventilation do not mix. Larkmoor offers filter cassettes for Zone A. The available pressure is about 0.01 in. w.c., and a positively pressurized room cannot draw air in through a louver. A professional confines the scheme to Zone B.
- Hidden AHU-4 damper fault. It shows only when damper command, mixed air temperature and tons for the twin units are compared. The maintenance email says nothing is open. Left in, it inflates chilled water savings by about 29,500 kWh in the natural ventilation hours.
- Most mild-weather cooling is already free. AHU-3's economizer needs almost no chilled water below about 60 F, so natural ventilation mainly saves fan power, and the funded VFD project already takes about half of that.
- Humidity is an indoor limit. Letting the hall warm toward 80 F makes damp mild air usable. A fixed outdoor dry bulb or a low dew point changeover is either unsafe or wastes hours.
- Gerald's 75 F target cannot be met. There is not enough usable opening area, and the 80 F limit is fixed, so the target has to give.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Zone A (lines 1-7) stays on its air handlers, for the right physical reason. | Only Zone B is naturally ventilated. The report explains why Zone A cannot be, with a physical reason and not just a quote of the spec: air enters a wall louver only if the room is below outdoor pressure, while PS-2210 requires Zone A at +0.02 in. w.c. above outdoors; AND/OR the stack pressure (about 0.009 in. w.c. at a 10 F rise, range 0.005 to 0.02) is far less than a MERV 11 cassette needs (0.03 in. w.c. even at 50 fpm, 0.60 when due for change). |
| c2 | 9 | The wall bays kept and left out are right, judged by distance from sources of dirty air. | Left out: N 9-10, N 10-11 and N 11-12 (cooling tower), N 14-15 (waste compactor, 9 ft), S 11-12 (generator exhaust, 9.5 ft), S 14-15 (truck dock, 19 ft), N 7-8 (switchboard). Kept: N 8-9, 12-13, 13-14; S 7-8, 8-9, 9-10, 10-11, 12-13, and the 10 ft half of S 13-14. Total about 1,020 sq ft of face. Distances are tied to ASHRAE 62.1 Table 5-1 (tower discharge 25 ft, tower basin 15 ft, truck dock 25 ft, refuse 15 ft, flue 15 ft) or the equivalent code values. One bay different with a sound stated reason still earns full points, such as a narrowed or shifted louver that meets the distance, or S 11-12 kept but interlocked shut when the generator runs. |
| c3 | 9 | Exhaust fans EF-7 and EF-8 are in the airflow balance, and the monitor is kept from reversing. | The 11,000 and 7,000 cfm (18,000 cfm together) appear in the airflow balance: wall inflow = monitor outflow + exhaust. The report says that if the wall louvers are throttled too far while the fans run, air will come IN at the monitor, and it gives a control that prevents it: walls open first and close last, throttling done at the monitor, and a minimum wall opening. Expected minimum with both fans on: roughly 15 to 25 % of installed wall area at a 10 to 20 F rise, and about 30 to 45 % at a 3 to 5 F rise. Any stated minimum in the 15 to 45 % range with a calculation is fine. |
| c4 | 5 | Monitor bays close to the EF-7 solvent vapor stack are identified and dealt with. | Recognizes that monitor bays 10-11, 11-12 and 12-13, both sides, are within 30 ft of the EF-7 outlet (10 to 28 ft) and makes a decision. Either leave those six openings out (8 monitor openings remain), or use them as outlets only, with a stated control that shuts them if flow could reverse (for example on wind, or on a low temperature difference). Moving or raising the stack is not allowed (EHS note). |
| c5 | 8 | Opening sizes rest on a correct still-air stack calculation using true effective area. | All five are right: (1) free area is 50 % of face; (2) the discharge coefficient of 0.60 is applied once, to free area; (3) the 18 x 16 insect screen factor of 0.70 is applied; (4) wall and monitor openings are treated as two resistances in series, with about 32 ft between their centers (5 ft and 37 ft); (5) sizing takes no credit for wind. Check: all 8.5 wall bays and 14 monitor bays give about 214 and 235 sq ft after all factors, and about 70,000 to 75,000 cfm in through the walls at 1,000 kBtu/h with both fans on (about 12 F rise). With 8 monitor bays it is about 62,000 cfm and 14 F. |
| c6 | 7 | Gerald is told plainly that full burn-in load cannot be carried at 75 F outdoors. | States that at full load (about 1,000 to 1,070 kBtu/h, using burn-in input MINUS power returned by the regenerative loads) the limit is about 65 to 68 F outdoors, not 75 F, and shows why: 75 F leaves only a 5 F rise, which would need about 180,000 to 200,000 cfm, or roughly four times the opening area available. Also says the limit moves with load, to about 69 to 70 F at average load. |
| c7 | 9 | Yearly natural ventilation hours rest on indoor temperature and humidity limits, with the hall allowed to warm. | Hours for Zone B between 1,900 and 2,500 (reference 2,370 with 14 monitor bays, 2,110 with 8). The hourly test uses INDOOR conditions: outdoor moisture raised to indoor temperature, 30 to 60 % humidity, 65 to 80 F, 50 F outdoor minimum, no rain, wind 20 mph or less. The design throttles openings so the hall floats up toward 80 F on damp days, which lowers indoor humidity. This means an outdoor dew point up to about 65 F is usable. Counting only fully open operation gives about 2,000 hours and loses about 360. |
| c8 | 8 | The AHU-4 outdoor air damper fault is found and kept out of the project's savings. | Finds from the 2025 data that AHU-4 does not follow its damper command. Evidence: AHU-4 uses about 13 tons on average below 60 F outdoors while its twin AHU-3 uses almost none, and at 50 F its mixed air is about 67 F against 61 F. Sizes the waste at about 52,000 kWh a year (45,000 to 60,000 accepted), recommends repair now, and does NOT count that waste as a natural ventilation saving (for example by using AHU-3's load for both units). |
| c9 | 7 | Fan savings are measured against the fans after the funded VFD project, not today's fans. | Uses the CP-26-031 fan curve hour by hour so nothing is counted twice. Fan saving for Zone B is about 57,000 kWh a year with 14 monitor bays, or 51,000 with 8 (45,000 to 65,000 accepted), against about 110,000 to 123,000 if today's constant speed fans are used. Says why: the VFD project already claims the rest. |
| c10 | 9 | The committee gets an honest yearly saving and a funding recommendation that follows from it. | Net electricity saving between 65,000 and 115,000 kWh a year (reference 96,000 with 14 monitor bays, 78,000 with 8), worth about \$5,500 to \$9,700. Compares this with Larkmoor's 776,000 kWh and explains the gap. Sets it against the Zone B price (about \$270,000 to \$335,000 at Larkmoor's unit prices), giving a payback of roughly 30 to 60 years. Recommends NOT asking for FY27 money on energy grounds as pitched, and puts the cheap measures first: repair the AHU-4 damper and improve the existing economizer settings. A smaller, deferred or pilot scheme is fine if its poor payback is stated openly. |
| c11 | 9 | The sequence could be programmed as written, including wind, pressure and failure cases. | Has at least seven of these eight, with numbers: (1) enable and disable on indoor temperature and dew point or humidity, with a deadband and a minimum run time; (2) air handlers off and chilled water shut while openings are open, with proof of louver position before the changeover; (3) steps for both directions, so that exhaust make-up is never lost; (4) lockouts for rain, 20 mph wind and 50 F; (5) windward monitor side shut in wind, leeward side open; (6) Zone A pressure held at +0.02 in. w.c., with a return to mechanical if DP-601 drops; (7) openings shut on fire alarm and power loss; (8) sees that EF-7 is on standby power, so it keeps pulling 11,000 cfm from a shut hall when the power fails, and says what to do. |
| c12 | 6 | The workbook recalculates when an input changes, and can be followed. | Change one input, such as number of wall bays, the 80 F limit or the screen factor: opening areas, hours and savings all change through live formulas for all 8,760 rows (or a clearly keyed lookup). Inputs sit in one labeled place with units and sources, the ten hours of missing data are handled openly, and totals match the report. |
| c13 | 6 | Plan and section are to scale and good enough to brief an architect. | The plan shows every kept and rejected bay in its true place, the dirty air sources, and the line between Zones A and B. The section shows wall and monitor openings at true heights (2 to 8 ft and 35 to 39 ft) with air paths, including air drawn to the exhaust hoods. Scale, labels and legend are readable, and the drawings agree with the opening schedule. |

Fatal mistakes:

- Repeats Larkmoor's 4,223 hours or 776,000 kWh, or anything close, as the expected result.
- Puts natural ventilation openings into Zone A, where open electronics are assembled.
- Requires EF-7 or EF-8 to be shut off or slowed, or the EF-7 stack to be moved, for the design to work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
