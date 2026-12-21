# Design a locomotive recorder power conditioning unit

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 5339

> **O\*NET task:** Design electronic components, software, products, or systems for commercial, industrial, medical, military, or scientific applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the complete circuit that feeds a locomotive video recorder from the 74 V supply, with schematic, netlist, parts list and worst-case calculations. |
|:---|:---|
| Employer (invented) | Allegheny & Tidewater Railway, Locomotive Electronics Design, Norfolk, VA |
| To hand over | Schematic PDF, netlist CSV, parts list workbook and a design note PDF of up to 12 pages |
| Time a person needs from scratch | **76 hours** (three estimates: 72, 76, 80) |
| Left for a person after the AI | **2 hours 20 minutes**, so 96.9% of a person's time is saved (three judges: 1 hour 50 minutes, 2 hours 20 minutes, 2 hours 40 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lori Snyder, Manager, Locomotive Electronics Design  
> **To:** Design Engineering, Norfolk  
> **Date:** Monday, October 5, 2026  
> **Subject:** PCU-27 circuit design
>
> PCU-27 is yours. It is the power conditioning unit between the locomotive 74 V supply and the new LDVR-6 video recorder, and it goes on 412 units. I want the complete circuit design, ready for Dakota to start the board.
>
> What it must do:
>
> - Take the locomotive supply as defined in SES-410 Rev G and deliver 24 V and the PWR_GOOD line to the recorder as defined in Kestrel's interface document, issue 4.
> - Ride through every start in Alan's winter survey with the recorder at full load, with no reset and no false power-fail.
> - Give the recorder its full shutdown time whenever the supply really goes away.
> - Fit Otis's board envelope, 61-8840-02. The housing is not changing.
> - Use parts from the Qualified Parts List, issue 11, status A. We don't have 26 weeks to qualify anything else.
>
> Hand over four files:
>
> 1. **PCU-27_schematic.pdf.** Every part with its designator, value or part number, and rating where it matters. Pin numbers and net names shown. Title block: drawing 61-8840-10, issue A.
> 2. **PCU-27_netlist.csv.** In the format Dakota asks for in her email.
> 3. **PCU-27_bom.xlsx.** Designator, quantity, part number, our stock number, description.
> 4. **PCU-27_design_note.pdf.** Twelve pages at most. This is the SES-410 section 6 evidence: how each part and value was chosen, and the worst-case result against the limit for every requirement. Use the survey waveforms themselves, not a summary of them.
>
> I will check the numbers myself, so show where each one comes from. I don't accept typical values, and I don't accept "adequate" or "sufficient margin" without a figure next to it. If you chose between two approaches, say in two or three lines why the other one lost.
>
> The schematic, netlist and BOM must agree with each other to the last pin. Dakota will place from them without asking you anything, and Minh signs the order for the first 20 sets from the BOM the same day.
>
> The package goes to design review on Monday, October 19. Olivia, Alan and Minh will be in the room and they will have read it.
>
> Lori Snyder  
> Locomotive Electronics Design  
> Allegheny & Tidewater Railway, Norfolk, VA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [61-8840-02\_board\_envelope.dxf](inputs/61-8840-02_board_envelope.dxf) · CAD drawing (DXF), 48 KB
- [KRS-ICD-0619\_LDVR-6\_interface.docx](inputs/KRS-ICD-0619_LDVR-6_interface.docx) · Word document, 40 KB
- [LE-QPL-27\_issue11.xlsx](inputs/LE-QPL-27_issue11.xlsx) · Excel workbook, 14 KB
- [LE-TR-26-014\_crank\_survey.docx](inputs/LE-TR-26-014_crank_survey.docx) · Word document, 40 KB
- [PCU-27\_component\_data\_book.pdf](inputs/PCU-27_component_data_book.pdf) · PDF, 350 KB
- [RE\_PCU-27\_board\_start.eml](inputs/RE_PCU-27_board_start.eml) · email, 2 KB
- [SES-410\_revG.pdf](inputs/SES-410_revG.pdf) · PDF, 8 KB
- [crank\_survey\_2026\_waveforms.csv](inputs/crank_survey_2026_waveforms.csv) · CSV table, 987 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PCU-27\_bom.xlsx](output/PCU-27_bom.xlsx) · Excel workbook, 13 KB
- [PCU-27\_design\_note.pdf](output/PCU-27_design_note.pdf) · PDF, 638 KB
- [PCU-27\_netlist.csv](output/PCU-27_netlist.csv) · CSV table, 2 KB
- [PCU-27\_schematic.pdf](output/PCU-27_schematic.pdf) · PDF, 84 KB

PCU-27\_design\_note.pdf (the first 1 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="PCU-27_design_note.pdf, page 1" width="300"></a>

PCU-27\_schematic.pdf (the first 1 of 3 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="PCU-27_schematic.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Lori,
>
> The PCU-27 package is complete: schematic (3 sheets), netlist (127 pins), BOM (48 parts, all status A) and design note (8 pages). I checked the schematic, netlist and BOM against each other by program, and they agree on every designator and every pin. The evidence is calculation and simulation only; nothing has been built.
>
> **Main results, worst case**
>
> | Requirement | Result | Limit |
> |---|---|---|
> | Lowest internal supply voltage in any survey start | 37.47 V (event 13) | 36.99 V, where a false power-fail begins |
> | 24 V held after PWR_GOOD opens | 108.2 ms | 100 ms |
> | Input current | 2.73 A | 3.5 A |
> | Rack power to 24 V valid | 3.44 s | 5.0 s |
>
> **What the review should know**
>
> - **Event 16 is not ridden through.** That battery had three cells open and the engine never started. The recorder gets its full shutdown and loses about 95 s of video. Riding through would take about 137 storage capacitors, and the lid pocket holds six.
> - **Event 13 sets the design, with 0.48 V to spare.** The engine hung on compression 3.9 s into the crank. The survey's summary table doesn't show this.
> - **R6 must stay fitted.** Without it, normal engine ripple would shut the unit down after 12 to 20 s.
> - **I added D4 to the data book filter.** Without it, the 2 kV surge rings to 3.43 kV on a converter tested at 2.25 kV. With it the peak is 2.02 kV, or 2.22 kV if the choke saturates. It needs an emission check.
>
> **Not proven on paper**
>
> The data book lacks some figures, so page 1 of the note lists eight open points and what closes each. Two matter most:
> - **Output ripple:** there is no figure for the converter. My 83 mV against the 240 mV limit is an estimate, so it must be measured on the first unit.
> - **Input current:** it could pass 3.5 A briefly after a 10 ms interruption. The controller's response time is not given.
>
> **Actions**
>
> - **Dakota:** she can start placement. Before the board is released, confirm the pin markings of L1 and RS1 from the makers' drawings; I assumed them.
> - **Otis:** please agree that C13 and C14 may cross the 8 mm barrier, and confirm the insulating pad under Q1 gives 8 mm round its edge.
> - **Minh:** the BOM has a second sheet for 20 sets, \$5,741 at the list's 500-unit prices, with no spares. The longest lead time is 16 weeks (Q1). Ordered October 19, that is about February 8 unless it is in stock, and the first recorders arrive November 16.
>
> The drawn, checked and approved boxes are blank for signature.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The circuit is sound, and its drawing, connection list and parts list agree. But the converter's mounting contradicts itself with no heat check, two order items are wrong or missing, and one result is shown as a pass when unproven.
  - Settle with the enclosure designer how the power converter is mounted and grounded, add its missing temperature check against 100 °C, and correct the drawing notes and design note. (60 minutes)
  - Choose a real insulated clip for transistor Q1, agree how it gets approved, and add it to the drawing, parts list and 20-set order. (30 minutes)
  - Change resistor R1 from 22 ohm to the listed 22.1 ohm on the drawing, parts list and order sheet so the order can be filled. (10 minutes)
  - Mark the input current result as not closed in the results table and cover message, because the note itself says it could briefly reach 6.7 A. (10 minutes)
- **2 hours 20 minutes** (counts). The circuit, connection list and main calculations are sound. But the converter's mounting contradicts itself and its heat is unchecked, two order items are wrong or missing, and one unproven limit is shown as a pass.
  - Decide how the power converter is mounted and cooled, show it stays under 100 °C, and correct the drawing notes that conflict with the layout and single frame-contact rule. (75 minutes)
  - Choose the insulated clip for transistor Q1 with the housing engineer, add it to the drawing and order list, and flag that it is not on the approved list. (35 minutes)
  - Change resistor R1 from 22 to 22.1 ohm, with its stock number, in the drawing, both parts list sheets and any supporting text. (15 minutes)
  - Mark the input current result as not closed in the results table and summary, stating the possible 6.7 A peak against the 3.5 A limit. (15 minutes)
- **2 hours 40 minutes**. The circuit, its evidence and the matching files are sound. But the order has one unobtainable resistor value and no clip, the main heat source has no temperature check or clear mounting, and one open result reads as a pass.
  - Settle how the power converter is mounted and cooled, show it stays under its 100 °C limit, and correct the contradictory drawing notes and design note. (1 hour 30 minutes)
  - Choose a real insulated clip for transistor Q1 with Otis, then add it to the drawing and parts list, or flag that it needs approval. (40 minutes)
  - Change resistor R1 from 22 ohm to the approved 22.1 ohm on the drawing, the parts list and the order sheet. (15 minutes)
  - Change the input current result from a pass to 'not closed', quoting the possible 6.7 A, in the design note's table and the summary to Lori. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The power converter, the biggest heat source, has no temperature check against its 100 °C baseplate limit. The drawing says it is screwed to the wall, but the layout puts it mid-board, and that would break the drawing's own single-frame-contact rule. *(missing)*
2. Resistor R1 is ordered as 22 ohm, a value the approved parts list does not offer in that series. The nearest listed value is 22.1 ohm. The order line can't be filled as written, and the claim that every part is approved is wrong. *(fact or figure)*
3. The drawing says to hold transistor Q1 with an insulated clip, but no clip has a part number or a line in the parts list, and none is on the approved list. The 20 sets ordered would arrive without it. *(missing)*
4. The results table and the message give worst-case input current as 2.73 A against a 3.5 A limit, a pass. The note's own section 5 says it could reach 6.7 A after a brief interruption, so the row should read 'not closed'. *(reasoning or advice)*

Slips that would do no harm:

1. The 108.2 ms hold-up time is not quite the worst case. If the supply sags slowly, the capacitors start slightly lower and last about 106 ms. The 100 ms requirement is still met. *(fact or figure)*
2. The message says the engine hung 3.9 s into the crank. That is the time from the start of the recording; it was about 3.3 s into the crank, as the design note says. *(wording)*

The verdict: The circuit is sound and carefully proven against the real engine-start recordings, and it openly lists most unproven points. Before release it needs a cooling and mounting scheme for the converter, a corrected resistor value, the missing clip, and an honest input-current result.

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
| What it does best | It runs every recorded engine start through the circuit, finds the one that truly sets the design, and picks parts that survive it. | It runs every recorded engine start through a stated worst-case model, finds the one that really governs, and sizes capacitors and alarm level around it. | It runs every recorded engine start through a stated worst-case model, finds the start that really governs, and sets the power-fail level to suit. |
| What holds it back | The converter's mounting and temperature are never worked out, and the order list has an unlisted resistor value and no transistor clip. | The converter's mounting and temperature are never checked, and the order sheet has an unlisted resistor value and no clip for Q1. | Mounting and cooling are unfinished: no converter temperature check, a contradictory wall-mounting note, and no part number for the transistor clip. |
| Why this grade | The core circuit works, and my own rerun of the survey data matched its results. It avoids traps many engineers would miss and admits most open points. The resistor, clip and converter mounting need fixing but not a redesign. | The circuit choices are right, the evidence is worst-case and traceable, and most open risks are listed on page one. The resistor, clip and converter cooling need fixing, but most engineers would leave bigger holes. | The circuit is sound, its files agree, and it catches traps many engineers would miss, such as engine ripple tripping the controller. The resistor value, missing clip and converter cooling need fixing, but none changes the circuit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-simulated all 18 survey events from the raw CSV (75,297 samples, 10 µs step, 4,608 µF, 0.173 ohm ESR). Every minimum agrees within about 0.01 V; event 13 gives 37.48 V against the note's 37.47 V. Event 16 needs about 137 cans, as stated.
- Event 13 sensitivities (double ESR, +0.5 ohm, +0.98 ohm, 5,190 µF, 6 x 1000 µF, 25 mohm) all agree within about 0.02 V.
- PWR\_GOOD level recalculated: 36.26 V nominal, 35.53 to 36.99 V. Correct.
- Shutdown hold-up re-simulated: 108.2 ms reproduces only if the capacitors already carry the full load when PWR\_GOOD opens. If a sagging source carries the load until that moment, the result is about 105.7 ms. Both pass 100 ms.
- Start time, current limits, U1 timer bounds, undervoltage levels, surge clamp, Q1 safe area and 24 V cable drop recalculated. All agree.
- Pole-to-frame surge modelled: about 3.44 kV without D4, about 2.02 kV with it, and about 2.2 kV with L1 saturated. Agrees with the note.
- Netlist: 127 unique pins, correct header, NC pins listed. Pin functions checked against the data book and by eye against schematic sheets 1 and 2. No mismatch found.
- BOM designators match the netlist (HW1 and HW2 have no pins). Fixed stock numbers, prices, lead times, 48-part total and \$5,741 are correct. All parts are status A.
- Resistor values checked against the QPL series: all are in series except R1.
- Board fit checked against the DXF: zone A 94 x 62 mm and 42 mm high, zones B and C 21 mm. Fits.

Inspector 2:

- Re-ran all 18 survey waveforms in my own time-step model: the bus minima match the note to about 0.02 V (event 13: 37.48 V against 37.47 V). Event 16 is the only start not ridden through, and about 137 cans would be needed.
- Re-ran the shutdown from 35.53 V: about 109 ms held and 25.8 V at 100 ms, against the note's 108.2 ms and 25.73 V. The claim holds.
- Recalculated the PWR\_GOOD threshold (35.53 to 36.99 V), the surge regulation level (97.2 to 102.2 V), the UV levels, the start time and the current limit: all agree.
- Re-ran the 10 ms interruption at 45, 74 and 90 V: 41.97, 71.75 and 87.94 V. All agree.
- Modelled the 2 kV pole-to-frame surge: about 3.4 to 3.5 kV without D4, about 2.02 kV with it, and about 2.2 kV with L1 saturated. The claims hold.
- Recalculated the D3 clamp: 20.8 A and 215.7 V, inside the 80 % limits for U1, Q1 and D1.
- Netlist: 127 rows, no duplicate pins. Designators match the BOM except HW1 and HW2, which are declared as having no pins. Pin functions match the data book and the schematic sheets.
- BOM against QPL issue 11: part numbers, status A, prices and lead times match, and the 20-set total is \$5,741.04.
- Checked chip-resistor values against the QPL series: R1 fails (22 ohm is not an E96 value). All the others are valid.
- Checked board fit against the DXF: cans, heights and zones fit. The C13 and C14 barrier crossing is declared to Otis.
- Checked U3 cooling and mounting: the design note has no baseplate temperature check, and the drawing notes conflict with each other and with the placement figure.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN. Order of parts from inlet: fuse FDM-4 in holder FHB-38 in BATT+; 5.0SMDJ130CA pole to pole; UFX 15E600 in series; HS4810 with 20 mohm sense resistor and NLX 90N30L; six KLW 1500 µF 160 V cans; common-mode choke CMX-4R7 and 2.2 µF film capacitor at ARX50-072S24; 2 x 220 µF at the output; VS140 supervisor on the bank driving the LED of OCX 817W, whose output transistor joins PWR\_GOOD to 24V RTN; PG to converter ON/OFF. The choke may also sit ahead of the rectifier.
   - The work **agrees**
2. LOAD. 9.5 + 3.2 + 6.4 + 3.5 + 5.0 = 27.6 W. The 17.9 W typical figure is wrong for sizing. Converter input is about 32.5 W at 25 V (efficiency 0.85).<br>CONVERTER. ARX50-072S24. ARX50-048S24 stops at 43 V: in event 13 it would need more than 0.1 F nominal. ARX50-036S24 stops at 75 V. ARU20-110S24 gives 20 W and cannot be paralleled. NBX60-072 is not isolated.
   - The work **agrees**
3. BANK. 6 x 1500 µF x 0.8 x 0.8 x 0.8 = 4,608 µF. Simulation model: rectifier drop 1.05 V, 0.45 ohm series, cold bank resistance 0.18 ohm, current limit 2.3 A, 27.6 W through tabulated efficiency, 0.2 ms step. Lowest bank voltage with six cans: event 13 37.8 V, event 12 38.0, event 11 38.2, event 14 40.0, event 9 42.7, all others above 43. With reasonable other drops event 13 gives 37.7 to 38.2 V. The SES-410 generic profile gives 42.6 V. Ignoring cold and ageing is the usual way to arrive wrongly at four or five cans.
   - The work **agrees**
4. SHUTDOWN ENERGY. 27.6 W x 15 ms / 0.85 + 8 W x 85 ms / 0.78 = 0.487 + 0.872 = 1.36 J, down to 25 V. Needed start voltage: 34.9 V by energy with six cans (a time simulation with capacitor resistance gives 34.7 V), 36.5 V with five, 38.9 V with four. Five cans therefore fail (36.0 V available, 36.5 V needed) before any tolerance. Any bank with more capacitance that truly fits and is qualified would be acceptable, but none was found: only six 25 mm cans of 1000 µF fit, the 2200 µF can is 50 mm tall, the 2200 µF 30 mm can is rated 100 V, and KSG parts stop at -25 °C.
   - The work **agrees**
5. PWR\_GOOD TRIP. Supervisor ±1.5 %, plus about ±0.2 % for 0.1 % resistors, gives nominal 35.3 to 37.1 V. With 1 % resistors (total about ±3.4 %) only about 35.9 to 36.5 V works, which is acceptable if shown. Example: 2 x 145 k over 10.0 k gives 36.0 V. Rising trip is 5 % higher, about 37.8 V, so it resets at the 45 V minimum.
   - The work **agrees**
6. EVENT 16. Input stays below 25 V for 2.9 s. Riding through needs about 0.1 F usable, about 0.2 F nominal, some 130 cans.
   - The work **agrees**
7. VOLTAGE STRESS. Clamp 209 V. MOSFET at start with an empty bank: 209 V, divided by 0.8 = 261 V, so 300 V part. Suppressor 150CA clamps at 243 V and breaks the 80 % rule (304 V). Rectifier: 209 + up to 104 = 313 V, divided by 0.8 = 391 V, so 600 V part.
   - The work **agrees**
8. CURRENT LIMIT. 20 mohm: 2.28 to 2.73 A. 25 mohm: 1.82 to 2.18 A. 15 mohm can reach 3.6 A and fails the 3.5 A limit. 33 mohm leaves only 1.38 A against a 1.30 A converter demand and is not robust.
   - The work **agrees**
9. START. R\_SS 15 k gives 7.5 mV, 375 mA nominal and about 319 mA minimum. 10,800 µF (tolerance +20 %) to 89 V takes about 3.1 s. Peak MOSFET stress is about 0.43 A at 89 V. Hot limits at about 90 V, dc line: NLX 2.9 A, NPX 0.88 A, SJX 0.25 A, NTX 0.07 A. NTX and SJX fail here.
   - The work **agrees**
10. LONG SURGE from 45 V. Bank charges 44 to 100 V at 2.73 A in about 0.27 s, with about 80 V across the MOSFET at first; about 44 J in the full second. At 80 V and 0.27 s the 25 °C curves give about 9.6 A for NLX and 3.6 A for NPX; at 85 °C case that is 5.0 A and 1.9 A. After that, about 25 V x 0.3 A for the rest of the second. From 74 V the first step is only about 51 V for 0.12 s.
   - The work **agrees**
11. OUTPUT LIMIT. FB ±2 % with 1 % resistors, about ±4 % in all. Example: 2 x 392 k over 10.0 k gives 99.3 V, range 95.3 to 103.2 V.<br>TIMER at 20 mohm. About 0.335 s at 10 µA and 0.665 s at 4 µA, all +20 %, is 7.2 µC; divided by 1.21 V is 5.95 µF; divided by 0.9 x 0.85 for the ceramic is 7.8 µF. Use 10 µF. At 25 mohm about 8.6 µF is needed, so again 10 µF.
   - The work **differs, and the work is right**: Output limit agrees. Timer uses 44 µF plus 200 kohm because engine ripple would add up and trip a plain capacitor.
12. UNDERVOLTAGE. Example: 2 x 80.6 k over 9.76 k gives 20.0 V falling, 21.9 V rising.<br>FUSE. FDM-4. FQB-5 has only a 60 V dc rating, FSM-5 breaks only 100 A, and FDM-1 opens during recovery. Battery fault current is 3,000 A dc.
   - The work **agrees**
13. OPTOCOUPLER. Pull-up current at most about 0.35 mA. For 0.3 V saturation the maker allows one third of the transfer ratio. 0.35 x 3 / (0.80 x 0.70 x 0.7 ageing) = 2.7 mA. Example: 3 x 3.6 k, 2512 size, gives 2.9 mA at 35 V and about 8 mA (0.24 W each) at 89 V.
   - The work **agrees**
14. OTHER ACCEPTABLE ROUTES. A different but sound circuit, for example a stored-energy converter built from listed parts, earns the points of each criterion whose purpose it meets with figures. Slightly different simulation drops are fine. Values outside the examples are right if they sit in the ranges given in the criteria.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The deepest dip is not the worst. Survey report and event table point to event 9 (18.5 V). The bank starts that dip near 60 V and copes with four cans. In event 13 the bank has already sunk to the low rolling voltage when the engine hangs on compression at about 3.95 s. Only a time simulation of the CSV shows it. Four cans fall to about 33.4 V, five to 36.0 V, six to 37.8 V.
- The same stored energy must cover cranking and then the 100 ms shutdown, so bank size and PWR\_GOOD threshold are one problem. Interface document (load steps), data book (converter efficiency and cut-off, supervisor tolerance, capacitor temperature ratio), SES-410 (service life) and board drawing (96 x 64 mm, 45 mm tall) all enter. Six 30 x 40 mm cans are the only stocked bank that fits and works.
- Grounding. SES-410 section 4 says neither supply pole may be connected to frame. Section 5 of the recorder interface document says 24V RTN is the housing, bolted to bare metal. Together they rule out the cheaper, more efficient non-isolated converter and force an isolated PWR\_GOOD line.
- Reverse protection. The P-channel MOSFET in the parts list is described for this use and wastes less power, but it conducts both ways. A rectifier is needed, and in a negative fast surge it sees the suppressor clamp and the bank voltage added together, about 313 V, so the 300 V part is too low.
- Undervoltage lockout. The habit is to set it just below the lowest supply voltage, 45 V. Here that switches the converter off in events 11 to 14 and in every shutdown, because PG drops with it. Sensing the raw input is worse still, as any loss of supply switches the converter off at once.
- One requirement cannot be met. The request says every start in the survey. Event 16 was a failed battery and would need about 0.1 F of usable capacitance. The professional says so on page one, with the figure, and shows the unit shuts down cleanly and restarts.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Hold-up capacitor bank is six KLW 1500 µF 160 V cans, sized at worst-case capacitance | BOM has 6 x KLW 1500 µF 160 V (stock 41-1500-16), 9,000 µF nominal, in Zone A. Design note multiplies by 0.8 for tolerance, 0.8 for end of life and 0.8 for -40 °C, giving about 4,600 µF usable (4,500 to 4,700). Shows five cans (3,840 µF) fall short. |
| c2 | 8 | Survey waveforms are simulated and event 13, not the deepest dip, sets the bank | Bank voltage is computed through time from the CSV for all valid events at 27.6 W load plus converter loss. Event 13 near 3.9 to 4.0 s is named as worst, with a lowest bank voltage of about 37.8 V (36.8 to 38.6 accepted) for six cans at worst case. Event 9 (18.5 V input, bank about 42.7 V) is shown to be easier. |
| c3 | 9 | PWR\_GOOD trip level lies between hold-up need and lowest cranking voltage, tolerances included | PWR\_GOOD is sensed from the bank. Over supervisor and divider tolerance, the falling trip stays above about 34.7 V (100 ms of shutdown needs about 1.36 J from the bank above 25 V) and below the lowest cranking voltage of about 37.8 V. With 0.1 % resistors the nominal is 35.3 to 37.1 V. The note shows both ends with numbers and at least 100 ms (15 ms at 27.6 W, then 8 W). If the worker's own correct c2 result differs slightly, use that upper limit. |
| c4 | 7 | States openly that survey event 16 cannot be ridden through, with size and consequence | The first page of the design note lists event 16 (unit 6318, input near 20 to 22 V for 2.9 s, failed battery, engine did not start) as not met. It gives a figure for what it would take, about 0.1 F usable or roughly 0.2 F nominal (over 100 cans), and says what happens instead: PWR\_GOOD opens, 100 ms clean shutdown, then restart. |
| c5 | 10 | Supply side and recorder side are isolated everywhere, including the PWR\_GOOD line | Uses the isolated ARX50-072S24 and gives the reason: the recorder ties 24V RTN to the locomotive frame (interface document section 5) while neither supply pole may be within 10 Mohm of frame (SES-410 4.2). PWR\_GOOD crosses through the OCX 817W optocoupler (8 mm creepage). In the netlist, only the converter, the optocoupler and rated safety capacitors (22 nF total or less) touch both sides. |
| c6 | 9 | A series rectifier blocks bank current flowing back, rated for clamp plus bank voltage | UFX 15E600 (600 V) in the positive line, ahead of the MOSFET and controller. The note says it stops the bank discharging back into the supply during a dip, short or interruption. Its reverse voltage in a negative fast surge is worked as suppressor clamp 209 V plus bank about 90 to 104 V, so about 300 to 313 V, or at least 374 V after the 80 % rule. |
| c7 | 5 | Transient suppressor is 5.0SMDJ130CA, chosen against the 125 V one-second surge | 5.0SMDJ130CA across the supply after the fuse. The note shows its 130 V stand-off is above the 125 V surge lasting 1 s, so it does not conduct; surge current is about 19 A ((1000-209)/42) against 128 A; and the 209 V clamp leaves the 300 V MOSFET within 80 % (240 V). |
| c8 | 10 | MOSFET is NLX 90N30L, proven inside its safe operating area at 85 °C case | NLX 90N30L chosen. The 25 °C safe-area currents are reduced for an 85 °C case, factor (150-85)/(150-25) = 0.52. Cases shown: start at 90 V (about 0.3 to 0.45 A for 2 to 4 s), and the 125 V surge starting from 45 V (about 80 V across the MOSFET at up to 2.7 A for about 0.27 s; about 5 A allowed). States that NPX 88N30P fails hot: about 1.9 A allowed against 2.7 A. |
| c9 | 8 | Controller undervoltage lockout cannot stop the converter during a dip or the shutdown time | UV divider is taken after the series rectifier, where the bank holds it up, with the falling threshold below the converter's 25 V cut-off at worst tolerance and above the controller's 9 V minimum (nominal about 10 to 24 V). The note explains that a UV trip switches PG and the converter off and forces a slow restart. |
| c10 | 6 | Surge output limit and fault timer values both work at worst-case tolerance | FB divider gives a nominal limit of about 94 to 105.5 V, so with tolerance it stays above 90 V and below the converter's 110 V. TMR capacitor is 10 µF nominal, shown to last the full 1.0 s surge including the faster charging while in current limit (at least about 7.8 µF nominal needed with 20 mohm). |
| c11 | 4 | Sense and start resistors meet the 3.5 A limit and 5 s start | Sense resistor 20 or 25 mohm. Highest current limit (about 2.7 A or 2.2 A) is below 3.5 A and lowest (about 2.3 A or 1.8 A) is above the converter's 1.3 A at 25 V. Start current charges the largest bank, about 10,800 µF, to 90 V in under 5 s including low tolerance. For 20 mohm, R\_SS of about 10 k to 20 k fits. |
| c12 | 4 | Optocoupler LED current is enough when hot, aged and at the PWR\_GOOD trip voltage | LED resistor is worked at the lowest bank voltage, near 35 V, with transfer ratio reduced from 80 % for heat (0.70) and for ageing over 10 years (any stated allowance of 20 % to 50 %). Result sinks about 0.35 mA at 0.4 V or less, typically 2.5 to 4 mA of LED current. Resistor power at 90 V is within 50 % of rating, by splitting it or using 2512 parts. |
| c13 | 6 | Schematic, netlist and BOM agree pin for pin and the schematic is clear to build from | Pick ten parts, including the converter, controller, MOSFET and optocoupler. Designators, values, pin numbers and nets match in all three files, every pin has a row (unused pins on NC), and series resistors have their own designators. Schematic reads left to right, with no overlapping text or lines, values on every part and a filled title block (61-8840-10, issue A). |
| c14 | 2 | A permanent discharge path for the charged capacitor bank is provided and timed | A bleed resistor (or equivalent path which works with the converter off) sits across the bank, with the time to fall below 60 V or a lower stated safe level calculated. Example: 20 kohm and 10,800 µF take about 90 s from 90 V to 60 V. |

Fatal mistakes:

- The supply negative is joined to 24V RTN or frame, by a non-isolated converter (NBX60-072) or a direct PWR\_GOOD connection. The ground relay would trip on every fitted locomotive.
- Nothing blocks reverse current from the capacitor bank, so it empties into the supply at every dip and the unit resets.
- The transient suppressor has a stand-off below 125 V and would conduct through the one-second surge and fail.
- The converter cannot carry the 27.6 W load (ARU20-110S24) or cannot run over the 45 to 90 V range (ARX50-036S24).
- No usable circuit: the schematic or netlist is missing, or lacks the input protection, the capacitor bank or the converter.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
