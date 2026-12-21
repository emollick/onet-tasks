# Design controls for a groundwater treatment system

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 19653

> **O\*NET task:** Design or develop automated control systems for environmental applications, such as waste processing, air quality, or water quality systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the I/O list, setpoint and alarm schedule, cause and effect matrix, and control narrative for an automated system that cleans fuel-contaminated groundwater. |
|:---|:---|
| Employer (invented) | Kahiltna Environmental Group, Inc., Anchorage, AK |
| To hand over | Excel controls workbook and Word control narrative |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 34) |
| Left for a person after the AI | **50 minutes**, so 97.4% of a person's time is saved (three judges: 50 minutes, 50 minutes, 60 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **KAHILTNA ENVIRONMENTAL GROUP, INC.**  
> **MEMO**
>
> **To:** Jin Turner, Mechatronics Engineer  
> **From:** Wanda Nguyen, Controls Group Lead  
> **Date:** Monday, September 14, 2026  
> **Subject:** 26-0417 Post Road groundwater treatment system, controls design package
>
> Jin,
>
> Please put together the controls design package for the Post Road groundwater treatment system. The P&IDs and design basis were issued for controls design on August 28. Beatriz Herrera will build the panel and write the PLC program from your package, so it has to be complete enough for her to work from without calling us.
>
> I need two files:
>
> 1. **Excel workbook** with the I/O list (slot and point assigned, spares shown), the setpoint and alarm schedule, the cause and effect matrix, and a sheet with your setpoint calculations.
> 2. **Control narrative** in Word.
>
> Follow KEG-CS-410 for layout, tags, delays and priorities. Mark both files Rev 0, issued for panel design.
>
> What you have:
>
> - P&ID I-101 and I-102, Rev B
> - Process design basis, Rev B (Danielle Andrews)
> - Equipment and instrument list, Rev B (Vernon Rios)
> - Well pump and sensor settings (Selam Mendez)
> - Tamarack operating data for the air stripper
> - KEG-CS-410, Rev 3
> - Noah Gonzales's email on what operations wants. I agree with all of it, so build it in.
>
> The design basis gives limits for the tank and stripper sump levels, not finished setpoints. Pick the working levels, show that they meet the limits, and give the float heights the installer needs. Where the documents leave a choice to you, make it and say why in the basis column.
>
> Vernon is handling the panel wiring, area classification and intrinsically safe barriers. You don't need to write any PLC code.
>
> I need both files by end of day Thursday, September 17. Danielle and Noah will read them Friday, and they go to Beatriz on Monday the 21st.
>
> Wanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Equipment\_and\_Instrument\_List\_RevB.xlsx](inputs/Equipment_and_Instrument_List_RevB.xlsx) · Excel workbook, 11 KB
- [Gonzales\_Operations\_Requests\_2026-09-10.eml](inputs/Gonzales_Operations_Requests_2026-09-10.eml) · email, 2 KB
- [KEG-CS-410\_Controls\_Standard\_Rev3.pdf](inputs/KEG-CS-410_Controls_Standard_Rev3.pdf) · PDF, 8 KB
- [PID\_I-101\_I-102\_RevB.pdf](inputs/PID_I-101_I-102_RevB.pdf) · PDF, 16 KB
- [Process\_Design\_Basis\_RevB.docx](inputs/Process_Design_Basis_RevB.docx) · Word document, 40 KB
- [Tamarack\_TLP-4-600\_Operating\_Data.pdf](inputs/Tamarack_TLP-4-600_Operating_Data.pdf) · PDF, 5 KB
- [Well\_Pump\_and\_Sensor\_Settings.xlsx](inputs/Well_Pump_and_Sensor_Settings.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417\_Control\_Narrative\_Rev0.docx](output/26-0417_Control_Narrative_Rev0.docx) · Word document, 202 KB
- [26-0417\_Controls\_Workbook\_Rev0.xlsx](output/26-0417_Controls_Workbook_Rev0.xlsx) · Excel workbook, 213 KB

26-0417\_Control\_Narrative\_Rev0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0417_Control_Narrative_Rev0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-0417_Control_Narrative_Rev0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Wanda,
>
> The Post Road controls package is ready for Danielle and Noah's Friday review. It is two files, both marked Rev 0, issued for panel design. I left the prepared-by and checked-by lines blank for signatures.
>
> **Working levels and float heights**
>
> | Location | Working levels | Float height |
> |---|---|---|
> | T-201 | Batch 1.50 to 3.50 ft; wells hold at 5.75 ft | LSHH-201 at 6 ft 3 in above the tank floor |
> | AS-301 sump | P-301 stops at 7.0 in, setpoint 9.5 in; transfer pumps hold at 12.0 in | LSHH-301 at 20 in above the sump floor |
>
> - **T-201:** The worst case is 1.2 batch starts an hour. The float leaves 11.2 minutes to overflow. A 15-minute bag change does not stop the wells.
> - **Sump:** When the blower stops, the trays drain and raise the sump 6.8 in. I kept the levels low so that a power bump does not trip the float and block the restart.
>
> **I/O:** There are 67 points used and 25 spares on eight modules. FIT-102 is scaled 0-50 gpm, unlike the other two well meters.
>
> **Departures from KEG-CS-410, for you to accept**
> - If EF-901 fails to run, it alarms but keeps its run command.
> - The discharge rate trip has no added delay, because the one-minute average already is one.
> - The pH trip waits 120 s instead of 5 s.
>
> **Questions**
>
> For Noah:
> 1. Should the dialer call if both transfer pumps stay in OFF for more than 60 minutes? I built it as he asked, with no call. If they are forgotten after a bag change, the site could stay down until the next visit.
> 2. Is a daytime-only call right for a frozen well line? I made it priority 2 because the other wells keep running.
>
> For Danielle:
>
> 3. Is a 5-minute blower run-on acceptable at 38 degF? Tamarack asks for 10, but the design basis wants the blower off to slow freezing.
> 4. What is P-301's shutoff head? Below about 92 ft it can never reach the 40 psig trip.
>
> For Vernon:
>
> 5. Can JS-901 trip in 2 s or less? If it is slower, a power bump could latch motor failures.
> 6. Is the top of the LSHH-301 cage piped to the sump air space? If it is open to the room, the float will trip falsely.
> 7. Does the methane-calibrated gas detector need a correction for petroleum vapor?
>
> None of these stops Beatriz from starting. The P-301 and H-401 loop tuning and P-301's 56 Hz top speed are calculated starting values to trim at start-up.
>
> Files are in output/:
> - 26-0417_Controls_Workbook_Rev0.xlsx
> - 26-0417_Control_Narrative_Rev0.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 2 | 0 |
| Without it | 35 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The package is complete, and its levels and settings meet the limits. But one added rule, programmed as written, would shut the plant down during ordinary stops and briefly stop the exhaust fan during a gas emergency.
  - Rewrite the short power-dip rule so stops ordered by the controller never count as a power failure, and the exhaust fan keeps running during a gas alarm, in both files. (25 minutes)
  - Split the blower's "fail to start or stop" entry into two, so failing to stop only raises an alarm, and match the setpoint list and narrative. (10 minutes)
- **35 minutes** (counts). The package is complete and its settings meet the limits. But one added rule, programmed as written, would shut the plant down on a full tank and switch off the exhaust fan during a gas emergency.
  - Rewrite the short power-dip rule in both files so stops ordered by the controller never count as a power failure, and the gas exhaust fan keeps running. (25 minutes)
  - Split the blower "fail to start or stop" row into two, so the programmer knows which failure stops equipment and which only raises an alarm. (10 minutes)
- **45 minutes**. The package is thorough and its settings meet the limits. But the programmer would build the power-dip rule as written, so an ordinary full tank could shut down the plant and a gas alarm could stop the safety fan.
  - Rewrite the short power-dip rule in both files so stops ordered by the controller never count as a power failure, and a gas trip never switches off the exhaust fan. (30 minutes)
  - Split the blower's "fail to start or stop" entry into two, stating what each failure stops, and match the setpoint list and narrative. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The added power-dip rule treats any two motors stopping within a second as a power failure, even when the controller stopped them itself. A full tank, leak or shut-down would also stop the blower, and a gas trip would stop the exhaust fan that must keep running. *(reasoning or advice)*

Slips that would do no harm:

1. The cause and effect row for the blower failing to start or stop contradicts itself. It marks pumps, blower and heater as stopped and latched, but its note says failing to stop only raises an alarm. The two failures need separate rows. *(reasoning or advice)*
2. The calculation sheet says its checks update when a setpoint changes, but the simulated peak sump level (11.3 in) and the 120-second pH delay are typed in. Those two checks would still show OK after a change, and the simulation is not included. *(does not work)*

The verdict: A thorough, well-sourced package: the input/output list, levels, float heights and trips meet the design limits. One added rule for brief power dips must be fixed before programming, because it would mistake ordinary stops for power failures and could switch off the gas exhaust fan.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Tank and sump levels, float heights and trips are worked out from the source documents, checked against every limit, and explained line by line. | Working levels and float heights are calculated, checked against every limit and tied to source, so the plant can restart itself after a power failure. | Tank and sump levels are worked out from the source limits, shown to meet them, and turned into float heights an installer can set. |
| What holds it back | The added power-dip rule mistakes ordinary commanded stops for power failures, so it could stop the blower and, during a gas trip, the exhaust fan. | The added power-dip rule mistakes the controller's own stops for a power failure, and could briefly stop the exhaust fan during a gas trip. | The added power-dip rule mistakes the controller's own stops for power failures, which could shut off the exhaust fan during a gas trip. |
| Why this grade | The package is complete, traceable and nearly ready to build from, and it avoids the traps in the source documents. One self-added power-dip rule is unsafe as written and must be corrected before programming, though the fix is small. | A complete, well-reasoned package that a panel builder could largely work from, with the difficult level calculations right. One added rule is unsafe as written and must be corrected before programming, but the fix is small. | The package is thorough, well calculated and nearly ready to build from. But one rule nobody asked for would cause false shutdowns and could stop the gas exhaust fan, so it must be corrected before programming. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The package is complete and well worked out, but programmed as written, a routine full tank would shut down the whole plant, and a gas trip would briefly stop the exhaust fan. One early warning would also rarely sound.
  - Rewrite the short power dip rule so stops ordered by the controller never trigger it, in the narrative, setpoint schedule and cause and effect matrix. (30 minutes)
  - Give the warning that the stripper discharge pump is falling behind a lower level or different trigger, so it sounds before the transfer pumps pause, and update both files. (20 minutes)
- **50 minutes** (counts). The package is complete, well reasoned and nearly ready to build from. But programmed as written, a routine full tank could shut down and restart the whole plant, and one early warning would usually stay silent.
  - Rewrite the short power dip rule so motors the controller stops itself never count as a dip, in the narrative, setpoint schedule and cause and effect sheet. (30 minutes)
  - Give the early warning for a weak stripper discharge pump its own trigger, such as a lower level or repeated holds, and update both files to match. (20 minutes)
- **60 minutes**. The package is complete and its levels are well supported. But as written, a gas alarm stop could briefly switch off the exhaust fan, and one early warning would rarely sound. The programmer would build both faults in.
  - Rewrite the short power dip rule so stops ordered by the controller never trigger it, and correct it in the narrative, setpoint schedule and cause and effect matrix. (35 minutes)
  - Give the stripper sump high alarm a trigger that works before or when the transfer pumps are held, and update the schedule, matrix and narrative. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The short power dip rule also fires when the controller itself stops two or more motors together, such as when the tank is full or on a gas trip. It would then shut everything down, including the blower and exhaust fan, and restart. Commanded stops must be excluded. *(does not work)*
2. The early warning that the stripper discharge pump is falling behind uses the same 12-inch level as the transfer pump hold, but waits longer. The hold usually lowers the level first, so moderate shortfalls give no warning. It needs a lower level or a different trigger. *(does not work)*

The verdict: A thorough, consistent package: the input/output list, tank and sump levels, float heights and trips meet the limits. Two pieces of logic need fixing before programming: the power-dip rule mistakes ordinary stops for power failures, and one early-warning alarm will often stay silent.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Tank and sump levels are worked out with live checks, so a routine power bump cannot flood the float and block the automatic restart. | Working levels and float heights are worked out with live checks, so a power bump does not flood the stripper sump or block the automatic restart. | Working levels and float heights are fully calculated against every limit, including drained tray water, so a power bump does not block restart. |
| What holds it back | The added short-dip rule mistakes the controller's own multi-motor stops for power failures, shutting down the blower and briefly the exhaust fan. | The added power-dip rule mistakes commanded multi-motor stops for power failures, so a gas trip could briefly drop the exhaust fan. | The added short-dip rule mistakes ordinary commanded stops for power failures, so a full tank or gas trip would drop everything, including the exhaust fan. |
| Why this grade | The package is complete, consistent and carefully calculated, and the programmer could build from most of it directly. One added power-dip rule and one alarm level need correcting, but both are short fixes at review. | Complete, consistent and traceable enough to build from, with sensible levels and useful questions. One added rule would misfire on ordinary stops and gas trips, and one warning rarely sounds; both are short fixes at Friday's review. | A complete, traceable package the programmer could largely build from, with sound levels and every operations request covered. One self-added power-dip rule would misfire and one early warning is weak; both need a short correction before programming. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I/O count rebuilt from P&ID details A to D and both lists: 37 DI, 12 DO, 16 AI, 2 AO = 67 used, 25 spare on 8 modules. Matches. Slot order, duplex split and 20 % spares are met.
- Well settings, sensor-to-depth conversion and mA formulas, including FIT-102 at 0-50 gpm: all correct.
- T-201: 376 gal/ft, 450 gal smallest batch, 1.2 starts/h at worst, 11.2 min from float to overflow, 5.18 ft after a bag change: all correct.
- Sump: 9.35 gal/in, 6.84 in tray drain, 19.6 in after a blower stop, 27.4 in after a float trip against the 28 in limit: all correct.
- Off-gas: 45 degF saturated air reaches 50 % RH at 64.0 degF, plus 5 = 69 degF. 4.6 kW needed from a 6 kW heater. Correct.
- P-301 level loop simulated independently for 80, 90 and 100 ft shutoff head: peak 10.3 to 11.1 in, under the 12.0 in hold, in line with the stated 11.3 in.
- Setpoints, delays, latches and priorities compared across the schedule, cause and effect matrix, narrative and message: values agree.
- Gonzales's requests and the design basis section 3 to 5 requirements traced to setpoint rows: all are covered.
- Short-dip rule (SP-064) walked through normal multi-motor stops: it gives false power-failure trips.
- Sump high alarm (SP-034) timed against the transfer hold (SP-032): the alarm does not fire for most P-301 shortfalls.

Inspector 2:

- I/O count rebuilt from the equipment list and P&IDs: 37 DI, 12 DO, 16 AI, 2 AO = 67 used, 25 spare, 8 modules. Matches the workbook; slot order and A/B split are right.
- Well level setpoints and mA values recalculated from sensor depths, including the 0-50 gpm range on FIT-102: all correct.
- T-201 recalculated: 376 gal/ft, worst case at 30 gpm, 450 gal minimum band, 1.2 starts/h, float gives 11.2 min, level after a bag change 5.18 ft: all correct.
- AS-301 sump recalculated: 9.35 gal/in, 6.84 in tray drain, 19.6 in after a power failure, 27.4 in after a float trip: all inside the vendor limits.
- Off-gas reheat recalculated: 50 % RH at 64 degF, setpoint 69 degF, 4.6 kW needed: correct.
- Every SP-numbered value in the narrative compared with the Setpoints sheet: all agree.
- Delays, priorities, latching and lost-signal actions checked against KEG-CS-410, the design basis, Tamarack data and the Gonzales email: no wrong entry found.
- Short-dip rule SP-064 traced as written against commanded stops of several motors: it fires falsely on tank full, gas trip, leak trip and system OFF.
- Looked at the workbook page images I/O List, Cause and Effect and Calculations, and the narrative level figure: readable and consistent with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. I/O count: 37 DI, 12 DO, 16 AI, 2 AO = 67 used points, from the equipment, instrument and panel sheets (PI-201 is local, MCR-900 and UH-901 are not PLC points). With at least 20% spares of each type: 3 x 5069-IB16 (48 points, 11 spare), 1 x 5069-OW16 (4 spare), 3 x 5069-IF8 (24 channels, 8 spare), 1 x 5069-OF4 (2 spare). Slots 1-3 DI, 4 DO, 5-7 AI, 8 AO. P-201A and P-201B inputs are on different DI modules.
   - The work **agrees**
2. Well level setpoints in ft of water above the sensor (sensor depth minus water depth, 0-30 ft = 4-20 mA). EW-1 stop 6.0 ft (7.20 mA), restart 11.0 ft (9.87 mA). EW-2 stop 6.5 ft (7.47 mA), restart 11.5 ft (10.13 mA). EW-3 stop 5.5 ft (6.93 mA), restart 9.5 ft (9.07 mA). The 5 ft pump submergence limit is 3.0 ft (5.60 mA) in all three. At least 10 minutes off between starts.
   - The work **agrees**
3. T-201 holds 376 gal/ft (8 ft ID). LSHH-201 float no higher than 6.38 ft: 7.5 ft overflow less 10 min x 42 gpm = 420 gal = 1.12 ft. Smallest working band 1.20 ft (450 gal), from two batch starts an hour at the worst-case inflow of 30 gpm: V = 30 min x 60 gpm / 4. Transfer pumps never run below 1.0 ft. A sound set is stop 2.0 ft, start 4.0 ft, well hold about 5.5 ft, float about 6.25 ft; other values that meet the limits are fine.
   - The work **agrees**
4. AS-301 sump holds 9.35 gal/in (15 sq ft). Tray water of 4 x 16 = 64 gal raises it 6.84 in when the blower stops. LSHH-301 float no higher than 21.2 in (30 in inlet less 2 in less 6.84 in), and a little lower, about 20 in, for pump delay and coast-down. P-301 low-level stop at 6 in or higher (5 in nozzle plus 1 in). Normal level around 12 in, so that a normal blower stop does not trip the float.
   - The work **agrees**
5. TIT-401 setpoint 69 degF (70 is acceptable): gas saturated at 45 degF reaches 50% relative humidity at 64 degF by steam tables, plus 5 degF for control swing. About 9.5 mA on 0-200 degF. The 6 kW heater is enough, since the load is about 4.6 kW at 600 cfm.
   - The work **agrees**
6. P-201A and P-201B must never run together: 120 gpm exceeds the 75 gpm stripper rating and the 70 gpm discharge limit. The standby starts only on failure of the duty pump. P-301 can deliver 75 gpm at 60 Hz, so it needs a speed or flow limit below 70 gpm.
   - The work **agrees**
7. Loss of blower air (PSLL-301 at 6 in w.c. falling, 5 s delay, bypassed during start-up) stops P-201A/B, P-301 and H-401. It does not directly stop the well pumps, which run until T-201 reaches its well hold level. Water is admitted 2 minutes after the switch closes. The low air pressure alarm at 14 in w.c. is active only after water has been on for 5 minutes, because dry trays read 9-10 in w.c.
   - The work **differs, and the work is right**: Heater stays on at low sump pressure; the basis ties it to blower running and duct airflow, both interlocked.
8. Building trips, all latched with reset at the panel: 25% LEL stops all pumps, blower and heater with no run-on and keeps EF-901 running (10% LEL alarms and starts the fan); LSH-901 stops all six water pumps while the blower may run; 38 degF stops wells, transfer pumps, heater and blower, and so P-301 as air is lost (45 degF is a priority 1 alarm). Discharge stops at pH below 6.0 or above 9.0 with a delay under 5 minutes, and at 72,000 gal per day until midnight. A well with flow under 3 gpm for 60 s trips alone and latches.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
