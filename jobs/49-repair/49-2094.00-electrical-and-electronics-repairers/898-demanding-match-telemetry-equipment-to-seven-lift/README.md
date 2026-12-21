# Match telemetry equipment to seven lift stations

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Commercial and Industrial Equipment](../README.md) › demanding assignment for O\*NET task 898

> **O\*NET task:** Determine feasibility of using standardized equipment or develop specifications for equipment required to perform additional functions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether a shop's standard telemetry kit can add monitoring and remote control at seven sewage lift stations, and specify equipment where it cannot. |
|:---|:---|
| Employer (invented) | Stinson Lift Controls LLC, Minneapolis, MN |
| To hand over | Word report for the customer's board, Word equipment specification, and Excel calculation workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **45 minutes**, so 97.9% of a person's time is saved (three judges: 40 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **5** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Stinson Lift Controls, team chat. Channel: q-2614-lake-adeline**  
> **Tuesday, April 14, 2026**
>
> **Ruth Daniels, 8:06 AM**  
> Jason, I'd like you to do the Lake Adeline study. Seven lift stations, and they want them all on telemetry with some control from the office. Crystal Martinez is hoping the answer is seven SP-200s.
>
> **Ruth Daniels, 8:09 AM**  
> Before I quote it I need to know, station by station, whether the SP-200 does what they asked for. Either it goes in as it comes, or it goes in with options off our price list, or it doesn't fit and we spec something else.
>
> **Ruth Daniels, 8:11 AM**  
> Everything is in the folder. Her letter and yesterday's email, Abebe's survey, notes, radio readings and map, our data sheet, the wiring drawing and the price list. The Delmar sheet is for the sensor at LS-7.
>
> **Jason Hayes, 8:15 AM**  
> OK. What do you want back?
>
> **Ruth Daniels, 8:21 AM**  
> Three files.
>
> 1. A report to Crystal, Word, six pages or less. She is putting it in the Board packet as is. What each station gets, what they asked for that they won't get and why, what we recommend, and the price by station with a total. Answer the things she and Miguel asked in the email too.
>
> 2. An equipment spec, Word, for whatever the SP-200 can't cover. Keith should be able to build from it without coming to find you, and I should be able to send it to another panel shop for a price.
>
> 3. Your calculations, Excel, with live formulas. Radio, batteries, level loops, inputs and outputs, cost. I want to be able to change a number and see what happens.
>
> **Ruth Daniels, 8:24 AM**  
> Use list prices and the hours on the price list. Pick one plan and tell her that's the plan. If you had to assume something, say so in the report.
>
> **Jason Hayes, 8:26 AM**  
> When do you need it?
>
> **Ruth Daniels, 8:27 AM**  
> Friday noon. I'll read it over the weekend and it goes to Crystal on Monday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crystal\_Martinez\_2026-04-13.eml](inputs/Crystal_Martinez_2026-04-13.eml) · email, 2 KB
- [Delmar\_612\_sensor\_sheet.pdf](inputs/Delmar_612_sensor_sheet.pdf) · PDF, 3 KB
- [Field\_notes\_Abebe\_LASSD.docx](inputs/Field_notes_Abebe_LASSD.docx) · Word document, 37 KB
- [LASSD\_request\_letter\_2026-04-06.docx](inputs/LASSD_request_letter_2026-04-06.docx) · Word document, 38 KB
- [Price\_list\_2026\_internal.xlsx](inputs/Price_list_2026_internal.xlsx) · Excel workbook, 7 KB
- [Radio\_survey\_LASSD\_2026-03.csv](inputs/Radio_survey_LASSD_2026-03.csv) · CSV table, 10 KB
- [SP-200\_data\_sheet\_rev\_F.pdf](inputs/SP-200_data_sheet_rev_F.pdf) · PDF, 45 KB
- [SP-200\_wiring\_D-2041\_rev\_C.pdf](inputs/SP-200_wiring_D-2041_rev_C.pdf) · PDF, 9 KB
- [Site\_map\_LASSD.png](inputs/Site_map_LASSD.png) · picture, 79 KB
- [Station\_survey\_LASSD\_2026-03.xlsx](inputs/Station_survey_LASSD_2026-03.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LASSD\_calculations\_Q-2614.xlsx](output/LASSD_calculations_Q-2614.xlsx) · Excel workbook, 72 KB
- [LASSD\_telemetry\_report\_Q-2614.docx](output/LASSD_telemetry_report_Q-2614.docx) · Word document, 180 KB
- [LS-4\_panel\_specification\_Q-2614.docx](output/LS-4_panel_specification_Q-2614.docx) · Word document, 409 KB

LASSD\_telemetry\_report\_Q-2614.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LASSD_telemetry_report_Q-2614.docx, page 1" width="300"></a>

LS-4\_panel\_specification\_Q-2614.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="LS-4_panel_specification_Q-2614.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ruth, the report to Crystal (4 pages), the LS-4 panel spec and the calculations workbook are done. The answer isn't seven SP-200s. It's six with options and a built-to-order panel at LS-4, for **\$96,008**. That leaves \$492 of the \$96,500.
>
> | Station | Answer | Price |
> |---|---|---|
> | LS-1, LS-5 | SP-200 with float backup, EXP-A4, EN-30, BX-35 and current sensors | \$11,720 each |
> | LS-2 | SP-200 with float backup, EXP-D8 and a control transformer | \$10,615 |
> | LS-3 | SP-200 with float backup only | \$9,070 |
> | LS-4 | Doesn't fit: three pumps, 22 inputs, 5 outputs. Priced at the NS-3P allowance | \$20,520 |
> | LS-6 | SP-200 with float backup, relay set and new cable | \$10,975 |
> | LS-7 | SP-200 with float backup, EN-30, BX-35 and ANT-O5. It is the repeater for LS-5 and LS-6 | \$10,416 |
> | Office | BASE-1 | \$10,972 |
>
> **What will surprise people**
> - **No station takes the kit as it comes.** If the controller quits, nothing starts the pumps, so each SP-200 needs a BK-1. The LS-4 panel has its own float backup.
> - **Miguel can't use remote stop as a lockout.** The report tells him no, plainly. The float backup will start a pump that was stopped from the office.
> - **The repeater is LS-7, not LS-3.** The battery a repeater needs won't fit on the LS-3 frame. Abebe's yagi idea for LS-5 goes over the FCC power limit and still falls short.
> - **The Delmar sensor doesn't work at LS-7 on battery.** The LS-4 panel is specified so it can be the spare there.
> - **Motor current is only at LS-1 and LS-5.** The other stations get pump run times.
>
> **Before Monday**
> 1. Are you comfortable with \$492 of slack when LS-4 is only an allowance? The report says any overrun on LS-4 goes back to the District before we build.
> 2. LS-2 makes 24.5 hours at 28 below on old batteries. The larger battery and box would add \$1,206, which breaks the budget unless something else comes out.
> 3. Keith needs to confirm the RT-900 port and protocol. Our data sheet doesn't give them, so the spec assumes Modbus for pricing.
> 4. LS-4 needs a site check before drawings. Section 13 of the spec lists nine open points, and most of the float levels in it are my starting values.
> 5. The 15 dB radio margin and the leaf and corn losses are my working figures. They can be changed in the workbook.
>
> **Cheaper way to get amps:** one sensor around both pumps' leads, into the spare input, is about \$313 a station at LS-2, LS-3 and LS-6. I found no record of us doing it, so it's only in the workbook notes. Ask Keith.
>
> The spec has no prices in it, and our costs aren't in any of the three files. The sign-off lines on the spec are blank for you.
>
> Files are in output/:
> - LASSD_telemetry_report_Q-2614.docx
> - LS-4_panel_specification_Q-2614.docx
> - LASSD_calculations_Q-2614.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The equipment choices, prices and plan hold up and answer what was asked. But the report goes to a public Board unchanged and overstates two things, and the panel specification breaks one promise and leaves a wiring gap.
  - Tell the Board in the report that LS-6's pump signals go dead in a power cut, while level, high water, power and door still report. (10 minutes)
  - Shorten the LS-4 panel's delays for a pump switched out of Auto and an open door, so both alarms arrive within the promised two minutes. (5 minutes)
  - Say in the LS-4 specification how the door lights and alarm silence button are wired, powered and controlled, so a shop can build without asking. (20 minutes)
  - List in the report, as an assumption, that the office equipment raises an alarm when a station goes quiet, and soften the sentence stating it as fact. (5 minutes)
- **45 minutes** (counts). The plan, prices and main safety answers are sound. But the Board report overstates two things, the LS-4 panel would miss a promised alarm time, and its builder lacks wiring details for the door lights.
  - Tell the Board in the report that LS-6's pump signals go dead in a power cut, while level, high water, power and door alarms keep reporting. (10 minutes)
  - Shorten the LS-4 panel's alarm delays for a pump switched out of Auto and an open door, so both reach the office within the promised two minutes. (5 minutes)
  - Add to the LS-4 specification how the door lights and alarm silence button are wired, powered and controlled, so a shop can build without asking. (25 minutes)
  - Say in the report that the office alarm for stations going quiet is an assumption, or confirm that the office equipment does it. (5 minutes)
- **50 minutes**. The station choices, prices, radio plan and safety answers are sound and match the survey and price list. A few short corrections are needed so the Board is not over-promised and a shop can build the LS-4 panel without asking.
  - In the LS-4 panel specification, shorten the pump-out-of-Auto and door-open delays so those alarms reach the office inside the two minutes promised to the Board. (5 minutes)
  - Tell the Board in the report that at LS-6 the pump signals go dead in a power cut, while level, high water, power and door still report. (10 minutes)
  - Add to the LS-4 specification what switches and powers the door lights, and what the alarm silence button does and connects to. (25 minutes)
  - Check that the office equipment really raises an alarm when a station goes quiet, or reword that sentence in the report as an assumption. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The LS-4 panel spec waits 5 minutes before reporting a pump switched out of Auto, and 60 seconds for an open door. With the 65-second radio round, both miss the two-minute limit the report tells the Board is met. *(fact or figure)*
2. The report says LS-6 keeps reporting through a 24-hour outage, with no exception. In fact all eight of its pump signals go dead when power fails; only level, high water, power and door still report. Only a workbook note says so. *(missing)*
3. In the workbook, removing the LS-6 relay set or new cable lowers the price, yet every LS-6 check still says PASS. The station cannot work without them, so someone looking for savings would be misled. *(does not work)*
4. The LS-4 spec calls for run, trip and high level lights and an alarm silence button on the door, but never says how they connect or what powers them. A shop would have to ask before building. *(missing)*
5. The report tells the Board as fact that the office gets an alarm if stations go quiet. The workbook lists this as an unconfirmed assumption about the office equipment, and the report should have said so. *(missing)*

The verdict: The equipment choices, radio and battery sums and prices are sound, and the report is clear and within budget. But it overstates alarm coverage at LS-4 and LS-6, and the panel spec and workbook have gaps to fix before they are used.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds the hidden problems in the survey and data sheets and turns them into one workable plan, \$492 under budget. | It catches the hidden problems: no float backup, the repeater's battery, the Delmar's low voltage and the generator interlock, and still lands under budget. | It finds the real field problems, such as cold batteries, repeater location, the generator block on pump 3 and lockout safety, and fits one plan to budget. |
| What holds it back | It tells the Board alarms arrive within two minutes and LS-6 reports fully through an outage, and its own details contradict both. | The Board is told every alarm is covered, but LS-4's alarm delays break two minutes and LS-6 loses its pump signals in an outage. | The report promises the Board more than the design delivers on LS-4 alarm timing and on LS-6 signals during an outage. |
| Why this grade | The plan is sound, safe and within budget, and it catches traps many professionals would miss, such as the repeater location and the false lockout. The alarm delays, LS-6 wording and door-light wiring need short corrections, not a redesign. | The station-by-station answers, pricing and safety advice are sound, and the panel spec is unusually complete. The confirmed errors are real but are fixed by changing two delay settings and a few sentences before Monday. | All three files are usable, the equipment choices are sound, and the price stays under budget. The faults are real but can be fixed with a few changed settings and sentences. Most professionals would miss more of the hidden problems. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every station price from the price list: all line items, hours, equipment, labor and the \$96,008 total agree. Motor current add-ons (\$939, \$2,650, \$1,444) and \$1,206 for LS-2 also agree.
- Recomputed battery hours at -28 F, 80% condition: 42.3, 24.5, 28.1, 24.9, 42.3, 28.1 and 32.0 h all agree.
- Compared all 224 radio readings with the CSV: no differences. Recomputed margins, EIRP, leaf loss and corn loss: all agree.
- Recomputed level loop volts: KT-10 gets 8.56 V (8.44 V at LS-6). The Delmar fails at 21 V and stops following above about 15 ft. Both agree.
- Counted inputs and outputs from Exhibit A: LS-2 has 13 DI, LS-4 has 22 DI and 5 DO, LS-7 has 12 DI. All agree.
- Changed inputs in the workbook in 16 trials and recalculated. Cost, battery, radio, loop and most I/O checks respond. Removing the LS-6 relay set or the LS-6 cable is not caught.
- Traced the LS-4 ladder diagrams for backup, wire 41 and restart timing: they match the text. The register map adds up.
- Checked the spec alarm delays against the two-minute requirement: switch-in-Auto and door-open do not meet it.
- Looked at the report and spec pages and the 14 workbook page images supplied: nothing cut off or overlapping that affects use. The report is 4 pages, under the 6-page limit.

Inspector 2:

- Worked out I/O counts for all seven stations from Exhibit A and the survey: 11/13/11/22/11/11/12 digital inputs. They match the workbook and the report.
- Recalculated battery hours at -28 F with batteries at 80%: 42.3 / 24.5 / 28.1 / 24.9 / 42.3 / 28.1 / 32. They match.
- Recalculated the level loop at 21.0 V: about 8.56 V for the KT-10. The Delmar fails its 12 V minimum and tops out at about 15.1 ft. Both match.
- Compared all 224 radio readings with the CSV: no differences. Two readings are excluded, with reasons given. Margins, FCC limits and the choice of LS-7 as repeater hold up.
- Rebuilt every station price from the price list: total \$96,008.25, and the motor current add-ons come to \$101,041. They match.
- Recalculated the workbook in LibreOffice with nine scenarios. Most checks respond correctly. Removing the LS-6 relay set and cable still shows PASS everywhere.
- Traced the spec ladder diagrams. Pump 3 lockout, float backup seal-in, staggered starts and BKR contact count all work as described.
- Checked the spec's alarm delays against the two-minute alarm requirement: two Exhibit A points miss it.
- Checked the spec's door devices against its I/O list, parts list and figures: the door lights and silence button have no circuit.
- Looked at the report pages and most of the spec pages, plus all four figures: readable, and the report is 4 pages against a limit of 6.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS. LS-1 and LS-3: SP-200 plus BK-1. LS-2: SP-200, BK-1, EXP-D8, XF-1K. LS-4: non-standard three-pump panel (NS-3P) to a written specification. LS-5: SP-200, BK-1, linked through LS-7. LS-6: SP-200, BK-1, IR-8, 430 ft CBL-3P in the empty conduit, linked through LS-7. LS-7: SP-200, BK-1, BX-35, EN-30, set as repeater, ANT-O5 recommended. INPUT COUNTS. Two-pump base is run x2, overload x2, Auto x2, seal x2, high float, power fail, door = 11. LS-2 adds overtemp x2 = 13. LS-7 adds flow pulse = 12. LS-4: 5 signals x 3 pumps = 15, plus high float, power fail, door, generator running, generator fault, transfer switch, low fuel = 22. LS-4 outputs: 3 pumps, alarm light, generator exercise = 5. LS-4 analog: level plus 3 motor currents = 4. Two kits side by side at LS-4 have enough points but do not share pump control, so they do not solve it. RADIO. Path loss = 36.3 minus median reading (30 dBm + 5.15 + 5.15 dBi - 2 - 2). To the office: LS-1 about 92, LS-2 101, LS-3 103, LS-4 100, LS-5 127, LS-6 110, LS-7 108 dB. Ignore the two flagged bad readings or use medians. Station cable loss is 1.5 dB, office 2.8 dB. Radiated power: kit antenna 33.7 dBm, ANT-O5 35.7 dBm, both legal at full power; ANT-Y7 must be turned down to about 28 dBm and ANT-Y10 to about 25 dBm. Workers who ignore cable loss in the legal limit get 1 to 2 dB less, which is fine. A result of 23 to 24 dB for LS-5 is the classic wrong answer (10 dBd yagi, full power, -106 dBm). Margins to the office are in c3. With ANT-O5, LS-7 to office is about 23 dB. LS-5 to LS-7 is about 34 dB and LS-6 to LS-7 about 31 dB with kit antennas, so yagis there are optional (\$293 each). About 20 dB of margin is the usual design target; 15 or more is arguable, under 10 is not acceptable. LS-1, LS-2 and LS-4 cannot serve LS-5 (ridge) and cross the same trees to LS-6. Poll time with one repeater is 65 s, inside the two-minute limit. BATTERY. Draw: basic kit 0.205 A (0.105 + 0.045 + 0.020 + 0.015 + 0.020), with EXP-D8 0.235, with EXP-A4 0.265, repeater 0.350, repeater with EXP-A4 0.410. Usable: 18 x 0.40 x 0.80 = 5.76 Ah; 35 x 0.40 x 0.80 = 11.2 Ah. Hours: 28.1, 24.5 and 21.7 on the 18 Ah pair; repeater 16.5 h on 18 Ah and 32.0 h on 35 Ah; repeater with EXP-A4 27.3 h on 35 Ah. LS-2 passes by only 2%. Upgrading LS-2 to BX-35 and EN-30 (\$1,206) is a sound option that still fits the budget. A dividing factor of 1.25 for aging is the same as 80%. The small box reaches outdoor temperature within a few hours, so assuming -28 F is correct. LS-4: required Ah = amps x 24 / 0.32, or 75 Ah per amp; at about 0.40 A that is 30 Ah, so 35 Ah. LOOP. Resistance 340 + 250 + 30 = 620 ohm, 12.4 V at 20 mA. Kit sensor 20.4 V; at LS-6 with 430 ft of #18, 20.5 V. Delmar 24.4 V. Cutoff is 21.0 V. LS-6 BARRIER. Sewage wet wells without fans are Class I Division 1, Group D. 0.060 uF + 490 ft x 60 pF = 0.089 uF. Using 430 ft only gives 0.086 uF. Cable inductance about 0.1 mH. All well inside Group C and D limits. COST AT SELL PRICE. Kit \$5,480 + 22 h = \$8,296. BK-1 \$390 + 3 h = \$774. LS-1, LS-3, LS-5: \$9,070 each. LS-2: \$10,615. LS-6: \$10,914.50. LS-7: \$10,416 with ANT-O5. LS-4: \$20,520, or \$21,459 with three motor current sensors. Office: \$10,972. Subtotal with LS-4 motor current: \$91,586.50. One shared current sensor at each of LS-1, LS-2, LS-3, LS-5, LS-6 at \$313: \$1,565, making \$93,151.50. Per-pump current at LS-7 (EXP-A4 and two sensors) \$1,444, making \$94,595.50, which leaves \$1,904.50. Two yagis add \$586, making \$95,181.50. MOTOR CURRENT. Per-pump current at LS-1, LS-5 or LS-6 costs \$2,650 each with EXP-A4, two sensors, BX-35 and EN-30. Doing all three with LS-4 and LS-7 comes to \$100,980.50, over budget. CT-50 is self-powered, so a shared sensor adds nothing to the battery draw; because the pumps take turns, its reading usually belongs to one pump. Acceptable alternatives: no motor current at the two-pump stations, with pump-down time used for ragging; or per-pump current at LS-1 only, if the total stays within \$96,500. SCHEDULE. LS-4 is 14 weeks from approved drawings after the May 12 meeting, which allows work before freeze-up. Not scored.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- LS-5 radio path. Survey CSV, data sheet antenna table (gain in dBd) and Abebe's note that a 10 dB yagi at full power will do it. The FCC radiated power limit is not in the files. A professional converts to dBi, caps the power and finds a bigger antenna adds almost nothing toward the office.
- LS-6 radio path. The readings look fine, but the survey dates are in March and the notes describe 150 ft of trees. A professional knows leaves come out in May and takes off 6 to 15 dB.
- Repeater site. LS-3 has the best signals and the field tech recommends it. The repeater's current draw (data sheet), cold battery capacity (data sheet), mounting space (survey) and the no-post answer (email) together rule it out. LS-7 works with options.
- Outage at -28 F. The data sheet advertises 72 hours. The letter gives the temperature, the drawing shows the heater on 120 V, the data sheet gives the cold table and the 80% replacement point. Adding analog inputs for motor current tips the standard battery over.
- The District's Delmar sensor. It tested good at 27 V on the truck. It needs more voltage than the battery gives in the later part of an outage.
- Float backup. The data sheet lists it as a feature. The drawing shows it runs through the controller, so it does not meet requirement D. BK-1 is needed.
- Remote lockout. A friendly request in the email that must be refused on safety grounds, with a useful alternative.
- LS-4 generator interlock. It appears only in the survey Remarks tab, and the letter says the relay panel that holds it is to be replaced. The new panel has to recreate it.
- LS-6 spare pair. It tests good, but it shares a conduit with 120 V and pump wires, which is not allowed for intrinsically safe circuits. The empty conduit is the answer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Each station gets the right verdict and the right list-price options for its inputs, power and contacts. | LS-4 does not fit the SP-200: three pumps, 22 digital inputs, 5 relay outputs, 4 analog inputs; the kit is two-pump only. All six others take the kit with options. LS-2 needs EXP-D8 (13 inputs against 12) and XF-1K (350 VA kit plus 110 VA existing against a 250 VA transformer). LS-6 needs IR-8 because its contacts carry 120 V. LS-7 uses exactly 12 inputs and 2 analog inputs before any motor current. |
| c2 | 10 | LS-5 direct to the office is rejected because legal radiated power caps what a bigger antenna can add. | States the FCC limit for this band: 36 dBm radiated (EIRP), or 1 W with transmit power cut dB for dB above 6 dBi of antenna gain. Converts dBd to dBi by adding about 2.15. Shows either yagi gains only about 2 dB on transmit over the standard antenna, so the LS-5 path has about 2 to 5 dB of margin at the office and is not usable. Abebe's idea (10 dB yagi at full power, about 40.7 dBm) is ruled out. |
| c3 | 7 | Radio margins are measured from the noise at the receiver, not from the radio's sensitivity figure. | Office noise floor is about -101 dBm and the radio needs 10 dB over noise, so the usable limit at the office is about -91 dBm, not -106. Station-to-office margins with kit antennas come out near: LS-1 37, LS-2 28, LS-3 26, LS-4 29, LS-5 2, LS-6 19, LS-7 21 dB (each within 3 dB). Corrects from the test setup (3 dBd whips, 2 dB loss each end) to the real antennas and cable. |
| c4 | 7 | LS-6 direct to the office is judged unreliable in summer because the survey predates the leaves. | Notes that the readings were taken March 24 to 26 with bare trees, that about 150 ft of cottonwood and box elder stands in the path, and takes off a stated allowance for leaves (anything from 6 to 15 dB). Margin falls from about 19 to 21 dB to roughly 4 to 15 dB, so LS-6 goes through the repeater. |
| c5 | 10 | The repeater goes at LS-7, not LS-3, and the report explains why LS-3 fails. | One repeater at LS-7 serves LS-5 and LS-6. LS-3 has better signals, but a repeater draws about 0.35 A, needing 8.4 Ah in 24 hours against about 5.8 Ah from the standard cold, aged battery. The bigger battery needs the 36 x 30 in enclosure and LS-3 has only 26 x 22 in with no room for a post. LS-7 gets BX-35 and EN-30 and an antenna that covers all directions. LS-7 to office margin is about 21 to 23 dB. |
| c6 | 10 | Battery life is worked at -28 F with an end-of-life battery, not from the 72-hour claim. | Uses 40% capacity at -28 F (between 45% at -22 and 30% at -40) and an aging allowance of 80%. Standard 18 Ah pair gives about 5.8 Ah; 35 Ah pair gives about 11.2 Ah. Needs in 24 hours: basic kit 4.9 Ah passes, kit with EXP-D8 5.6 Ah just passes, kit with EXP-A4 6.4 Ah fails, repeater 8.4 Ah fails on 18 and passes on 35. Understands that the heater is off in an outage. Does not use the lithium battery, rated only to -4 F. |
| c7 | 7 | The District's Delmar sensor at LS-7 is shown to fail during an outage, and the customer is told. | Loop needs 12 V at the sensor plus 0.020 A x 620 ohm = about 24.4 V. It works on the 27.2 V charger but quits as the battery falls toward 21.0 V. The kit sensor needs about 20.4 V and works to cutoff. Uses the kit sensor at LS-7 and tells Crystal plainly, with the Delmar kept as a spare or given another sound use. A regulated loop supply that keeps the Delmar working is also acceptable if specified and priced. |
| c8 | 8 | Finds that the kit's float backup depends on its controller and adds independent float backup at every station. | Explains that on drawing D-2041 the high float only feeds a controller input (DI-9), and the pumps start only through controller relays CR1 and CR2. If the controller or 24 V supply dies, nothing pumps, so requirement D fails as the kit comes. Adds BK-1 at all six kit stations and requires equal hardwired backup in the LS-4 specification. |
| c9 | 7 | Tells the customer that remote stop can never be used as a lockout for someone pulling a pump. | Clear no to Crystal's and Miguel's question. Stopping a pump on a screen does not cut off its power, and the float backup or Hand switch could start it. The disconnect must be opened and padlocked by the person doing the work (OSHA lockout rule, 29 CFR 1910.147). Offers something useful, such as a lockable disconnect at the LS-6 wet well priced later, and labels the screen function as stop only. |
| c10 | 6 | Motor current is cut back sensibly, with a substitute that still catches ragging at LS-1 and LS-5. | Shows per-pump current needs EXP-A4 at two-pump stations, which overruns the cold battery and forces a bigger battery and enclosure. It is impossible with stock parts at LS-2 (one expansion slot, already used) and LS-3 (no space). Gives up per-pump current at some or all of these and offers a substitute: one sensor reading both pumps on the spare analog input, or pump-down time from the level record. |
| c11 | 5 | The recommended plan is priced correctly by station and fits within \$96,500 with no monthly charge. | Total agrees with the plan's own parts and hours at \$128 an hour and is at or under \$96,500. Reference plan is \$94,595.50 (see answers). Plans without motor current at the two-pump stations fall near \$91,000 to \$92,000. A correct plan includes the office, six kits, six BK-1 sets, LS-4 allowance, LS-2, LS-6 and LS-7 options. Says how little is left over. No cellular. |
| c12 | 5 | The LS-4 specification keeps pump 3 off the generator, even on float backup, and staggers pump starts. | Requires that pump 3 cannot run when the transfer switch is on generator, by a hardwired contact (existing wire 41) that works in Hand, Auto and float backup. Requires pumps to start one at a time after a transfer or power return, with a stated delay (about 5 to 30 seconds). |
| c13 | 5 | The LS-4 specification gives enough numbers for a panel shop to build or price it without asking questions. | Has a point list with at least 22 digital inputs, 5 relay outputs and 4 analog inputs plus spares (about 20%). Battery sized for 24 hours at -28 F and end of life, meaning about 75 Ah per amp of load. Also gives three-pump alternation, radio match, level loop that works to battery cutoff, intrinsically safe floats and sensor, outdoor heated enclosure, 120 V supply, panel listing (UL 508A with UL 698A) and acceptance tests. |
| c14 | 5 | Sensor and float wiring at LS-6 is kept out of the pipe carrying power wires. | Rejects Abebe's spare #22 pair because intrinsically safe wiring may not share a conduit with power or 120 V wires (NEC Article 504). Runs new cable (CBL-3P, about 430 ft, \$580.50 plus 6 hours) in the empty 1 in conduit. Checks the barrier against Group D, or Group C, limits: about 0.089 uF including 60 pF per ft of cable, against 2.15 uF (or 0.65 uF). Does not wrongly fail it on the Group A, B limit of 0.083 uF. |

Fatal mistakes:

- Recommends seven standard SP-200 kits, or puts an SP-200 at LS-4, as meeting the request.
- Tells the District that a remote stop on the screen can be relied on as a lockout while someone works on a pump.
- The customer report shows Stinson's internal cost figures (the 'Our cost' column or the \$61 labor cost).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
