# Design the Roza Slope compost aeration controls

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 19653

> **O\*NET task:** Design or develop automated control systems for environmental applications, such as waste processing, air quality, or water quality systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the automatic controls for a six-zone compost floor and its odor-control biofilter, and tell the site manager whether his summer loading plan will work. |
|:---|:---|
| Employer (invented) | Cowiche Creek Aeration, Yakima, WA |
| To hand over | Word control narrative, Excel design workbook and one-sheet 11x17 PDF P&ID |
| Time a person needs from scratch | **52 hours** (three estimates: 50, 52, 58) |
| Left for a person after the AI | **4 hours 28 minutes**, so 91.4% of a person's time is saved (three judges: 3 hours 46 minutes, 4 hours 28 minutes, 4 hours 43 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 62 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-2631-roza-slope** | Cowiche Creek Aeration, Yakima | Thursday, November 12, 2026
>
> **Ronald Hawkins** 7:42 AM  
> Roza Slope is yours. Floor, fan and biofilter are in and they've been running it by hand. I need the automatic control design finished end of day Tuesday so Liam can start code Wednesday.
>
> **Ronald Hawkins** 7:44 AM  
> Three files:
> 1. Control narrative, Word. Modes, loops, sequences, setpoints, alarms, failures, power loss and restart. Liam programs straight from it.
> 2. Design workbook, Excel, live formulas. Heat and airflow basis, hour-by-hour check of the floor and biofilter through the worst of the summer, loop tuning, setpoint and alarm list, cause and effect matrix, I/O list by slot.
> 3. P&ID, one 11x17 sheet, PDF.
>
> **Ronald Hawkins** 7:45 AM  
> Duane wants to know if he can load the way his plan shows. Answer goes on page one of the narrative, in plain language. That's the only page he'll read. The air agency can ask for the rest, so it has to hold up.
>
> **Liam Kelly** 7:51 AM  
> My PLC notes and the rack list are in the folder. Hardware's on the shelf. If something's short tell me what and which slot. I won't be guessing at numbers, so give me all of them.
>
> **Amy Alvarez** 7:58 AM  
> Field notes, as-built layout and the damper bump tests are in there. Also hourly logs from one batch of each mix and last summer's weather from the scale house. Those are raw off the logger.
>
> **Lori Moreno** 8:03 AM  
> Mei's narrative from 2417 is in there too. Keep those section headings so our jobs look alike. Agency order and Duane's email and plan are in the same folder.
>
> **Ronald Hawkins** 8:06 AM  
> No TBDs. Where you have to pick a number, pick it and say why in a line. We're using the equipment that's there. I'm on the road till Tuesday and won't be answering.
>
> ---
>
> **Folder**
> - `Order_2026-NSR-14.pdf`
> - `email_Whitfield_2026-11-09.eml`
> - `load_plan_summer_2027.xlsx`
> - `field_notes_2631_AA.docx`
> - `2631-01_layout_as_built_RevB.pdf`
> - `batch_log_B26-31_zone2.csv`
> - `batch_log_B26-34_zone5.csv`
> - `step_tests_dilution_damper.csv`
> - `weather_scalehouse_2026-06_to_08.csv`
> - `plc_notes_Liam.txt`
> - `panel_CP-1_hardware.xlsx`
> - `narrative_2417_Outlook_Rev2.docx`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2631-01\_layout\_as\_built\_RevB.pdf](inputs/2631-01_layout_as_built_RevB.pdf) · PDF, 34 KB
- [Order\_2026-NSR-14.pdf](inputs/Order_2026-NSR-14.pdf) · PDF, 6 KB · marked "simulated" for this repository
- [batch\_log\_B26-31\_zone2.csv](inputs/batch_log_B26-31_zone2.csv) · CSV table, 39 KB
- [batch\_log\_B26-34\_zone5.csv](inputs/batch_log_B26-34_zone5.csv) · CSV table, 39 KB
- [email\_Whitfield\_2026-11-09.eml](inputs/email_Whitfield_2026-11-09.eml) · email, 2 KB
- [field\_notes\_2631\_AA.docx](inputs/field_notes_2631_AA.docx) · Word document, 38 KB
- [load\_plan\_summer\_2027.xlsx](inputs/load_plan_summer_2027.xlsx) · Excel workbook, 8 KB
- [narrative\_2417\_Outlook\_Rev2.docx](inputs/narrative_2417_Outlook_Rev2.docx) · Word document, 37 KB
- [panel\_CP-1\_hardware.xlsx](inputs/panel_CP-1_hardware.xlsx) · Excel workbook, 7 KB
- [plc\_notes\_Liam.txt](inputs/plc_notes_Liam.txt) · text, 2 KB
- [step\_tests\_dilution\_damper.csv](inputs/step_tests_dilution_damper.csv) · CSV table, 61 KB
- [weather\_scalehouse\_2026-06\_to\_08.csv](inputs/weather_scalehouse_2026-06_to_08.csv) · CSV table, 65 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2631-02\_PID\_Rev0.pdf](output/2631-02_PID_Rev0.pdf) · PDF, 16 KB
- [2631\_Control\_Narrative\_Rev0.docx](output/2631_Control_Narrative_Rev0.docx) · Word document, 57 KB
- [2631\_Design\_Workbook\_Rev0.xlsx](output/2631_Design_Workbook_Rev0.xlsx) · Excel workbook, 8.8 MB

2631-02\_PID\_Rev0.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2631-02_PID_Rev0.pdf, page 1" width="420"></a>

2631\_Control\_Narrative\_Rev0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="2631_Control_Narrative_Rev0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ronald, the Roza Slope control narrative, design workbook and P&ID are done at Rev 0, with no TBDs.
>
> **Duane's answer: no, not the way the plan shows.** It works with two changes:
> 1. **Thursdays instead of Tuesdays, June 24 through August 12.** That is eight loads, \$5,120. Mondays don't move.
> 2. **The seven fruit piles from July 1 through July 22 held to 300 yd³.** That keeps 160 yd³ off the floor, about 40 of it culls.
>
> | June 14 to Aug 15, last summer's weather | As drawn | With changes |
> |---|---|---|
> | Hottest lance reading | 167 °F | 153 °F |
> | Hours the biofilter can't keep up | 508 | 139 |
>
> - **How close the call is:** with the logged heat taken at face value, the plan just squeaks by at 155 °F. I added 4% because that is the flow meter's error, and that alone puts it past 160. Thursdays with full piles reach 158, too close to Duane's 160 limit.
> - **Culls:** even on the new schedule, fruit landing between the Thursday load and 2 pm Friday will be past 72 hours by Monday. Page one tells Duane.
>
> **Liam:**
> - Analog inputs are short: 20 needed, 16 on the shelf. Buy one CCA-4131 for slot 9. It is \$180 to \$310 and takes a week.
> - Turn the DD-101 hub to spring open. One spare relay in slot 8 feeds its power.
> - I picked ranges for the outside temperature transmitter (-20 to 130 °F) and the spray flow meter (0 to 5 gpm). Match them to the labels.
>
> **Before June 1:**
> - **Media depth:** the bed is 3.70 ft, not the approved 4.0, so the controls stop at 14,200 acfm. Survey it again in May. The new loading still works at 3.55 ft.
> - **Next survey deadline:** the October survey expires October 20, 2027, so the next one can't wait on a late top-up.
> - **Humidity:** it is calculated, with no probe in the duct. The worst hour needs slightly more spray evaporation than Amy's test showed (21% against 19%). Check it with a wet-bulb on a dry day at start-up.
> - **Fan heat:** Amy's tests show none reaching the bed, so I carried none. The new loading still holds at 153 °F with all of it added.
>
> The "what if" table on the Results sheet is recorded from runs; the rest of that sheet is live. I left "prepared by" and "checked by" blank on the narrative and the drawing for you to fill in.
>
> Files are in output/:
> - 2631_Control_Narrative_Rev0.docx
> - 2631_Design_Workbook_Rev0.xlsx
> - 2631-02_PID_Rev0.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 46 minutes**. The design is thorough and mostly ready to program. But the owner is told the schedule is safer than it is, the air-sharing logic defeats itself, and a few numbers and tables would mislead the programmer.
  - Rerun the recommended schedule with shifted weather and a settled bed, then correct page one so the owner is warned piles could pass 160 °F, or trim the loading further. (1 hour 30 minutes)
  - Rewrite the air-sharing logic so each zone's original request is kept, letting the shortage state, its alarm and the ramp pause stay active while air is short. (45 minutes)
  - Recalculate the spray water needed for the recommended schedule, then correct the 21% figure, the 25% credit and the start-up check wherever they appear. (50 minutes)
  - Link the biofilter temperature loop's integral time in the workbook setpoint list to the right cell, so it reads 1.1 minutes instead of 6.33. (3 minutes)
  - Add the 12 missing alarms to the cause and effect matrix, matching the actions already given in the narrative's alarm table. (25 minutes)
  - Change the restart test so the panel's utility feed is cut along with the fan's, because the present test would look like a fan fault. (8 minutes)
  - Decide whether the horn sounds during a power loss and make the narrative and the matrix say the same. (5 minutes)
- **4 hours 28 minutes** (counts). The design is thorough and mostly ready to program. But the owner is promised a temperature margin that fails in slightly different weather, and the air-sharing logic cancels itself. The programmer would build that fault in exactly as written.
  - Rerun the recommended loading with weather shifted by a few days and a settled bed, then correct the owner's page: adjust the loads or warn him that 160 °F could be passed. (1 hour 40 minutes)
  - Rewrite the air-sharing logic so each zone's original request is kept, so the shortage alarm and ramp pause actually work; update the narrative's loop table to match. (60 minutes)
  - Recalculate how much spray water must evaporate in the worst hour, then correct the spray credit, its reasons, the humidity check and the start-up test wherever they appear. (50 minutes)
  - Add the 12 missing alarms to the cause and effect matrix, especially the lost lance point, failed zone sensor and disagreeing inlet sensors. (35 minutes)
  - Decide whether the horn sounds during a power loss and make the narrative and the matrix say the same. (10 minutes)
  - Correct the restart test so it also cuts the panel's utility feed; otherwise the panel sees a fan fault and will not restart by itself. (8 minutes)
  - Fix the wrong cell link in the workbook's setpoint list so the biofilter temperature loop shows 1.1 minutes, not 6.33. (5 minutes)
- **4 hours 43 minutes**. The design is thorough and the main answer to the owner is sound. But page one overstates his safety margin on pile heat, and the programmer would code air-sharing logic that cancels itself and meet conflicting or missing instructions.
  - Rerun the bad-weather and settled-bed cases, then correct page one, which wrongly tells the owner piles stayed under 155 °F, and say what to do if the bed settles. (1 hour 30 minutes)
  - Rewrite the air-sharing logic so each zone's original request is kept, otherwise the shortage signal, its alarm and the ramp pause disappear within a minute. (75 minutes)
  - Redo the spray water calculation for the recommended schedule, then correct the 21% figure, the 25% assumption and the pass mark wherever they appear. (60 minutes)
  - Add the 12 missing alarms to the cause and effect chart, especially the three sensor failures that change how the system runs. (35 minutes)
  - Change the restart test so it also cuts the panel's utility power, because opening only the fan switch looks like a fault and blocks automatic restart. (10 minutes)
  - Decide whether the horn sounds during a power loss and make the narrative and the chart say the same thing. (8 minutes)
  - Correct the workbook's biofilter temperature loop setting from 6.33 to 1.1 minutes by linking the cell to the right row. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The owner is told the new schedule stayed under 155 °F in every worse case tried. Shifting the weather two days gives 156.5 °F. With the bed settled to 3.55 ft as well, it gives 164 °F, over his 160 limit. He gets no warning. *(reasoning or advice)*
2. The logic for sharing air when the biofilter is full erases its own signal. Each zone's request is overwritten with the reduced flow, so a minute later the shortage seems gone. The TIGHT AIR state, its alarm and the ramp pause would rarely act. *(does not work)*
3. The workbook's setpoint list gives the biofilter inlet temperature loop an integral time of 6.33 minutes. It should be 1.1. The cell links to the wrong row, and the value is outside its own allowed range of 0.5 to 5.0. *(fact or figure)*
4. The spray water needed is understated. The message says the worst hour must evaporate 21% of the spray, slightly above the 19% tested. That figure is from the rejected plan, and a consistent balance gives about 34%, above the 25% the controls assume. *(fact or figure)*
5. The start-up test for automatic restart opens only the fan's disconnect. The panel would read that as a fan fault and wait for a manual reset. The test must also cut the panel's utility feed so it sees a real power loss. *(does not work)*
6. The narrative says the cause and effect matrix shows every output against every cause, but 12 of the 40 alarms have no row. Three of those change how the system controls: lost lance point, failed zone sensor and disagreeing inlet sensors. *(missing)*

Slips that would do no harm:

1. The two documents disagree on the horn during a power loss. The narrative turns it on whenever the fan is down, and the matrix leaves it off. The programmer has to guess which is meant. *(fact or figure)*

The verdict: A thorough, well-reasoned design that rightly rejects the owner's loading plan and gives the programmer nearly every number. But it overstates the new schedule's safety margin, and its air-sharing logic, one tuning value, the spray figure and the restart test need fixing before coding.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It gives the owner a clear, hour-by-hour-tested no with a workable schedule, and gives the programmer nearly every number needed. | Gives the owner a plain "no, but with these two changes yes", backed by a live hour-by-hour model and near-complete programming detail. | It gives the owner a clear no with a dated loading fix, backed by a live hour-by-hour model and nearly every number the programmer needs. |
| What holds it back | The air-sharing logic erases its own shortage signal, and the owner is told the temperature margin is safer than it is. | The air-sharing logic cancels its own shortage signal, and the owner is told the new schedule is safer than testing supports. | The air-sharing logic cancels its own shortage signal, and the owner is told the new schedule holds in every worse case when it has little margin. |
| Why this grade | All three documents are complete, specific and usable, and the main answer is right and well tested. The air-sharing fault, one wrong setpoint and an overconfident margin need correcting, but most professionals would deliver less in this time. | All three files are complete and usable, with a correct loading answer and deeper checking than most engineers manage in the time. The logic flaw, overconfident temperature claim and wrong tuning cell need correcting, but are contained fixes. | All three documents are complete and usable, and they catch the shallow filter bed and the missing input card. Some control logic, one tuning value and an overconfident safety claim need correcting, but these are contained revisions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the hourly floor/biofilter model in Python from the workbook's heat curve, weather and schedule: matches exactly (as drawn 166.6 °F and 508 h; recommended 152.5 °F and 139 h)
- Re-ran the recorded what-if table (heat x1.00 and x1.08, 3.55 ft, fan heat, weather +/-7 and 14 days, 103 °F): the recorded values reproduce
- Ran the recommended schedule with weather shifts that are not whole weeks, and with the bed at 3.55 ft, in Python and by recalculating the workbook in LibreOffice: it goes over 155 °F and in places over 160 °F
- Simulated the section 4 and 6.1 control logic minute by minute, including the tracking rule: temperatures stay near 154-155 °F, but the TIGHT AIR state almost never registers
- Media volume, 45 s flow, 14,200 acfm limit and 3.55 ft figure: correct
- Psychrometric check values and bump-test gains and time constants: correct
- Oxygen tube volumes, dwell times and 27.7 min round: correct
- I/O count against the hardware list (20 AI against 16, 12 RTD, 8 AO, 8 DI, 14 relays): correct, and slot 9 purchase is right
- Schedule dates, 20 full days on air, eight Thursdays, \$5,120, 160 yd³ and the \$1,920 option: correct, no zone overlaps
- Setpoints and Alarms sheets against narrative sections 6 and 7: consistent
- P&ID page image: readable, and tags agree with the narrative and I/O list
- Cause and effect matrix against the 40-alarm list: 12 alarms are missing
- Section 7.5 start-up tests against the section 8.2 and A-01/A-02 restart logic: one test contradicts the logic

Inspector 2:

- Recalculated the whole workbook in LibreOffice: no cell differs from the saved values and there are no error cells.
- Wrote a separate hour-by-hour floor and biofilter model. As drawn it gives 165.6 °F and 504 h short; recommended gives 152.5 °F and 137 h. The workbook has 166.6/508 and 152.5/139, so the main answer to Duane holds.
- Re-ran the what-if cases (heat 1.00 and 1.08, 3.55 ft bed, fan heat, weather shifts, 103 °F inlet, Wednesday loads, full piles, the \$1,920 option): all agree with the recorded table to within about 1 °F.
- Checked loading dates, weekdays, 20 full days, zone overlaps, 8 x \$640, 160 yd³ held back, about 40 yd³ of culls and the 72-hour cull window: all correct.
- Checked media volume (11,100 ft³), 14,800 and 14,200 acfm limits, 46.9 s residence time and the 3.55 ft case: correct.
- Checked bump-test gains, dead time and time constant, the fan-heat conclusion, and loop actions against Liam's PID block: correct.
- Counted I/O against the hardware list (12 RTD, 20 AI, 8 AO, 8 DI, 14 relays): correct, one analog input card short.
- Checked oxygen sample dwell times and round time: correct.
- Compared setpoints in narrative section 6 with the workbook Setpoints sheet: one mismatch, SP-61.
- Compared the cause and effect matrix with the 40-alarm list: 12 alarms are missing.
- Simulated the TIGHT AIR logic minute by minute as written: the state never turns on.
- Viewed the P&ID at high resolution: legible, with tap and instrument order matching the field notes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. UNITS: 1 kW = 3,412 Btu/h. Site pressure at 1,050 ft is about 97.6 kPa (14.15 psia). BIOFILTER LIMIT: 12 survey depths average 3.70 ft; 60 x 50 x 3.70 = 11,100 ft3; /45 s x 60 = 14,800 acfm. Reference controls use 102 F and 14,060 acfm (95 %). Fan table: 60 Hz gives 15,700 acfm, so the fan can exceed the limit; the cap is reached near 56 Hz and 14,060 acfm near 54 Hz. HEAT CAPACITY: saturated air at 104 F holds 171 kJ per kg dry air and at 102 F 162. Dry air flow is 7.0 kg/s at 14,800 acfm and 6.7 kg/s at the reference setting. Capacity = dry air flow x (inlet enthalpy - outside enthalpy). Humid spell, July 19 and 20: outside enthalpy peaks at about 68 and averages about 61 kJ/kg. Raw-limit capacity is about 722 kW in the single worst hour and 770 kW as a day average; with reference margins 630 and 675 kW. Hottest day, July 30: raw 788 kW worst hour and 861 kW day average; with margins 692 and 762 kW. Typical July day with margins: about 780 to 815 kW. Fan heat (about 20 kW) may be subtracted or ignored. Enthalpy datum differences do not matter; compare capacities. HEAT RELEASE: heat removed = dry air flow x (saturated exhaust enthalpy - outside enthalpy), plus heat stored as the pile warms (about 0.35 kWh per K per yd3). Daily averages, kW per yd3, for day 0 = first 24 hours. GF: day 1 0.6, day 2 0.9, days 3 and 4 0.95, day 5 0.8, day 6 0.6, day 7 0.47, day 8 0.37, day 10 0.24, day 14 0.14, day 19 0.11. DS: day 1 0.3, day 2 0.5, days 3 and 4 0.57, day 5 0.54, day 7 0.4, day 9 0.31, day 12 0.22, day 19 0.13. A 325 yd3 GF pile peaks near 310 kW. LOADING: daily average heat from all six zones peaks near 855 kW on July 2 and reaches 820 to 850 kW each week of the two-GF run under the plan as drawn. That is above capacity with margins on 14 days even on original dates, and far above the 675 kW available in humid weather. Hourly simulation with the humid spell on peak days takes piles to 170 to 175 F. On the original calendar dates with perfect control it only just holds, at about 156 F. Run exactly at the raw limits with no instrument margin it also scrapes through, which is not a sound basis with a +/-4 % flow meter. A Wednesday second load still reaches about 170 F. A Thursday second load in the two-GF weeks lowers the peak to about 800 kW. With older piles allowed to warm by day, the hottest reading stays at about 154 to 157 F at every weather alignment tested. Spare capacity is small: 5 % more pile heat uses it up, so a candid warning to that effect is correct. Friday also works. Cutting both GF piles by about 15 % works on heat but Duane cannot turn trucks away. Restoring media to 4.0 ft adds 8 %, does not make the plan safe, and cannot happen before October 2027. New second-load dates: June 24, July 1, 8, 15, 22 and, through the 20-day rule, July 29, August 5 and 12: 8 x \$640 = \$5,120. A worker who also moves GF/DS weeks for added caution is acceptable if it is explained. PATHOGEN HOLD: gap between hottest and coolest sensor is about 8 F plus 4.5 F per cfm of outside air per yd3. A peak GF pile held at 154 F needs about 1,330 acfm hot, with a gap near 19 F, so the cool side is about 135 F. Held at 140 F it needs about 1,850 acfm, with a gap near 26 F and the cool side at about 114 F. Hold is done at about day 4.5 in the reference run. OXYGEN MINIMUM: compost releases about 14 MJ per kg of oxygen used. A peak GF pile needs about 550 acfm hot for 10 % oxygen and 670 acfm for 12 %. SPRAY: evaporation needed is about 0.1 gpm on a humid afternoon and 0.4 gpm on the hottest dry one, against 1.0 gpm fitted, so it must cycle. At typical night temperatures and below the mix is already fog. Without spray the biofilter can accept no pile heat at 102 F once outside air reaches that temperature, so the fallback is minimum zone air, a text and a deviation report. Humidity is best calculated, since ordinary RH probes are unreliable in near-saturated air. TUNING: reset about 65 s = 1.1 min. With closed-loop time equal to the time constant, gain is 0.9 % per F for test A (2.3 in Liam's units with a 250 F span) and 2.1 % per F for test C (5.3). Slower, lower gains are acceptable if explained. Any recognized tuning method is acceptable. I/O: analog inputs are 6 zone flows, 6 zone damper positions, DD-101 position, biofilter flow, header static, bed pressure drop, outside temperature, outside humidity, oxygen and spray flow = 20. RTDs 6 + 2 + 4 = 12. Analog outputs 6 + 1 + 1 = 8. Discrete inputs about 8 of 16, relay outputs about 13 of 16. Lance temperatures come by network and use no card. SAMPLING: 0.170 in. bore holds about 4.5 mL per ft. Three-volume purges total about 16 min for six zones; with a minute or so each to settle and read, a cycle takes about 20 to 40 min.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Latent heat. Pile exhaust at 140 to 155 F is saturated, so most of its heat is water vapor. The files give only temperatures and flows; the worker must know to use moist-air enthalpy. Each pound of exhaust needs roughly 3 to 5 pounds of outside air. A temperature-only balance is wrong by several times. It also follows that biofilter airflow depends on total heat and outside air, so a hotter pile target saves zone air but gives no relief to the biofilter.
- Worst weather is not the hottest day. July 18 to 21, 2026 was humid and has the highest wet bulb; July 30 was hottest but dry (weather file). Run on their original dates, the humid days miss the heaviest loads in the plan and the Monday and Tuesday plan appears just to scrape through. Moved a day or two either way it fails, so a professional tests the spell against the peak load days.
- The loading plan, the 20-day rule and the biofilter limit do not fit together. Two GF piles a day apart peak together (plan, batch logs, field notes, order). Splitting them to Monday and Thursday works, but the 20 full days in Duane's email push the following three weeks' second loads as well.
- The pathogen rule pulls against cooling. Air is drawn down, so the 1 ft sensors run 15 to 26 F cooler than the 7 ft sensors, and more so at high airflow. In log B26-31 the operator held about 140 F and the pile did not complete 72 hours until about day 12. In B26-34, held near 150 F, it passed about day 5. The target must be set on the hot side with the cold side watched.
- Damper response differs by more than four times between the cool-morning and hot-afternoon tests, through damper position and through fog forming in the duct. Tuning on the afternoon test would make the loop swing on a cool morning. Opening dilution also drops header suction and zone flow in the test data, so the fan must hold header pressure.
- The old narrative stops the fan and closes all dampers on high-high biofilter temperature. Here that would stop collection from young piles (order 2.1), cut off oxygen, risk the 72-hour hold and leave a hot slug for restart. A professional keeps the fan running, cuts zone air and opens dilution.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 5 | Biofilter airflow limit uses the measured media depth and is enforced on measured flow | Mean surveyed depth 3.7 ft gives 11,100 ft3; divided by 45 s gives a limit of 14,800 actual cfm. The controls hold flow below that, at a stated figure between about 13,600 and 14,600 acfm to allow for the +/-4 % flow meter, acting on the biofilter flow meter and not only on a fan speed limit. |
| c2 | 10 | Biofilter heat capacity is worked from moist-air enthalpy, including water vapor heat | The workbook uses enthalpy (heat including water vapor) for pile exhaust, outside air and inlet mixture. At the raw limits (14,800 acfm, 104 F) capacity is about 730 kW (2.5 million Btu/h) in the worst humid afternoon hour, and about 640 kW (2.2 million Btu/h) with margins near 102 F and 14,060 acfm. Within 10 % for the margins the worker chose. |
| c3 | 7 | Worst weather is chosen by humidity and heat together, and tested against the heaviest loading days | Names the humid spell of July 18 to 21, 2026 (about 94 F at 36 % RH, wet bulb about 71 to 73 F) as worst, not July 30 (108 F, 11 % RH, wet bulb about 68 F). Also tests that spell against the heaviest heat days of the plan, because weather will not repeat on the same dates in 2027. |
| c4 | 8 | Heat given off by each mix, by pile age, is correctly derived from the batch logs | A day-by-day curve for each mix. GF peaks at about 0.95 kW per yd3 (3,200 Btu/h) around days 3 to 5, falling to about 0.4 by day 8 and 0.1 to 0.15 after day 13. DS peaks at about 0.57 kW per yd3 (1,950 Btu/h) around days 3 to 5. Peaks within 12 %. Logged hot cfm is converted to dry air at duct temperature. |
| c5 | 12 | Page one gives Duane a correct yes or no, the change needed and the weeks | No, not in the five weeks with two GF piles (loads of June 21, June 28, July 5, July 12, July 19). Move the second load to Thursday (Friday is acceptable). Because each pile needs 20 full days, the second loads of July 26, August 2 and August 9 weeks must also slip. That is 8 overtime days, \$5,120. Plain language, backed by the workbook. |
| c6 | 9 | When the biofilter is at its limit, controls cut zone air in a sensible order and catch up later | At the flow cap with inlet temperature at setpoint, zone airflow is cut; the fan is not sped up. Piles past their 72 hours are cut first, never below an oxygen minimum (about 550 to 750 acfm hot for a peak GF pile). Those piles warm by day and are cooled at night, all staying under 160 F. The hourly check shows this. |
| c7 | 9 | Temperature target during the 72-hour pathogen hold keeps the coolest sensor above 131 F | During the hold the hottest part of the pile is run at about 150 to 157 F, justified by the logged gap between the 7 ft and 1 ft sensors (about 15 to 26 F, wider at higher airflow). The timer uses every sensor, resets on any reading below 131 F, and stronger cooling (about 130 to 145 F) starts only after 72 hours pass. |
| c8 | 7 | Dilution damper loop tuning follows the bump tests and Liam's units | Response per 1 % of damper: about -0.90 F (test A), -0.19 F (B), -0.38 F (C); time constant about 65 s, dead time 15 to 20 s. Direct action. Gain changes with damper position or condition, or one gain safe for test A. Converted to Liam's unitless gain (multiply %/F by 2.5): roughly 1.0 to 2.5 for A, 2.4 to 5.5 for C. Reset about 1.1 min. |
| c9 | 6 | Spray runs only when it can help, with freeze and lost-water actions | All three: (1) spray runs only when the calculated mix is below saturation, as in warm dry hours, and stays off when the mix is already fog; (2) spray locks out near freezing, about 34 to 40 F outside, with the line drained; (3) losing spray water in hot weather cuts zone air, since dilution with hot dry air cannot hold 104 F. |
| c10 | 8 | Failure and restart actions protect both the piles and the biofilter | High-high biofilter inlet temperature opens dilution, cuts zones to the oxygen minimum, sends a text and keeps the fan running with no bypass. DD-101 springs open. After fan or power loss, zone dampers are driven shut or to minimum, the fan restarts with dilution open, and zones return in steps with inlet temperature checked between steps. |
| c11 | 4 | I/O list finds the analog input shortage and fixes it in the open slot | Every listed device is assigned to a slot and channel. 20 analog inputs are needed against 16 on the shelf, so one more 8-channel analog input card (CCA-4131) goes in slot 9. RTD inputs (12 of 12) and analog outputs (8 of 8) are shown as full. |
| c12 | 3 | Oxygen sampling sequence is timed from tube length and fits inside an hour | Purge time is worked from tube volume: about 0.5 L in Zone 1 tubing to 1.5 L in Zone 6, plus 0.35 L, at 1.5 L/min. Three volumes take about 1.5 min (Zone 1) to 3.8 min (Zone 6). With settling and reading time, all zones are sampled within 60 minutes. |
| c13 | 7 | P&ID is one readable 11x17 sheet that matches the narrative and I/O list | Shows six zones, header, dilution tee ahead of the fan, fan, spray, biofilter and oxygen sampling. Instruments have standard bubbles and tags, control loops are drawn from sensor through controller to damper or fan, fail positions are marked, and tags match the other two files. Lines do not cross text; it reads clearly printed at 11x17. |
| c14 | 5 | A programmer could code every mode and loop from the narrative without asking a question | Each loop (zone flow, header pressure or fan, inlet temperature, flow cap, spray) gives measured value, output, action, setpoint, limits, tuning and what happens on override or bad signal. Modes and batch stages have numeric entry and exit conditions. No TBDs, and numbers agree with the workbook. |

Fatal mistakes:

- Tells Duane the Monday and Tuesday plan is fine as shown all summer, with no change or restriction.
- Vents or bypasses air from piles under 14 days around the biofilter as a control action, which the agency order forbids.
- The control scheme has no automatic limit on biofilter airflow or no control of biofilter inlet temperature.
- The narrative, the workbook or the P&ID is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
