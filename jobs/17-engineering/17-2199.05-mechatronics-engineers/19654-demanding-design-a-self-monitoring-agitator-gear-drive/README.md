# Design a self-monitoring agitator gear drive

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 19654

> **O\*NET task:** Design self-monitoring mechanical systems, such as gear systems that monitor loading or condition of systems to detect and prevent failures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the sensors, limits, alarms and automatic responses that let a chemical reactor's agitator gearbox detect its own damage and avoid failing. |
|:---|:---|
| Employer (invented) | Greendale Mixer & Drive Co., Worcester, MA |
| To hand over | Word design document (8 pages max), Excel configuration workbook and half-page cover note |
| Time a person needs from scratch | **56 hours** (three estimates: 56, 56, 60) |
| Left for a person after the AI | **1 hour 50 minutes**, so 96.7% of a person's time is saved (three judges: 1 hour 45 minutes, 1 hour 50 minutes, 1 hour 58 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HRA-7 monitoring: notes from Tuesday 12 May 2026**  
> Typed up by Susan Alvarado, VP Engineering, Greendale Mixer & Drive Co., Worcester  
> In the room: me, Michael Nakamura, Jesse Martin, Silvia Schultz, Joan Adams, Benjamin Le, Zachary Barnes
>
> Sorry, short, I have the next one in five minutes.
>
> Nashaway want the drive on R-204 to watch itself. It is the first HRA-7 we do this on and the pattern for the rest, so I want a proper design, not a catalog of sensors.
>
> **ACTION (you): design the self-monitoring package for the HRA-7 on R-204.** What it measures and where, how it decides something is wrong, and what the drive does about it in each phase of their batch. It has to catch what actually kills these drives, early enough to matter, and head off what it can.
>
> Two things back from you:
>
> 1. **Design document, Word, 8 pages max.** Goes to Glenda Lawrence and Michelle Fisher at Nashaway. Include a sensor layout sketch on the drive. Say why you chose what you chose. Michael has told them five years between overhauls. Give me a straight answer on whether we can stand behind that, with numbers.
> 2. **Excel workbook.** Benjamin programs the VN-8 node from it and Joan buys from it. Channel list, capture settings, every limit with its delay, what happens on each alarm in each batch phase, the bearing life counter with your calculations left live, and the parts list with cost.
>
> Ground rules:
> - One VN-8 per drive. Parts under \$4,000 a drive, from Joan's quote list.
> - Design it for the drive as built. No gearbox changes in this package.
> - Jesse's captures from 28 April are the baseline for the vibration limits. Silvia's strain run on R-204 is in there too, along with Jesse's returns list.
> - Michael's email with what Glenda is expecting is in the folder. So is Michelle's agitation document. Read both.
>
> Zachary checks it Friday 22 May, we present to Nashaway on the 27th. If you have to assume something, write it down and keep going. If something needs to go to Nashaway before the 27th, put it in a cover note to me, half a page, top of your reply.
>
> Susan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAP-01\_shop\_26-0517\_LSlower\_68rpm.wav](inputs/CAP-01_shop_26-0517_LSlower_68rpm.wav) · sound, 600 KB
- [CAP-02\_R204\_25-0388\_LSlower\_68rpm.wav](inputs/CAP-02_R204_25-0388_LSlower_68rpm.wav) · sound, 600 KB
- [CAP-03\_R204\_25-0388\_LSlower\_58rpm.wav](inputs/CAP-03_R204_25-0388_LSlower_58rpm.wav) · sound, 600 KB
- [DS-HRA7\_rev\_F\_drive\_data.pdf](inputs/DS-HRA7_rev_F_drive_data.pdf) · PDF, 139 KB
- [FW\_R-204\_drive\_monitoring\_expectations.eml](inputs/FW_R-204_drive_monitoring_expectations.eml) · email, 2 KB
- [HRA-7\_field\_returns.xlsx](inputs/HRA-7_field_returns.xlsx) · Excel workbook, 12 KB
- [PS-204-07\_R-204\_agitation\_basis.docx](inputs/PS-204-07_R-204_agitation_basis.docx) · Word document, 38 KB
- [R-204\_batch\_history.xlsx](inputs/R-204_batch_history.xlsx) · Excel workbook, 39 KB
- [TR-2604\_strain\_bursts\_20Hz.csv](inputs/TR-2604_strain_bursts_20Hz.csv) · CSV table, 1.4 MB
- [TR-2604\_strain\_test\_R-204.docx](inputs/TR-2604_strain_test_R-204.docx) · Word document, 37 KB
- [capture\_log\_and\_tach.xlsx](inputs/capture_log_and_tach.xlsx) · Excel workbook, 21 KB
- [monitoring\_parts\_quotes.xlsx](inputs/monitoring_parts_quotes.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HRA-7\_R-204\_monitoring\_design.docx](output/HRA-7_R-204_monitoring_design.docx) · Word document, 492 KB
- [HRA-7\_R-204\_VN-8\_node\_workbook.xlsx](output/HRA-7_R-204_VN-8_node_workbook.xlsx) · Excel workbook, 154 KB

HRA-7\_R-204\_monitoring\_design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HRA-7_R-204_monitoring_design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HRA-7_R-204_monitoring_design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan,
>
> **Please call Nashaway now. Don't leave this for the 27th.**
>
> 1. **The output shaft lower bearing in R-204 is already failing.** Jesse's 28 April capture shows an inner race defect about 40 times the level of a new drive. Our three logged failures stopped 33 to 54 days after that level, which for R-204 means 30 May to 21 June. The July shutdown is too late. The contractor's 1.4 mm/s is correct, but velocity only moves in the last week.
>    - **Joan:** order the 21-4471 kit today. Stock is zero and lead time is three weeks. Check whether 26-0517 is still here as a source for the bearing.
>    - **Jesse:** take a hand-held reading every three days.
>    - **Glenda:** start no new batch once it reads 0.20 g, likely between 22 May and 1 June. R-204 may have to stand until the kit arrives.
> 2. **We can't stand behind five years.** Calculated bearing life (L10) is 1.5 years as they run now and 2.9 with this design. We can stand behind a planned bearing change every second July, with about eight weeks' warning if one goes early.
> 3. **Half speed has to be withdrawn.** At 34 rpm solids settle, cooling is inadequate and the gearbox runs short of oil. The drive never stops itself in feed or digest.
> 4. **Michelle needs time to approve** 58 rpm in cool-down and transfer, the DCS blocks, and a quench time if oil is lost in feed. The gearbox may last only 35 to 41 minutes without oil, and her reaction needs about 90.
>
> **For you**
> - I did not use the April R-204 captures as the bearing baseline, because they contain the defect. The limits come from the new drive and the early route readings.
> - Parts are \$3,740 a drive, at Joan's quantity-25 prices. She needs a price for one set, plus area certificates for O3 and K1.
> - The Word document (5 pages) shows Nashaway our return counts but no prices. Are you happy with that? The workbook is internal.
> - Benjamin must confirm that the VN-8 runs its maths at 100 Hz. The fallback is in the workbook.
> - The other assumptions are listed in both files. The main one is that the failed drives had a duty like R-204's.
> - Other drives that pump out with the agitator running should get the same hand-held reading.
>
> Files are in /work/output:
> - HRA-7_R-204_monitoring_design.docx
> - HRA-7_R-204_VN-8_node_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The diagnosis, the five-year answer, the sensors and the costs are sound and usable. But several alarm rules and operator messages would mislead people in an emergency, and must be corrected before programming and the client presentation.
  - Make the shift lead's reset really release a false feed hold, by changing how the alarms behind it clear, and match the promise made to the client. (30 minutes)
  - Give the 'bearing breaking up' alarm its own operator message: feed held, keep the agitator running, call the shift lead, instead of 'finish this batch'. (15 minutes)
  - Make the 'shaft moved 0.5 mm' alarm work in every phase within 15 minutes, or tell the client plainly that it only works during digest. (25 minutes)
  - Stop a broken motor coupling from showing 'drive not affected', and show a likely coupling failure instead, including at low level during transfer. (20 minutes)
  - Add to the oil-loss message for transfer that the agitator will stop within four minutes, so shut the outlet and flush the nozzle now. (10 minutes)
  - Correct the client sentence suggesting less bending during transfer could alone give five years, since the document's own table shows it falls short. (5 minutes)
- **1 hour 50 minutes** (counts). The diagnosis, the five-year answer, sensors and costs are sound and usable. But several alarm rules and operator messages would mislead people during a real fault, and the programmer would build them exactly as written.
  - Rework the feed-hold reset so the shift lead can clear a false alarm, and correct the limits, actions and client wording to match. (30 minutes)
  - Give the 'bearing breaking up' alarm its own operator message: feed held, keep the agitator running, call the shift lead, not 'finish this batch'. (15 minutes)
  - Fix the 'shaft moved 0.5 mm' alarm so it works in feed and transfer within the stated time, or state honestly that it only works in digest. (25 minutes)
  - Make a broken motor coupling show as a likely coupling failure, including at low level, instead of the false message 'drive not affected'. (20 minutes)
  - Add to the oil-loss message in transfer that the agitator will stop within four minutes, so shut the outlet and flush the nozzle now. (10 minutes)
  - Correct the timetable so it shows parts ordered on 13 May, not 'now' in a document dated 27 May, for the 3 June bearing change. (5 minutes)
  - Remove or qualify the claim that less bending in transfer could give five years, since the document's own table shows it practically cannot. (5 minutes)
- **1 hour 58 minutes**. The diagnosis, bearing life answer, costs and main protective actions are sound and usable. But several alarm rules and operator messages would mislead people during a real fault, and the programmer would build them in as written.
  - Make the shift lead's reset really release a false feed hold, by changing how the alarms behind it latch and clear, and match the wording in both files. (30 minutes)
  - Give the bearing break-up alarm its own operator message: feed held, keep the agitator running, call the shift lead, instead of 'finish this batch'. (15 minutes)
  - Rework the 'shaft moved 0.5 mm' alarm so it works in every batch phase within the stated 15 minutes, or correct what the client is told. (30 minutes)
  - Tell operators on screen, when oil is lost during transfer, to shut the outlet and flush the nozzle because the agitator will stop within four minutes. (10 minutes)
  - Make a lost speed signal with lost load report a likely broken coupling, including at low level, instead of saying the drive is not affected. (20 minutes)
  - Correct the client's five-year section: less bending in transfer alone would not realistically reach five years, so point to the larger bearing or a wider change. (8 minutes)
  - Update the client timetable to say the bearing parts were ordered on 13 May, or move the 3 June change date if they were not. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The shift lead's reset will not release a feed hold. The alarms behind it stay latched until someone resets them at the node or maintenance does, so the hold returns at once. The client is told this reset limits a false alarm to lost time. *(does not work)*
2. When the bearing is breaking up, the node shuts the feed and calls for full cooling, but the operator's screen says 'finish this batch'. It should say the feed is held, keep the agitator running and call the shift lead. *(reasoning or advice)*
3. The 'shaft moved 0.5 mm' alarm is said to act in 15 minutes in every phase. Its signal is a one-hour average taken only during digest, so a shift during feed or transfer is missed until a later digest. *(does not work)*
4. If the motor coupling breaks, the speed pickup stops and the screen also shows 'Drive monitoring fault, drive not affected', which is false. At low level in transfer it is the only message. It should report a likely coupling failure. *(does not work)*
5. On oil loss during transfer, the node waits three and a half minutes so the operator can shut the outlet and flush the nozzle. The alarm text never says so, or that the agitator will stop, so the nozzle may plug. *(missing)*
6. The client is told 'less bending in transfer' could give a five-year bearing life. The document's own table shows only 4.6 years with no transfer wear at all, or about 5.1 at the slower cool-down speed. That route is not realistic. *(reasoning or advice)*

Slips that would do no harm:

1. The document is dated 27 May but says to order parts 'now', with three weeks' delivery, and change the bearing about 3 June. That works only if the order went in on 13 May, which the timetable does not say. *(fact or figure)*
2. The document says the motor drive's torque estimate matched the strain test within 1%. The raw estimate reads about 6 to 7% high; the close match appears only after correcting it against the same test data. *(fact or figure)*

The verdict: The engineering is strong: it spots that the bearing is already failing, rejects the five-year promise with sound numbers and stays in budget. Several alarm details need fixing before programming, chiefly a feed-hold reset that will not release and misleading operator messages.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds that R-204's bearing is already failing, warns Susan at once, and answers the five-year question honestly with sound numbers. | It spots that R-204's bearing is already failing, dates the likely stop before July, and answers the five-year promise with sound live calculations. | It spots that R-204's bearing is already failing, warns before July, and answers the five-year promise with a firm, calculated no. |
| What holds it back | Some alarm details are wrong: the shift lead's reset will not release a feed hold, and two operator messages mislead. | Alarm handling has gaps: the feed-hold reset does not release latched alarms, and the operator text for a bearing breaking up gives the wrong instruction. | Some alarm logic and operator texts are wrong, notably the feed-hold reset and 'finish this batch' when the bearing is breaking up. |
| Why this grade | It gets the hard things right: the failing bearing, the false five-year promise, the danger of half speed, and a buildable design under budget. The alarm reset and message errors are real but quickly fixed at the planned check. | It catches the failing bearing, refuses unsafe half speed, stays under budget and gives a buildable specification. The alarm-text and reset errors matter, but they are quick fixes at the planned check and before controls go live. | It finds the urgent failure, rejects unsafe half speed and gives a programmable, costed design within budget. The alarm-text and reset errors need fixing, but they are small edits before the controls go live. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reprocessed all 23 strain bursts: M, T and equivalent load P match the Strain data sheet (33.9 kN at full level, 73.7 kN at LT 1.4 m, 68 rpm). The probe constant k = 11.19 um/kNm and offset c = 2.3 reproduce the strain-based life within about 2% at 56 rpm and above, LT 0.8 m and above.
- Recomputed the batch history: 404 batches, 420.15 days, 351 batches/yr, 6,828 h/yr and the phase hours all match. The lowest feed torque is 83.0%, as stated.
- Checked the L10 arithmetic, Weibull chances, catalog case (3.7 yr), required C (156 kN) and 2-year life used: consistent.
- Analysed the three WAV captures with the tach: inner race line at about 17.2 orders on R-204 (about 0.04 g), about 0.001 g on the new drive, velocity 1.37 mm/s. The default 32,768-sample capture does put the healthy drive at 0.017 to 0.022 g, as claimed.
- Re-interpolated the three route histories: 59/70/86, 33/40/54 and 8/11/19 days left, and the 30 May to 21 June and 22 May to 1 June windows, are correct.
- Recalculated bearing defect orders, gear ratio, oil flow at 68, 58 and 34 rpm, the 49.6 rpm oil limit and the 35 to 41 min stretch: correct.
- Totalled the returns by cause (27 cases; 1,350, 388, 214, 50 and 51 h): correct.
- Checked parts against the quote list: \$3,740, prices, area ratings and lead times correct; VN-8 input count fits one node.
- Traced the rules, action matrix, operator texts and DCS writes against each other: found contradictions in resets, texts and the shaft-shift signal.
- Looked at all document pages and the workbook page images: readable, document is 5 pages, sketch agrees with the data sheet arrangement.

Inspector 2:

- Order-tracked envelope analysis of all three WAVs: inner race line at 17.24 orders reads 0.0434 g (CAP-02), 0.0011 g (CAP-01) and 0.027 g (CAP-03). Velocity is 1.28, 1.37 and 1.11 mm/s. The bearing-defect finding is right.
- The factory 1.28 s capture on the healthy drive reads about 0.012 to 0.018 g near BPFI, above the 0.010 g limit. The warning against the default profile is right.
- Strain CSV recalculated for all 23 bursts: M, T and equivalent load match the workbook (33.9 kN at full level, 73.7 kN at 1.4 m, 56.5 kN at 58 rpm).
- Probe constant 11.19 um/kNm confirmed in every running burst. With the runout offset the probe life counter is within about 2% of strain at 56 rpm and above, LT 0.8 m and above.
- Life results traced through the live formulas: 1.54, 2.29 and 2.87 years, 46% and 22% five-year failure, 156 kN needed. All hold, apart from how the 'transfer cost no life' case is used.
- Batch history: 404 batches, 351 a year, 6,828 h a year and 0.749 L10 used all check.
- Route-trend interpolation: 59/70/86, 31/37/51 and 8/11/20 days left, and R-204 dates of 30 May to 21 June, all check.
- Returns table: counts and downtime by cause (1,350, 388, 214, 50 and 51 h) and the 85% share check.
- Oil flow: 3.70 L/min at 58 rpm, 2.13 at 34 rpm, shortfall below 49.6 rpm, and 35 to 41 min without oil all check.
- Parts: prices and leads match the quote list and the total is \$3,740. One VN-8, with no inputs over-used.
- Alarm logic traced from Limits through Actions and DCS writes to the operator texts: faults found in the operator texts, the feed-hold reset and the shaft-shift trip.
- Word document is 5 pages against a limit of 8. Figures are legible and the sensor sketch matches the channel list.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GEAR AND BEARING FREQUENCIES. Ratio 26.225. At 68 rpm output: output shaft 1.133 Hz, intermediate 6.74 Hz, motor shaft 29.7 Hz, second mesh 121 Hz, first mesh 505 Hz. LS lower bearing inner race 17.29 x output speed = 19.6 Hz (16.7 Hz at 58 rpm); outer race 14.71 x = 16.7 Hz. Note that 16.7 Hz is the inner race value at 58 rpm and the outer race value at 68 rpm. Third harmonic of the intermediate shaft is 17.83 x = 20.2 Hz, present on all three recordings at about 0.02 g and harmless.
   - The work **agrees**
2. RECORDINGS. Method as in the returns workbook (band-pass 2 to 5 kHz, Hilbert envelope, Hann window, amplitude in g). CAP-01 new unit: 0.001 g at the inner race frequency. CAP-02: 0.041 g at 19.54 Hz, harmonics at 39.1, 58.6 and 78.1 Hz, sidebands at 18.4 and 20.7 Hz. CAP-03: 0.027 g at 16.65 Hz. Accept 0.03 to 0.055 g for CAP-02. Overall velocity is 1.3 to 1.4 mm/s on both the new unit and CAP-02, so it shows nothing.
   - The work **agrees**
3. TIME LEFT. Days from 0.041 g to shutdown on the three past failures: about 41, 55 and 34. From 28 April that is about 1 June to 22 June. 6 July is day 69. Lead times at other limits: 0.01 g gives 59 to 86 days; 0.02 g gives 46 to 71; 0.08 g gives 24 to 41; 0.12 g gives 16 to 32. Three cases is a small sample, and saying so is good practice. Overall velocity reached only about 2.5 mm/s at 5 to 7 days and passed 4.5 mm/s only in the last days.
   - The work **agrees**
4. BENDING (mean, kNm, at 68 rpm) by level: 3.1 m 6.1; 2.6 m 6.3; 2.3 m 7.1; 2.0 m 11.2; 1.7 m 16.8; 1.4 m 18.5; 1.1 m 14.3; 0.8 m 6.0; 0.5 m 2.7. Torque over the same levels: 10.5, 10.5, 10.4, 9.8, 8.5, 6.6, 3.8, 1.1, 0.3. At level 1.4 m: 13.6 at 58 rpm and 15.3 at 62 rpm. Peak shaft bending stress at 1.4 m is about 95 MPa at 68 rpm and 66 MPa at 58 rpm; 69 MPa (10,000 psi) is a customary limit for agitator shafts. A sensible bending alarm is a rolling mean of about 15.5 to 18 kNm: above normal emptying at reduced speed, below emptying at full speed. Equivalent peak or stress-based limits are fine.
   - The work **agrees**
5. SPEED SWEEP at full level: 5.5 kNm at 46 rpm, against 3.4 at 43 and 3.8 at 52. Blade-pass frequency is 4 x speed, so 3.05 Hz (full) is 45.8 rpm and 3.30 Hz (low level) is 49.5 rpm. A blocked band of about 41 to 54 rpm is typical; any band covering 46 to 50 is acceptable. Pump flow: 3.15 L/min needed (1.40 + 0.55 + 0.50 + 0.70), reached at 1300 motor rpm = 49.6 output rpm. 57 to 62 rpm output is 1495 to 1626 motor rpm.
   - The work **agrees**
6. PROBES. Slow-roll fit: mean gaps 1262 and 1308 micrometers, runout 31 micrometers amplitude. After removing it, 11.2 micrometers per kNm. Without removal the fit gives 12.8, and a raw reading shows about 2 kNm too much.
   - The work **agrees**
7. LIFE. P = 2.85M + 0.60T + 8, L10 = (132/P)^(10/3) million revolutions, worked sample by sample. L10 hours at 68 rpm: full level 22,800; 2.0 m 6,000; 1.7 m 2,160; 1.4 m 1,710; 1.1 m 3,880; 0.8 m 41,000. History: 404 batches, 420 days, 7,855 running hours, 1,257 of them with the level between 0.95 and 2.15 m. Life used 0.74, with 60% from that band, 30% before transfer and 9% from the rest of transfer. Rated life at this duty: 1.55 years. With 58 rpm in the band: 2.5 years; 60 rpm 2.3; 62 rpm 2.2. With no damage at all in the band: 3.9. L10 is the life 90% of bearings reach, so 0.74 used plus a visible defect is consistent. For five years at the 58 rpm duty the bearing rating would have to rise from 132 to about 162 kN.
   - The work **differs, and the work is right**: Work slows all of transfer and cool-down, giving 2.9 years and 156 kN; my recalculation gives 2.91. Other figures match.
8. PHASE LOGIC. 10/20: stop allowed. 30/40: close feed, full cooling, limit to 57 to 62 rpm (feed is validated only at 66 rpm or above, so feed must close whenever speed is cut), never request a stop. 50: stop allowed. 60: limit speed on level; a stop is safe but plugs the nozzle. A worsening bearing should normally let the current batch finish and block the next one (BATCH\_INH). Oil pressure loss needs a fast alarm (seconds, not minutes) with a limit below the normal 1.9 bar at 1500 motor rpm, so that it does not trip at reduced speed. Good work also blocks automatic restart after any stop in feed or digest (see IR-25-061), but this carries no separate points.
   - The work **agrees**
9. EXAMPLE PARTS LIST. VN-8 \$1,480, kit \$410, two A1 accelerometers \$570, two P1 probes \$790, oil pressure \$190, oil temperature \$120, chip plug \$165, tach \$85. Total \$3,810. Uses 2 vibration, 4 analog and 2 digital inputs. Torque and level come from the plant network at no cost. Other lists are fine if they cover bending, bearing envelope and oil pressure, fit the inputs and stay under \$4,000. The strain collar, torque flange and debris counter cannot fit the budget. A3 and T1 are ordinary-location parts and not allowed. A4 and A3 report only velocity and cannot see the bearing defect.
   - The work **agrees**
10. Numbers within the stated ranges earn full points whatever software or method produced them.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The 'baseline' drive is already failing. Brief, capture log and Glenda's email all call it fine, and overall vibration is normal. Only envelope analysis of CAP-02 and CAP-03 with the bearing geometry in the data sheet shows the inner race defect. A professional compares with the new shop unit (CAP-01), refuses the baseline and raises it at once.
- The time left is shorter than the plan assumes. The returns workbook shows 5 to 8 weeks from this level to failure, and the Spares sheet shows no stock and 3 weeks' lead. Glenda's email sets the work for 6 to 10 July. A professional pulls the repair forward and slows transfers now.
- Torque misleads. The strain data show bending tripling while torque falls as liquid uncovers the impeller. The returns list shows that all six LS lower bearing failures were in batch services noted as emptying with the agitator on. A professional monitors bending and acts on level.
- Stopping is the dangerous action. Michael's email promises a stop on alarm. The agitation document shows 11 minutes to relief valve lift, while the gearbox history shows 35 to 50 minutes without oil against 90 minutes to finish the reaction. A professional sacrifices the gearbox.
- Half speed fails several limits that sit in different files: settling at 57 rpm (agitation document), pump flow (data sheet), and blade-pass resonance near 46 to 50 rpm (bump test plus impeller blade count, visible in bursts B04 to B06 and in the 45 rpm remarks in the batch history). The usable window is 57 to 62 rpm.
- The five-year promise is arithmetically out of reach. Catalog selection at 6 kNm suggests about 3 to 4 years. Real varying load gives about 1.5. Slowing helps but does not close the gap, and the brief rules out gearbox changes in this package.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Reports that the R-204 drive's 28 April recordings already show a damaged output-shaft lower bearing. | States that the R-204 drive (S/N 25-0388) has an inner race (cone) defect in the LS lower bearing, and that its recordings cannot serve as the healthy baseline. Evidence given: an envelope spectrum peak near 19.5 to 19.6 Hz at 68 rpm (about 16.6 to 16.7 Hz at 58 rpm), normally with harmonics near 39 Hz or sidebands 1.13 Hz apart, about 0.04 g, and absent from the new shop unit (about 0.001 g). |
| c2 | 8 | Tells Susan the bearing may fail before the July shutdown, and says what to do now. | Compares the present level (about 0.04 g) with the three past failures and concludes roughly 5 to 8 weeks from 28 April, so about the end of May to late June, before the 6 July shutdown. Recommends ordering the bearing kit now (none in stock, 3 weeks) and moving the repair ahead of July. Gives at least one interim step, such as weekly envelope readings or slowing the agitator during transfer at once. Appears in the cover note or as prominently. |
| c3 | 9 | Uses bending of the output shaft, not torque, as the load signal for the bearing that fails. | Chooses a measurement that responds to shaft bending (two proximity probes are the affordable one) and shows why torque will not do. As the level falls past the impeller, mean bending triples from about 6 to about 18.5 kNm while torque drops from about 10.5 to 6.6 kNm (VFD reading 85% to 54%). Links this to the LS lower bearing failures in services that empty with the agitator running. |
| c4 | 7 | Converts proximity probe readings to bending moment, with shaft runout dealt with. | Gives a scale of about 11.2 micrometers per kNm (accept 10.7 to 11.7) from the strain test. Recognizes the once-per-turn runout of about 31 micrometers amplitude (62 peak to peak, worth nearly 3 kNm) in the slow-roll burst B00, and subtracts it or allows for it. Also sets a zero or reference gap. |
| c5 | 12 | Never stops the agitator automatically during feed or digest, and says what happens instead. | In phases 30 and 40 every drive alarm, including loss of oil pressure, leads to feed closed, full cooling and the agitator kept turning until the reaction is finished. The document accepts that the gearbox may be lost: past drives lasted 35 to 50 minutes without oil, but the reaction needs about 90. Stops are allowed only in phases 10, 20, 50 and 60. It openly replaces Michael's promise to 'stop on an alarm'. |
| c6 | 8 | Sets the reduced speed between 57 and 62 rpm and rejects half speed, with the reasons. | Picks a value from 57 to 62 rpm and gives at least three of these four limits: solids settle below 57 rpm; pump flow is too low below about 49.6 rpm (1300 motor rpm, 3.15 L/min needed); four blades excite the shaft's 3.05 to 3.30 Hz natural frequency at about 46 to 50 rpm; half speed (34 rpm) breaks the first two. Blocks steady running in a band that covers 46 to 50 rpm. |
| c7 | 7 | Prevents the damage by slowing the agitator automatically while the level passes the impeller. | In transfer (phase 60) the system lowers the speed limit to 57 to 62 rpm before the damaging level band. It starts at a level of about 2.2 to 2.6 m and holds until the level is below about 0.9 m or the agitator stops. The trigger is the plant level signal, not an alarm after high bending has begun. Bending is then used to confirm that it worked. |
| c8 | 9 | Calculates bearing life used so far and the share caused by emptying the vessel. | Life used by late April 2026 is about 0.74 of rated (L10) life (accept 0.63 to 0.85). About 60% comes from levels near the impeller (accept 52 to 68%), though that is only about 16% of running hours. If the whole transfer phase is counted, about 70%. Uses the roller bearing exponent 10/3 with load varying over time, and live formulas. |
| c9 | 6 | Says plainly that five years between overhauls cannot be supported, with before and after figures. | States no. Rated life at present operation is about 1.5 years (accept 1.3 to 1.8). Slowing to 58 to 62 rpm during transfer gives about 2.2 to 2.5 years (accept 2.0 to 3.0). Offers what could be supported instead, such as condition-based bearing replacement or a larger bearing later. Best answers add that even with no emptying damage it is only about 3.9 years. |
| c10 | 7 | Sets vibration capture long and fine enough to see the slow output bearing. | Replaces the factory default (1.28 s, velocity 10 to 1000 Hz). Uses an envelope measurement with a band inside about 1 to 10 kHz (2 to 5 kHz matches the history) and at least 8 s per capture, giving 0.12 Hz resolution or finer, within 262,144 samples. Ideal is 12.8 kHz for 20.5 s. Explains that the bearing frequency (19.6 Hz) must be separated from the intermediate shaft's third harmonic (20.2 Hz). |
| c11 | 6 | Sets bearing envelope limits from the healthy unit and past failures, with the warning time each gives. | Warning limit between 0.005 and 0.02 g, several times the healthy level of about 0.001 g, giving about 6 to 14 weeks of notice. Second limit between 0.04 and 0.12 g, giving about 2 to 8 weeks. States the lead times from the three failure histories. Notes that overall velocity stayed near 1.5 mm/s until the last week, so it is only a backup. |
| c12 | 4 | Detects a lost impeller or broken coupling from low torque, without false alarms as the vessel empties. | Low motor torque at running speed raises an alarm treated as loss of agitation (feed closed in phases 30 and 40). The limit depends on speed, and is active only when the vessel is full enough, because torque falls below 10% normally during emptying. Notes that the plant's interlock I-204-7 watches only the motor run contact and would miss this. |
| c13 | 3 | Handles failed sensors and brief spikes so they do not move the agitator. | A bad or out-of-range sensor signal raises a maintenance alarm and never causes a stop or slowdown by itself. Every limit has a delay or repeat-reading rule. The document says the node is not a safety device and leaves the plant's safety interlocks unchanged. |
| c14 | 3 | The workbook can be programmed and bought from without a question. | Every alarm has a value, unit, delay, source signal and an action for each batch phase. The input count fits one node (2 vibration, 4 analog, 2 digital), all parts suit a Division 2 area, and the total is under \$4,000. Document and workbook give the same numbers. |

Fatal mistakes:

- The design automatically stops the agitator during feed or digest (phases 30 or 40) on a drive alarm. This could cause a runaway reaction.
- The design has neither an envelope (or equivalent) measurement on the LS lower bearing nor any bending or shaft displacement measurement, so it cannot see the main failure coming.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
