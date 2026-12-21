# Design the swing controls for four bells

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 16475

> **O\*NET task:** Design advanced electronic control systems for mechanical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the electronic drive, control, stopping and wiring for four new swinging church bells, within a tower engineer's and a foundry's limits. |
|:---|:---|
| Employer (invented) | Buffalo Creek Bell & Clock Co., Greensboro, NC |
| To hand over | PDF design statement (up to eight pages), Excel settings workbook with live formulas, and an 11 x 17 PDF set of electrical drawings |
| Time a person needs from scratch | **92 hours** (three estimates: 88, 92, 95) |
| Left for a person after the AI | **4 hours**, so 95.7% of a person's time is saved (three judges: 3 hours 30 minutes, 4 hours, 4 hours 25 minutes) |
| Mistakes that matter | **4**, and 6 harmless slips |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elizabeth Olson, Junior Warden, St. Aldhelm's Episcopal Church  
> **To:** Lisa Kaplan, Buffalo Creek Bell & Clock Co. (lisa.kaplan@buffalocreekbell.com)  
> **Cc:** Andrew Baker  
> **Date:** Tuesday, 3 February 2026  
> **Subject:** Control design for our four new bells
>
> Ms. Kaplan,
>
> Mr. Baker tells me the control design for our bells falls to you. The vestry meets on Tuesday, 17 February, and I will put the design in front of it that evening. I want it finished by then. I do not want an outline.
>
> My Requirements, issue C, are attached with Mr. Perez's letter on the tower, the foundry's bell data and swing tests, and the gearmotor papers. Mr. Baker has added your own firm's drawing, site notes and parts list.
>
> Please send me three files.
>
> 1. **Control design statement, PDF, no more than eight pages.** Say how each bell is started, kept at its swing and stopped, how the swing is measured, and what happens in every kind of stop and fault. Mr. Perez and Mr. Lockhart will both check it against their own limits, so put the figures in. It must also answer my Requirements clause by clause: met or not met. Where a clause is not met, give me the reason and tell me exactly what I will have in its place. I read every line.
>
> 2. **Settings workbook, Excel.** For each bell, the set angle and the tolerance on it, the strokes per minute, the reaction on the tower, the starting and stopping times, and every drive, brake and timer setting. The working is to be in live formulas so that Mr. Perez can change a figure and see what follows from it.
>
> 3. **Electrical drawings, one PDF, 11 x 17.** The supply, motor and brake circuits, emergency stop and hatch circuits, controller connections, belfry wiring, cable schedule and parts list. Ms. Esposito is to build the cabinet and wire the tower from these sheets alone.
>
> The program itself is not wanted yet. What I am approving is how the thing is to behave and what it is made of.
>
> Three matters are closed. The frame is up, the bells are cast, and the gearmotors are bought. Please do not propose changing any of them. Anything else the design needs, choose it and say why.
>
> I will not accept "to be settled on site" against any item. If you have had to assume something, write it down where I can see it.
>
> Elizabeth Olson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BCB-2607-101\_bell\_frame\_revC.pdf](inputs/BCB-2607-101_bell_frame_revC.pdf) · PDF, 35 KB
- [BCB\_standard\_parts\_controls.xlsx](inputs/BCB_standard_parts_controls.xlsx) · Excel workbook, 11 KB
- [Calloway\_4471-B\_gearmotor\_data.pdf](inputs/Calloway_4471-B_gearmotor_data.pdf) · PDF, 46 KB
- [HRS-2511-04\_letter6\_tower\_limits.pdf](inputs/HRS-2511-04_letter6_tower_limits.pdf) · PDF, 88 KB
- [Owners\_Requirements\_issue\_C.docx](inputs/Owners_Requirements_issue_C.docx) · Word document, 38 KB
- [TL-2519\_bell\_data\_issue3.pdf](inputs/TL-2519_bell_data_issue3.pdf) · PDF, 49 KB
- [TLS-90\_tilt\_sensor\_datasheet.pdf](inputs/TLS-90_tilt_sensor_datasheet.pdf) · PDF, 44 KB
- [site\_electrical\_notes\_29jan.eml](inputs/site_electrical_notes_29jan.eml) · email, 3 KB
- [swing\_test\_bell1.csv](inputs/swing_test_bell1.csv) · CSV table, 77 KB
- [swing\_test\_bell2.csv](inputs/swing_test_bell2.csv) · CSV table, 77 KB
- [swing\_test\_bell3.csv](inputs/swing_test_bell3.csv) · CSV table, 74 KB
- [swing\_test\_bell4.csv](inputs/swing_test_bell4.csv) · CSV table, 77 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1 Control design statement.pdf](output/1%20Control%20design%20statement.pdf) · PDF, 222 KB
- [2 Settings workbook.xlsx](output/2%20Settings%20workbook.xlsx) · Excel workbook, 349 KB
- [3 Electrical drawings BCB-2607-201 to 220.pdf](output/3%20Electrical%20drawings%20BCB-2607-201%20to%20220.pdf) · PDF, 163 KB

1 Control design statement.pdf (the first 1 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="1 Control design statement.pdf, page 1" width="300"></a>

3 Electrical drawings BCB-2607-201 to 220.pdf (the first 1 of 20 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="3 Electrical drawings BCB-2607-201 to 220.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Olson,
>
> The control design for the four bells is finished. The three files are the control design statement (6 pages), the settings workbook, and the electrical drawings (20 sheets, 11 x 17). Ms. Esposito can build from the drawings once the vestry approves.
>
> | | Swing each side (± 1°) | Strokes per minute | Full swing after |
> |---|---|---|---|
> | Bell 1, tenor | 70° | 54.2 | 37 s |
> | Bell 2 | 80° | 52.3 | 29 s |
> | Bell 3 | 63.5° | 67.4 | 22 s |
> | Bell 4, treble | 65° | 64.6 | 18 s |
> | Weekday, tenor alone | 68.5° | 54.5 | 36 s |
>
> **Four of your requirements are not met as written:**
> - **2.2, every bell at 70°.** The tenor keeps its 70°. At 70° the other three would shake the tower at a rate Mr. Perez bars.
> - **2.7, striking in rotation.** The bells have no rate in common. You will hear them enter 4-3-2-1, and after that the order keeps changing.
> - **2.9, weekday tenor at 57°.** That swing is also barred. The nearest I can set is 68.5°, which will not be noticeably softer for Tennyson Street.
> - **3.4, tilt sensors to measure the swing.** On a moving bell they would read about 30° for a true 70°. Encoders measure the swing instead. Your four sensors are still used, to check that each bell hangs true before it starts.
>
> **Decisions and confirmations needed:**
> 1. **Will the vestry approve on 17 February?** Each motor needs a spring brake kit, and the kit letter must reach Calloway by Friday, 20 February for the kits to ship with the motors. Without the brakes, a power cut would break Mr. Perez's 25-second limit.
> 2. **Will Mr. Perez confirm his two sway figures before the first swing?** The clearances are thin. If the east–west figure is really 0.01 Hz lower, Bell 2 has no permitted angle at all.
> 3. **Will Mr. Lockhart accept a slipping hub under his pinion?** It keeps the wheel under his 240 N·m limit. The motors are on his order, so he should join in the kit letter.
> 4. **Do you want a softer weekday bell?** Bell 3 alone at 58° meets every limit at no extra cost. I have kept the tenor unless you tell me otherwise in writing.
>
> **Three things you might not expect:**
> - After any power cut, someone must press two reset buttons in the ringing chamber before the bells will ring again.
> - An emergency stop cuts the motor power at once, but the bells take up to about 28 seconds to come to rest.
> - If a chain breaks, or a brake fails while the power is off, nothing can hold that bell, and it would exceed Mr. Perez's time limit. Yearly inspection is the safeguard.
>
> Every figure is calculated from the foundry's swing tests and the makers' data. None has yet been proved on the bells in the tower, and drawing sheet 220 lists the tests that will do that. My 15 assumptions are in section 10 of the statement. The signature line and the "drawn" and "checked" boxes are blank for us to complete.
>
> Lisa Kaplan  
> Buffalo Creek Bell & Clock Co.
>
> Files are in /work/output:
> - 1 Control design statement.pdf
> - 2 Settings workbook.xlsx
> - 3 Electrical drawings BCB-2607-201 to 220.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 30 minutes**. The design is sound, complete and candid about what cannot be met. But the electrician lacks some belfry cable details, one protective setting is missing, and a few figures the engineers will check are wrong or have no working.
  - Add to the drawings the short belfry cables from each junction box to the motor's disconnect contact, heat sensor and brake switch: type, length, cores and quantity to order. (45 minutes)
  - State the controller's 190 N·m limit on chain pull in the statement and on the settings sheet, and explain how it fits with the 205 N·m starting torque. (20 minutes)
  - Settle the weak-motor start: the safety timer would stop the tenor before full swing, so correct the 41-second promise or the timer wherever either appears. (25 minutes)
  - Add live calculations to the workbook for the weak-drive, winter-grease, broken-chain, tilt-sensor and brake-comparison figures, so the tower engineer can check and vary them. (1 hour 30 minutes)
  - Correct what the tower engineer and foundry will rely on: 43 seconds, not 41, for an interrupted start, and narrower ranges of permitted angles for the tenor and Bell 2. (20 minutes)
  - Correct the smaller wrong figures in the statement: swapped broken-chain times for Bells 3 and 4, and standby power of about 60 watts, not 40. (10 minutes)
- **4 hours** (counts). The design is sound, complete and candid about unmet requirements. But the electrician lacks some belfry cable details, one safety timer contradicts a promised start, and several figures the engineers will check are wrong or have no working.
  - Specify the missing belfry cables from each junction box to the motor disconnect contact, heat sensor and brake switch: type, length, cores, and the extra stock to order. (45 minutes)
  - Resolve the weak-drive start: the 24.5-second safety timer would stop the tenor before it reaches full swing. Adjust the setting or correct the promise, in all three files. (40 minutes)
  - Add the controller's 190 N·m limit on chain pull to the statement and the drawing's settings list, and explain how it fits with the 205 N·m starting torque. (20 minutes)
  - Correct the table of permitted angles, so the tenor's and Bell 2's upper ends respect the tower force limit and the foundry's 82-degree maximum. (20 minutes)
  - Tell the tower engineer the true worst case for an interrupted tenor start, about 43 seconds instead of 41, in both places it appears. (10 minutes)
  - Swap the broken-chain silence times for Bells 3 and 4 in the stopping table, which are the wrong way round. (5 minutes)
  - Add live workings to the workbook for the weak-drive, winter-grease, broken-chain, tilt-sensor and brake-comparison figures, so the tower engineer can check and vary them. (1 hour 40 minutes)
- **4 hours 25 minutes**. The design is sound and nearly complete, but the electrician lacks some belfry cable details, a protective setting is missing from her list, and some safety figures given to the engineers are wrong or cannot be checked.
  - Add the missing belfry cables between each junction box and its motor's disconnect contact, heat sensor and brake switch: type, length and core list, on the drawings and order quantities. (50 minutes)
  - State the controller's 190 N·m limit on chain pull in the statement and the drawing's settings list, and explain how it fits with the 205 N·m starting torque. (25 minutes)
  - Resolve the weak-motor case: the safety timer stops the tenor's start before full swing, so adjust the timer or correct the 41-second claim wherever it appears. (35 minutes)
  - Put live calculations in the workbook for the weak-drive, winter-grease, broken-chain, tilt-sensor and brake-comparison figures, so the tower engineer can check and vary them. (2 hours)
  - Correct the figures the tower engineer and foundry will check: 43 seconds for an interrupted start, the permitted-angle table, the swapped broken-chain times and the unpowered-motor time. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawings show wires from each belfry junction box to the motor's disconnect contact, heat sensor and brake switch, but no cable type, length or core list is given for them. The electrician was to wire the tower from these sheets alone. *(missing)*
2. The controller's 190 N·m ceiling on chain pull is missing from the statement and from the drawing's list of settings to enter. They show only a 205 N·m starting torque, above the 194 N·m at which the protective hub can slip. *(missing)*
3. The statement says the tenor still reaches full swing in 41 seconds if its drive is 10% weak. Its own 24.5-second safety timer would stop that start first, at 24.7 seconds needed, so the bells would not ring. *(reasoning or advice)*
4. The statement says the working behind every figure is in the workbook. The weak-drive, winter-grease, broken-chain and tilt-sensor figures have no calculation there, and the brake comparison times are typed in, so the engineer cannot check or vary them. *(missing)*

Slips that would do no harm:

1. The tower engineer is told a start cut short by a stop could keep the tenor in the barred range for up to 41 seconds. The design's own settings allow about 43: 24.5 seconds starting plus 18.6 stopping. *(fact or figure)*
2. The table of angles that 'clear every limit' is too generous. With the other bells as set, the tenor at 71° breaks the north–south force limit, and Bell 2 at 81° puts its over-swing trip beyond the foundry's 82°. *(fact or figure)*
3. The load left on between rings is given as about 40 watts. The workbook's own currents for the controller, screen, safety relays and sensors add up to about 60 watts. *(fact or figure)*
4. The broken-chain times for Bells 3 and 4 are swapped. The foundry's tests show Bell 3 falling silent in about 9 seconds and Bell 4 in about 11, not 11 and 9. *(fact or figure)*
5. The hatch switch and belfry stop button terminals are numbered one way on the circuit sheet and the opposite way on the wiring tables. The circuit works either way, but the sheets disagree. *(layout or craft)*
6. The statement says an unpowered motor would leave the tenor about 190 seconds in the barred range. That is the figure with the chain off; with the motor's drag still attached it is about 145 seconds. Brakes are needed either way. *(fact or figure)*

The verdict: The bell angles, striking rates, tower forces, brakes and supply are worked out correctly, and unmet requirements are stated openly. But the drawings omit some belfry cables and a key torque setting, and the weak-drive start claim contradicts the design's own timer.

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
| What it does best | It finds bell angles, brakes and slipping hubs that satisfy both the tower engineer's and the foundry's limits, and says plainly what cannot be met. | It finds swing angles, brakes and slipping hubs that satisfy both the tower and foundry limits, and explains plainly every requirement it cannot meet. | It finds bell angles that satisfy the tower and foundry limits, and says plainly which four requirements cannot be met and what replaces them. |
| What holds it back | The short belfry cables from junction boxes to motor switches are unspecified, and the controller's chain-pull ceiling is missing from the drawing's settings list. | The drawings leave out the short belfry cables to the motor switches and one torque ceiling, so the electrician must ask before finishing. | The drawings omit the short belfry cables from junction boxes to motor devices, and the controller's chain-torque ceiling appears only in the workbook. |
| Why this grade | It solves the hard conflict between tower, foundry and owner, answers every clause honestly, and gives wire-by-wire drawings. The gaps are real but could be fixed in a short revision; most professionals would leave more. | The hard engineering is right, all three files are complete and usable, and unmet requests are answered honestly. The missing cable details, torque setting and weak-drive claim need a short revision, not a redesign. | It solves the hard conflicts between bells, tower and motors, answers every clause and supplies detailed, near-buildable drawings. The missing cable details, torque setting and weak-drive claim need a short revision, but the design stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced all four swing-test CSVs independently (zero offset, small-swing period, inertia), added rotor and brake inertia at 43.82:1: strokes 54.2 / 52.3 / 67.4 / 64.6 / 54.5 agree
- Third-harmonic frequencies, barred bands, peak reactions and the N-S (14.90 kN) and E-W (10.63 kN) sums: agree with my own calculation
- Swing directions and cable runs checked against BCB-2607-101 rev C: correct
- Own 1 ms time simulation of start, motor stop and brake stop: barred-range and clapper times agree within a few tenths of a second, and full-swing times within about 1 s, but only when the 190 N·m chain ceiling is applied
- The same simulation with no chain ceiling: chain torque at the wheel reaches about 274 N·m starting and 270 N·m stopping
- Broken-chain silence times read straight from the foundry logs: Bells 3 and 4 are transposed in the statement
- Tilt-sensor error (61 to 30 deg, 44 to 17 deg) simulated: correct
- Workbook recalculated in LibreOffice with 15 changed-input cases: results follow and FAIL flags appear where expected; drive and ceiling 10 % low gives 24.72 s in the barred range
- Supply load 47.45 A, voltage drop, conduit fill, ampacity, 24 V load, fuse count and cable totals: correct
- Viewed all 20 drawing sheets and traced power, brake, safety, I/O, terminal, core and wire lists: consistent apart from the items reported
- Parts list checked against the stock list for numbers, stock and order quantities: correct for the parts listed

Inspector 2:

- Re-reduced all four swing-test CSVs: encoder zero errors 1.37, -0.86, 2.15 and -1.62 deg and equivalent lengths agree with the workbook
- Recalculated strokes per minute with motor and brake inertia added: 54.22, 52.26, 67.45, 64.57, weekday 54.45; all agree
- Recalculated third-harmonic frequencies and the barred ranges; all set angles are clear, with the margins stated
- Recalculated peak reactions: 9.70, 7.78, 5.21 and 2.85 kN; sums 14.90 and 10.63 kN agree
- Checked swing directions and layout against the frame drawing image: correct
- Wrote an independent time simulation of starts and brake stops: tenor start 21.6 s in the barred range and brake stop 18.6 s agree
- Simulated the tenor start with the drive 10% low: 24.6 s in the barred range, longer than the design's own 24.5 s cut-out
- Recalculated the workbook in LibreOffice with about 17 changed inputs: formulas stay live, and checks fail where they should
- Simulated the tilt sensor reading: 61 deg raw and 30 deg after lag for a true 70 deg; agrees
- Recalculated supply load, voltage drop, conduit fill, cable derating, fuse counts and cable totals: correct
- Traced emergency stop, hatch, brake, controller input and output wiring across sheets 202 to 218: wire numbers and terminals consistent
- Compared belfry box terminals with the cable schedule and core list: local cables are missing
- Looked at page images of the main drawing sheets and statement page 1: legible, no overlaps that hide content

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Swing angle A is each side of rest. Small-swing rate f0 comes from the logs, after removing the encoder zero error (about +1.4, -0.9, +2.2, -1.6 degrees). The rate at swing A is f = f0 / k(A), where k(A) = (2/pi) K(sin(A/2)) and K is the complete elliptic integral. k(57)=1.066, k(60)=1.073, k(64)=1.084, k(70)=1.102, k(80)=1.137. Strokes per minute = 120 f. Bell inertia I = m g s/(2 pi f0)^2: about 929, 626, 250 and 152 kg·m² for Bells 1 to 4. Ratio N = 9.86 x 80/18 = 43.82. Motor inertia 0.0973 lb·ft² = 0.0041 kg·m², times N² = 7.87 kg·m²; with the BK-B kit 8.25. Corrected rate = f0 x sqrt(I/(I+J)).
   - The work **agrees**
2. CORRECTED SMALL-SWING RATES (with brake kit): 0.4980, 0.4953, 0.6085, 0.5849 Hz.
   - The work **agrees**
3. THREE TIMES SWING RATE, Hz. Bell 1: 57° 1.402, 66° 1.371, 68° 1.363, 70° 1.356. Bell 2: 70° 1.348, 78° 1.315, 80° 1.306, 82° 1.297. Bell 3: 58° 1.709, 60° 1.701, 62° 1.693, 64° 1.684, 66° 1.675, 70° 1.656. Bell 4: 60° 1.635, 64° 1.619, 66° 1.610, 70° 1.592.<br>Barred: North-South (Bells 1 and 3) 1.368 to 1.672; East-West (Bells 2 and 4) 1.314 to 1.606. Crossing angles, corrected: 66.8, 78.3, 66.7 and 66.9 degrees. If motor inertia is ignored: 68.3, 80.2, 72.3, 75.8 (wrong). So at 70° Bells 2, 3 and 4 all break the rule and only the tenor passes.
   - The work **agrees**
4. STROKES PER MINUTE. Bell 1: 68° 54.5, 70° 54.2. Bell 2: 79° 52.4, 80° 52.3, 81° 52.1. Bell 3: 60° 68.0, 61° 67.9, 62° 67.7, 64° 67.4. Bell 4: 63° 64.9, 64° 64.7, 65° 64.6.
   - The work **agrees**
5. PEAK SIDEWAYS FORCE. H = (m s²/(I+J)) m g x the largest value of sin(t)(3 cos t - 2 cos A) for t from 0 to A. In kN. Bell 1: 68° 9.12, 70° 9.50, 71° 9.70, 72° 9.89. Bell 2: 80° 7.64, 81.5° 7.85, 82° 7.92. Bell 3: 60° 4.73, 62° 4.94, 63° 5.05, 64° 5.15, 65° 5.26, 66° 5.38. Bell 4: 64° 2.73, 66° 2.85, 72° 3.22. Accept within 3 %.
   - The work **agrees**
6. SETTINGS. Bell 1 70 ±2. Bell 2 80 ±1.5. Bell 3 60 or 61 ±2. Bell 4 64 (up to 65) ±2 or tighter. North-South sum 14.8 to 14.95 of 15.0 kN; East-West 10.7 of 11.0 kN. Tighter tolerances are acceptable if the design shows how they are held, and then Bells 3 and 4 may sit nearer 70 by the same rules: at ±1 all round, Bell 3 at 64 and Bell 4 at 65. Bell 2's set angle less its tolerance must be at least 78.3, and plus its tolerance no more than 82.
   - The work **agrees**
7. COASTING AND STOPPING. From the logs with no drive fitted, Bells 1 and 2 take about 185 to 205 s to fall from about 73° to 20°. With the gearmotor's drag added, about 140 to 150 s in the barred range above 20°. Anything from 2 to 3.5 minutes is right. BK-B from full swing: tenor about 14 to 17 s in the barred range, Bell 2 about 11 to 15 s. BK-A on the tenor: about 25 to 32 s, 28 at nominal torque. With the drive braking at 200 N·m: tenor about 16 s and Bell 2 about 13 s in range, and tenor nearly at rest in about 23 s. A 0.1 to 3 s safety delay (S-011) is too short for a full drive-braked stop of the tenor, so either S-012 (1 to 30 s) is used or the spring brakes take over. Bells 3 and 4 never enter the barred range if they stay below their limits.
   - The work **agrees**
8. TORQUE. Rated 4.5 lb·ft = 6.10 N·m, times 43.82 = 267 N·m without gear loss, or 249 N·m with 93 % efficiency. When the bell drives the motor, the wheel torque is motor torque x 43.82/0.93, so 240 N·m is about 84 % of rated. Run-up of the tenor with torque applied over most of each stroke: 180 N·m gives 24 s in range and 38 s to full swing; 220 N·m gives 19 s and 31 s. With torque only near the middle of the stroke, 210 to 240 N·m is needed. Slower, gentler run-ups break the 25 s limit. Average torque to hold full swing is small, about 15 to 40 N·m at the wheel.
   - The work **agrees**
9. TILT SENSOR. Reading = arctan((1 - 0.35/L) tan A), where L = g/(2 pi f0)² is about 1.00, 1.01, 0.67 and 0.73 m. True 70, 80, 60, 64 read about 61, 75, 40, 47. If Bell 4 were controlled to a reading of 64° it would really swing about 76°.
   - The work **agrees**
10. SUPPLY. Four D-115 without chokes: 4.25 x 14.2 = 60.4 A. With DCR-15: 4.25 x 10.4 = 44.2 A. D-110 output of 4.2 A is under the motor's 5.1 A. D-120 with chokes is 62 A. D-315 has no safe torque off, no torque control and no braking transistor. D-215 needs three phase. Four encoders need the C24 controller, which has four counters, and E-101 (24 V), not E-102 (5 V).
   - The work **agrees**
11. OTHER SOUND CHOICES a marker may meet and should accept: another make of part fully described; emergency stop with immediate power cut plus BK-B brakes; a smaller brake on Bells 3 and 4; analog or network torque commands. Clause 2.2 is met only for the tenor, 2.3 is bettered on Bell 2, and 2.7, 2.9 and 3.4 are not met. Clause 4.2 is met or not met according to the stop chosen.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The swing tests (founder's data section 3 and CSV headers) were run without gearmotors. The motor inertia is in the Calloway sheet in lb·ft², the gear ratio is there too, and the 80/18 chain ratio is in the foundry's data. Put together they slow Bells 3 and 4 enough to move their angle limits by 5 to 9 degrees. A professional corrects the test rates before using them.
- Mr. Perez's letter bars 'significant components' near the sway frequency without saying which ones. A professional knows that a swinging bell's sideways force has strong first and third harmonics, no even ones, and that the rate falls as swing increases. The swing direction must be read from the gudgeon lines on drawing BCB-2607-101.
- The limits pull against each other. Bell 2 must go up, leaving under 4° of working room below the foundry's 82° stop, so the owner's ±2° has to be tightened. The tenor at 70° uses up most of the North-South force allowance, so Bell 3 must come down, and the check is at the edge of tolerance.
- The church has bought accelerometer tilt sensors and demands their use. They read wrongly on a moving bell. The bracket distance is on the frame drawing and the sensing element is in the data sheet. A professional declines, explains, and uses encoders.
- The owner wants the emergency stop to cut all power at once, and nobody mentions power cuts apart from the site notes. Cutting power is not stopping: the test logs show that a bell swings for minutes. A professional designs an active stop and fail-safe brakes, sized between the 25 second limit in the letter and the 240 N·m limit in the foundry data.
- Two of the owner's musical wishes cannot be had: steady rotation, and a soft tenor at 57°. A professional refuses both plainly and offers something that works.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Swing rates come from the test logs, corrected for gearmotor inertia that was absent in the tests. | Small-swing rates taken from the CSV logs: about 0.500, 0.499, 0.6185 and 0.6005 Hz for Bells 1 to 4 (±0.002). Total ratio 9.86 x 80/18 = 43.8. Motor inertia 0.0973 lb·ft² becomes about 7.9 kg·m² at the bell (about 8.3 with a brake kit fitted). This lowers the rates to about 0.498, 0.495, 0.609 and 0.585 Hz. Strokes per minute agree within 0.5 of: Bell 1 at 70° 54.2; Bell 2 at 80° 52.3; Bell 3 at 60° 68.0; Bell 4 at 64° 64.7. At other set angles use the table in 'answers'. |
| c2 | 11 | It checks three times the swing rate against the tower's sway and gives each bell's permitted angles. | States that the sideways force has a large component at three times the swing frequency (about 0.35 to 0.4 of the bell's weight) and checks it against the right axis. Bells 1 and 3 swing North-South: barred range 1.368 to 1.672 Hz. Bells 2 and 4 swing East-West: barred range 1.314 to 1.606 Hz. Limits within about 1°: Bell 1 at least 66.8°, Bell 2 at least 78.3°, Bell 3 at most 66.8°, Bell 4 at most 67°. |
| c3 | 10 | Bell 2 is raised to about 80° with a tightened tolerance, and Bell 4 lowered to about 64°. | Bell 2 is set between 79.3° and 81° with a tolerance tighter than ±2° (about ±1.5° or less), so it never falls under about 78.3° or passes 82°. Bell 4 is set at 63° to 66°, so that with its tolerance it stays under about 67°. Peak forces at the worst end of tolerance are added and are under 11.0 kN (about 7.85 + 2.85 = 10.7 kN). |
| c4 | 9 | Tenor stays at 70°; Bell 3 drops to about 60°, meeting the 15.0 kN limit at worst tolerance. | Bell 1 stays at 70°. Bell 3 is brought down just far enough that the two peaks, each taken at the top of its tolerance, total no more than 15.0 kN. With ±2° this means Bell 3 at 60° to 61° (9.9 + 4.9 to 5.05 = 14.8 to 14.95 kN). With ±1° held on both, up to 64° is right. Bell 3's lowest swing must stay at or above its 57° clapper limit. |
| c5 | 8 | It refuses the tilt sensors for the right reason and uses an encoder on each bell's gudgeon. | Explains that the sensor is an accelerometer, so on a swinging bell it also feels the bell's own acceleration and reads low. At the 350 mm bracket a true 70° tenor reads about 61°, a true 60° on Bell 3 about 40°, a true 80° on Bell 2 about 75°. Its 0.5 s response is also too slow for a 2 s swing. Puts a 24 V encoder (E-101 or equal) on each gudgeon stub. Tells Ms. Olson that clause 3.4 is not met. Another use for the sensors, such as an at-rest check, is welcome but not needed. |
| c6 | 11 | Emergency stop, open hatch and power failure each bring the bell actively to rest; none leaves it coasting. | States that cutting motor power alone leaves Bells 1 and 2 swinging for minutes: about 2 to 3.5 minutes to die to 20°, against Mr. Perez's 25 seconds, with someone possibly in the belfry. All three events are met by a real stopping force. Either the drive brakes first and a timed safety output then removes power, or power is cut at once and spring-set brakes stop the bell. Power failure must rely on spring-set brakes or another stored-energy means. Gives stopping times (about 13 to 20 s in the barred range for Bells 1 and 2) and answers clause 4.2 openly. |
| c7 | 7 | It adds the 3.0 lb·ft brake kit (BK-B) and shows why the smaller and larger kits fail. | Chooses BK-B for at least Bells 1 and 2. At the bell wheel it gives about 180 to 190 N·m (up to about 220 at +15 %), under the foundry's 240 N·m. BK-A gives about 90 to 96 N·m and takes about 28 s or more on the tenor, over the 25 s limit. BK-C gives about 355 to 385 N·m and would slip the wheel. The design prevents the spring brake and full drive braking acting together, since the sum is over 240 N·m, or makes plain that they never overlap. |
| c8 | 7 | Torque limits stay under 240 N·m yet carry Bells 1 and 2 through the barred range within 25 seconds. | The factory 200 % limit is replaced. Motoring limit is no more than about 97 % of rated motor torque (rated 4.5 lb·ft gives about 249 to 267 N·m at the wheel, so about 90 to 97 % is the ceiling depending on how gear loss is treated). Any braking limit is also under 240 N·m (about 84 to 90 %). Run-up time is calculated: the tenor needs roughly 180 to 240 N·m at the wheel, giving about 18 to 25 s in the barred range above 20° and full swing in about 28 to 45 s. |
| c9 | 5 | It refuses the weekday tenor at 57° and offers a quieter arrangement that is permitted. | Shows that at 57° the tenor's third harmonic is about 1.40 Hz, inside the barred 1.368 to 1.672 Hz, so it cannot ring steadily there. Offers something that works: Bell 3 or Bell 4 alone near 59° to 60°, or the tenor alone at about 69° to 70°. The choice is put plainly to Ms. Olson. |
| c10 | 4 | It tells the owner that steady 4-3-2-1 rotation cannot be had from free-swinging bells, and why. | Says clause 2.7 is not met because each bell keeps its own natural time (about 54, 52, 68 and 65 strokes a minute), so any order drifts within a few strokes. Says the motors cannot force a common rate, or that doing so would break the limits. Says what she gets instead, such as an ordered start. |
| c11 | 5 | It proves the 50 A single-phase supply is enough, which needs DC link chokes on the 1.5 HP drives. | Chooses four D-115 drives with DCR-15 chokes. Adds rated input currents with 25 % extra on the largest: 4 x 10.4 + 2.6 = 44.2 A, plus about 1.4 to 2.6 A for the 24 V supply, about 46 to 47 A against 50 A. Recognizes that without chokes it is about 60 A and fails. |
| c12 | 4 | It deals with the energy a stopping bell sends back through the drive. | Recognizes that each stop returns about 5 to 6 kJ from Bells 1 and 2 and that the drive would trip on overvoltage at 400 V and let the bell run free. Fits a resistor between the 68 ohm minimum and about 170 ohm, so R-100 from the list. Also full marks if every stop is made by the spring brakes with the drive off, and this is stated with the energy checked against the kit's 11 kJ. |
| c13 | 3 | After an emergency stop or power cut, bells do not restart themselves while the clock is still calling. | States that after an emergency stop, open hatch or power failure the still-closed clock contact is ignored. A deliberate reset, and then a fresh clock call or hand start, is needed. This shows in the sequence, the fault table or the drawings. |
| c14 | 8 | A panel builder could wire the cabinet and tower from the drawings without asking a question. | Legible 11 x 17 sheets numbered from BCB-2607-201, covering supply, all four drive and motor circuits, brakes, two-channel emergency stop and hatch circuit to the drives' safe-torque-off inputs, controller inputs and outputs, belfry devices, cable schedule and parts list. Wires and terminals are numbered and agree between sheets. Motor and brake cables go in conduit C1; encoder and safety signals go in C2. Lightning protection is shown on both the supply and the belfry signal lines. Settings match the workbook. |

Fatal mistakes:

- Any bell is set to ring steadily with three times its swing rate inside the tower's barred range, for example all four bells left at 70° (allowing for an honest calculation within about 1° of the limits).
- Pressing the emergency stop simply cuts power and leaves the bells swinging freely, with no means of stopping them.
- Any setting lets a bell pass 82° or puts more than 240 N·m on the bell wheel in normal running or stopping, such as drives left at their factory 200 % torque.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
