# Set up a dyno signal box from prints

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Calibration Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22099

> **O\*NET task:** Read blueprints, schematics, diagrams, or technical orders.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a set of old prints and change notices, then write the field setup workbook and a customer-ready memo for one dynamometer signal conditioner. |
|:---|:---|
| Employer (invented) | Thread Creek Dyno & Instrument, Flint, MI |
| To hand over | Excel setup workbook and Word memo of up to two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **23 minutes**, so 98.3% of a person's time is saved (three judges: 20 minutes, 23 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#gv-engine-cell2**  Friday, February 13, 2026
>
> **Ann Payne**  8:12 AM  
> morning! ok so the GV Engine job. Hector's there all day Thursday the 19th to calibrate that old SC-4 box on their cell 2 dyno. no manual anywhere, the maker's long gone, just the print set. you read prints better than anybody here so this one's yours
>
> **Ann Payne**  8:14 AM  
> everything's in the folder: schematic, change notices, BOM, the brake drawing, their harness drawing, load cell cert, Hector's walkdown, and Judy's list of what's going in the kit. also Fatima's email with what they want out of it
>
> **Hector Hill**  8:21 AM  
> what I need is a setup sheet I can stand there and work from. for each channel: jumpers, what I hook up and where, what I put in, what every test point and output should read on my meter. and which pot does what and which way to turn it. I don't want to be working out schematics on the floor with their guys watching
>
> **Ann Payne**  8:23 AM  
> yes that. all four channels, five or six points each, plus both trips and the shunt cal button. panel meters AND what the computer should see. it's box s/n 0417 so make it for that one. Hector's only got what's on the kit list
>
> **Ann Payne**  8:26 AM  
> oh and put in a tab of how 0417 is actually built and wired vs what's printed, so we keep one set that's right for next time. Carol's starting a file
>
> **Ann Payne**  8:31 AM  
> then a memo to me, two pages tops. Fatima asked a bunch of questions and wants certain ranges. tell me what she can have, what she can't and why, and what you'd tell her to do. I'll turn it into an email to her so plain english please
>
> **Ann Payne**  8:32 AM  
> so: one Excel workbook (.xlsx) Hector can print, and the memo in Word (.docx). Tuesday end of day would be great, then Hector has Wednesday to look it over. nobody can get back in the cell before Thursday so go with what's in the folder
>
> **Ann Payne**  8:33 AM  
> thank you!! donuts are in the back

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Brake\_GA\_DWG-7714\_RevB.pdf](inputs/Brake_GA_DWG-7714_RevB.pdf) · PDF, 10 KB
- [Cell2\_harness\_GV-E-0233.pdf](inputs/Cell2_harness_GV-E-0233.pdf) · PDF, 6 KB
- [Field\_kit\_B\_packing\_list.xlsx](inputs/Field_kit_B_packing_list.xlsx) · Excel workbook, 6 KB
- [LoadCell\_cert\_SB500-3\_SN\_K25-11862.pdf](inputs/LoadCell_cert_SB500-3_SN_K25-11862.pdf) · PDF, 3 KB
- [SC-4\_BOM\_D-SC4-102\_RevE.xlsx](inputs/SC-4_BOM_D-SC4-102_RevE.xlsx) · Excel workbook, 10 KB
- [SC-4\_ECN\_package.pdf](inputs/SC-4_ECN_package.pdf) · PDF, 9 KB
- [SC-4\_schematic\_D-SC4-100\_RevC.pdf](inputs/SC-4_schematic_D-SC4-100_RevC.pdf) · PDF, 42 KB
- [email\_FOrtega\_2026-02-12.eml](inputs/email_FOrtega_2026-02-12.eml) · email, 2 KB
- [walkdown\_notes\_HHill\_2026-02-12.txt](inputs/walkdown_notes_HHill_2026-02-12.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_GV\_Engine\_cell2.docx](output/Memo_GV_Engine_cell2.docx) · Word document, 39 KB
- [SC-4\_0417\_setup\_sheet.xlsx](output/SC-4_0417_setup_sheet.xlsx) · Excel workbook, 52 KB

Memo\_GV\_Engine\_cell2.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_GV_Engine_cell2.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_GV_Engine_cell2.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ann, I've put together Hector's setup workbook and the two-page memo for Fatima's email.
>
> **What Fatima can have**
> - **Speed and oil:** yes to everything she asked for.
> - **Torque:** not 700. Her 500 lb load cell is full at 656 lb-ft. I set it up for 630 to run and 650 to trip.
> - **EGT:** it covers 1800 F, but it won't read true on a hot cell. The thermocouple runs on plain copper from the junction box to the control room. After 40 minutes of pulls it reads about 42 F low, and no pot can fix that. They need to replace that wire.
> - **Load cell:** don't send it back. A jumper is still set for the old cell, which is why 400 shows as 600.
> - **Shunt cal button:** it should read about 330 now, not 485.
> - **Computer card:** it's fine. It needs four new scale factors: 210, 2100, 21 and 420.
>
> **Before Thursday**
> 1. Is Fatima OK with 630 and 650? Those are my numbers, and Hector will set the trip to 650.
> 2. Ask her to stay under 8,400 rpm until then. The way the box is jumpered, speed drops out near 8,700, so a 9,800 trip can't work.
> 3. Ask for Carl on Thursday. The weights are in the cell and the box is in the control room.
> 4. Have Judy check the "Read first" tab for items not on her list, such as a pot screwdriver, a wrench and a spare fuse.
>
> **For Hector**
> - The cal arm has to move to the left pad. Where it's parked, it loads the cell backwards.
> - He takes as-found readings before touching anything, so GV can correct their torque numbers since New Year's.
> - The pass limits are mine, except the one on the reference voltage. The prints don't give any others.
>
> **What I couldn't confirm**
> - The parts inside the box are from the lid label and serial number. Hector checks the torque one first. If it's the old part, torque can't be finished Thursday.
> - We're checking the box, not the oil transmitter or the EGT probe.
> - The trip reset wiring is on a print we don't have.
>
> The "As built 0417" tab is for Carol's file. It has a column for Hector to fill in on Thursday.
>
> Files are in /work/output:
> - SC-4_0417_setup_sheet.xlsx
> - Memo_GV_Engine_cell2.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The settings, expected readings and answers for the customer are sound and usable. But one safety trip test could give a false result on the floor, and the memo tells the customer to write off data she can recover.
  - Change the overspeed test so the load cell inputs are grounded or the cell stays connected; otherwise the shared relay may trip at any speed and mislead Hector. (12 minutes)
  - Correct the memo's claim that oil pressure readings since last summer are lost; say they can be corrected using Hector's readings taken before adjustment. (8 minutes)
- **23 minutes** (counts). The settings, expected readings and answers to the customer are sound and usable on the floor. One test hookup could give a false trip, and one sentence would make the customer throw away good data.
  - Change the overspeed test steps so the torque input is grounded or the load cell stays connected; otherwise the shared cutoff relay may trip at any speed and mislead Hector. (15 minutes)
  - Correct the memo line saying old oil pressure readings cannot be saved; Hector's readings before adjustment give a simple correction, as they do for torque. (8 minutes)
- **25 minutes**. The setup sheet and memo are thorough and the main settings and answers hold up. One safety-trip test could give Hector a false result, and one sentence would make the customer throw away usable oil pressure records.
  - Change the overspeed test steps so the unplugged torque inputs are grounded at the breakout box; left loose, they can trip the shared safety relay at any speed. (15 minutes)
  - Correct the memo line saying oil pressure readings since last summer are lost; they can be corrected using the readings Hector takes before adjusting anything. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The overspeed test is run with the load cell unplugged, which leaves the torque input floating. That can trip the shared relay at any speed, so the test may mislead Hector. The sheet should have him keep the cell connected or ground those inputs. *(missing)*
2. The memo says oil pressure readings since last summer cannot be saved. They can: the error follows a straight line, and Hector's before-adjustment readings give the correction, just as for torque. The customer would discard usable data. *(reasoning or advice)*

Slips that would do no harm:

1. For a future larger load cell, the sheet says at least 10 lb of extra weight will check past the 720 trip. Ten pounds reaches exactly 720, so slightly more is needed. *(fact or figure)*

The verdict: The settings, expected readings and pot directions are right, and the memo answers the customer's questions clearly. Two things need fixing: the overspeed test can give a false trip with the load cell unplugged, and the memo wrongly writes off recoverable oil pressure data.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the real causes of every fault and gives Hector printable, channel-by-channel steps with expected readings, pot directions and warnings. | It finds the real causes behind every complaint and turns them into exact jumper settings, inputs, readings and pot directions Hector can follow. | It works out how this particular box is really built and gives Hector correct jumpers, inputs, readings and pot directions for every channel. |
| What holds it back | The overspeed test leaves the torque input floating, which could trip the shared relay, and the memo wrongly writes off recoverable oil pressure data. | The overspeed test leaves the torque input floating, which could trip the shared relay, and the memo wrongly writes off recoverable oil pressure data. | The overspeed test leaves the torque input unconnected, which could trip the shared relay and confuse Hector on the floor. |
| Why this grade | It catches the traps most technicians would partly miss: wrong jumpers, overloaded load cell, copper thermocouple wire and computer loading. Hector can work from it directly. The two real mistakes are limited and recoverable on site. | It catches traps many technicians would miss: wrong jumpers, the wrong arm pad, the misleading test button and copper thermocouple wire. Its two real mistakes are limited; one may confuse a trip test, the other loses old oil data. | It finds the real causes of the torque, speed, computer and temperature faults, and Hector can work straight from it. The overspeed test flaw and wrong oil-data advice are real but quickly fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Torque: rebuilt it from the prints. Working arm 1.313 ft, cell full at 656.5 lb-ft, 36.000 in on the left pad, 42 lb-ft for arm and hanger, gain 221.3, R15 at 105 ohm. All match the work.
- Shunt cal: worked out 14.9 mV, or 330 lb-ft on the new cell and 485 on the old. As-found error is 1.47x. Matches.
- Speed: 48 teeth, 143 us pulse, dropout at 8,741 rpm, R33 at 4.33K. TP6 figures allow for the 10 Mohm meter. Matches.
- Oil: 0-150 transmitter, 14.667 mA at 100 psi, TP8 3.652 V, R49 at 1.19K. Matches.
- EGT: recalculated type K millivolts, terminal compensation, linearity errors (-9, -2, +4, -9 F) and the copper-wire error (-42 and +7 F). All match.
- Trips: TP12 6.438 V and TP13 9.705 V with 1.00M hysteresis, release points 635.5 lb-ft and 9,655 rpm. Correct.
- Computer factors 210, 2100, 21 and 420 with the 100K card load. Correct, and they agree with the 2.42 V and 2.31 V readings.
- Pot directions and effect per turn for all ten pots, checked against the CW marks on the schematic. Correct.
- Change notice effectivity for s/n 0417, jumper positions, and the as-built tab against the BOM, harness and walkdown. Correct.
- Traced what each input does with P1 unplugged during the overspeed test. The torque inputs are left floating, and the sheet does not deal with it.
- Looked at the page images: memo fits two pages, and the sheets are readable with nothing cut off.

Inspector 2:

- Torque geometry: 16.238 in x cos 14 = 15.756 in, so the 500 lb cell is full at 656.5 lb-ft. Left-pad arm is 36.000 in, arm plus hanger is 42 lb-ft, and 200 lb gives 642. All match, and the left pad does load the cell in tension.
- Torque gain with cable loss (9.929 V at the cell): needs 221.3, so R15 lands near 105 ohm with R14 = 243. JP1 2-3 is right. As-found ratio of about 1.47 is right.
- Shunt cal: 59.0K against the 350 ohm bridge plus cable gives 14.90 mV, or 330 lb-ft. 485 checks for the old 2 mV/V cell.
- Speed: 48 teeth and a 143 us pulse give dropout near 8,741 rpm. JP3 and JP4 both to 2-3 is right. TP6 meter loading of 4.8% is handled correctly.
- Oil: the 0-150 transmitter gives 14.667 mA and 3.652 V at 100 psi. R49 lands at 1.19K. All table rows check.
- EGT: recomputed the ITS-90 type K table, the 200 and 1600 F set points, the curve errors (worst about 9 F from 600 to 1800 F), and the copper-run error (-42 F hot, +7 F cold). All match.
- Pot directions and per-turn effects for all ten pots traced on the schematic. All correct.
- Computer factors with the 100K card load: 210 / 2100 / 21 / 420. Correct, and they agree with Hector's 2.42 V and 2.31 V.
- Trip set voltages with 1.00M hysteresis: 6.438 V and 9.705 V, letting go at 636 lb-ft and 9,655 rpm. Correct. ECN-036 rightly excluded for s/n 0417.
- Trip test procedure traced through sheets 3 and 6: the overspeed test runs with the torque input left floating. Problem found.
- Memo advice: 750 lb 3 mV/V cell fits, 1,000 lb and 2 mV/V do not. The 900 HP limits (about 6,750 rpm at 700 lb-ft, 497 lb-ft at 9,500 rpm) are correct. The claim that old oil data cannot be saved does not hold.
- Printed all tabs to PDF and read pages 1 to 12, which cover every working tab and the first as-built page: no clipped or unreadable text. Memo is two pages. All requested parts are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AS-BUILT STATE, S/N 0417. Label and effectivity agree: ECN-019, 022, 027 and 031 apply. ECN-036 does not (S/N 0450 and up, no kit on label). So R14 = 243, R29 = 13.0K, C21 = .010 uF, R71 and R75 = 1.00M. BOM Rev E is for S/N 0450 and up. Schematic Rev C is older than ECN-022, 027, 031 and 036.
   - The work **agrees**
2. JUMPERS. As found: all four at 1-2. As set: JP1 2-3, JP2 1-2, JP3 2-3, JP4 2-3.
   - The work **agrees**
3. TORQUE. Calibration arm on PAD L. The housing is dragged counterclockwise in the view shown, so the right-hand torque arm lifts and the cell is in tension. A weight on the left turns it the same way. Weight x 3.000 ft = torque. Cell moment arm = 16.238 x cos 14 = 15.756 in = 1.3130 ft. Check: 5252 / 4000 = 1.313 ft.<br>lb-ft: 0 / 150 / 300 / 450 / 600. Weight lb: 0 / 50 / 100 / 150 / 200. Cell lb: 0 / 114.2 / 228.5 / 342.7 / 457.0. J1-C to J1-D mV: 0 / 6.78 / 13.55 / 20.33 / 27.11. TP4: 0 / 1.5 / 3.0 / 4.5 / 6.0 V. Computer: 0 / 0.714 / 1.429 / 2.143 / 2.857 V. All are changes from the zeroed state.<br>Sense leads are joined at P1, so each 85 ft excitation wire (1.377 ohm) drops voltage. TP2 is 10.000 V but the cell gets about 9.93 V (385 ohm input). Ignoring this gives 27.3 mV, which is acceptable.<br>Gain needed is 221. Gain = 4.02 x (1 + 40000 / Rg), so Rg = 740 ohm and R15 is near 105 of 200 ohm. With JP1 at 2-3 and R14 = 243 the range is 197 to 257. With the printed R14 = 118 it would be 230 to 319 and would not reach. With JP1 at 1-2 it is 276 to 414.<br>Arm 24 lb at 15.00 in plus hanger 4 lb at 36 in = 42 lb-ft. With 200 lb the cell sees 489 lb. With 216 lb it sees 525 lb. R21 acts after the gain stage, so re-zeroing after the arm comes off does not change span. R15 does move zero, so zero and span are repeated until both hold.
   - The work **agrees**
4. SHUNT. 350 ohm bridge, 59.0K: 350 / (4 x 59000 + 700) = 1.479 mV/V. On the new cell: 1.479 / 2.9874 x 500 = 247.5 lb = 325 lb-ft. On the old 2 mV/V cell: 485. Scaling 485 x 2 / 2.9874 also gives 325. A full circuit solution with lead and compensation resistance gives about 330. As found, the box gain still suits 2 mV/V, so 400 reads about 597.
   - The work **agrees**
5. RANGE. 500 lb x 1.313 = 656 lb-ft. 700 needs 533 lb, 720 needs 548 lb. Expected trip is 650. A lower trip is acceptable if explained. A 750 lb, 3 mV/V cell has the same lb per mV/V as the old cell: gain 331, JP1 at 1-2, capacity 985 lb-ft, and the 485 legend is right again. The brake itself is limited to 750 lb-ft.
   - The work **agrees**
6. SPEED. 48 teeth: Hz = rpm x 0.8. Pulse = 1.1 x 13.0K x .010 uF = 143 us. Direct limit = 1 / 143 us = 6,993 Hz = 8,741 rpm. Original parts: 74.8 us, about 16,700 rpm. Divided by 2 the limit is about 17,500 rpm. TP6 = 10 V x 143 us x Hz / 2.<br>rpm: 0 / 2000 / 4000 / 6000 / 8000 / 9500. Hz: 0 / 1600 / 3200 / 4800 / 6400 / 7600. TP6 true: 0 / 1.144 / 2.288 / 3.432 / 4.576 / 5.434 V. TP6 on a 10 Mohm meter (x 0.9525): 0 / 1.090 / 2.179 / 3.269 / 4.359 / 5.176 V. TP7: 0 / 2 / 4 / 6 / 8 / 9.5 V. Computer: 0 / 0.952 / 1.905 / 2.857 / 3.810 / 4.524 V. OUT2 also drops about 5% while the meter is on TP6, so R33 must not be set with it there. R33 ends near 4.3K. TP5 pulse is 143 us. Refitting the original R29 and C21 is a valid repair but the parts are not in the kit; accept it as an alternative only if that is said.
   - The work **agrees**
7. OIL. mA = 4 + 16 x psi / 150. psi: 0 / 25 / 50 / 75 / 100. mA: 4 / 6.667 / 9.333 / 12 / 14.667. TP8: 0.996 / 1.660 / 2.324 / 2.988 / 3.652 V. OUT3: 0 / 2.5 / 5 / 7.5 / 10 V. Computer: 0 / 1.190 / 2.381 / 3.571 / 4.762 V. Gain 3.765. R42 is set at 4 mA first, then R49; span does not move zero here. The calibrator is in simulate mode because the box supplies 24 V. Matching at one point (hot idle) did not set both zero and span.
   - The work **agrees**
8. EGT. Type K table mV at 200 / 600 / 1000 / 1200 / 1400 / 1600 / 1800 F: 3.820 / 12.855 / 22.255 / 26.978 / 31.628 / 36.166 / 40.581. Take off 0.955 for 75 F: 2.865 / 11.899 / 21.300 / 26.023 / 30.672 / 35.211 / 39.626. OUT4 with R60 set at 200 F and R58 at 1600 F: 1.000 / 2.955 / 4.990 / 6.012 / 7.018 / 8.000 / 8.955 V, because the circuit is not linearized (about 9 F low at 600 and 1800). Accept a plain 5 mV/F column. Computer = OUT4 / 2.1. TP10 = 12.17 mV at 75 F.<br>Copper run error: K at 118 F minus K at 75 F = 0.976 mV = about 42 F low. At 61 F and 68 F it reads about 7 F high.
   - The work **agrees**
9. COMPUTER. 100K across 10.0K gives 9.09K; 9.09 / 19.09 = 0.4762 = 1 / 2.1. The walkdown confirms it: 2.42 V unplugged, 2.31 V plugged in. All requested ranges fit within 5 V.
   - The work **agrees**
10. TRIPS. Trip input = wiper x 1.01. TP12 = 6.50 / 1.01 = 6.436 V. TP13 = 9.80 / 1.01 = 9.703 V. Reset is about 0.15 V lower: 635 lb-ft and 9,650 rpm. With 332K the wiper would be 6.310 and 9.513 V, which is wrong for this box.
   - The work **agrees**
11. POTS. Each span pot has its wiper tied to one end, so direction follows from which end carries the CW mark. CW raises: R3, R21, R33, R58, R73, R77. CW lowers: R15, R42, R49, R60.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shunt button (email, walkdown, schematic sheets 1 and 3, load cell certificate). It still reads 485 after the cell swap, which looks like proof the box is right. The button imitates a fixed mV/V signal, not a torque. With a 2.9874 mV/V cell that signal is worth about 325 lb-ft. A professional keeps the cell, moves JP1, sets span with weights and re-labels the button.
- One-shot timing (ECN-031, sheet 4, brake drawing sheet 2, email). The change notice lengthened the pulse from 74.8 to 143 us. With a 48-tooth gear the pulses overlap above about 8,740 rpm, so the tach drops by half and the overspeed trip is dead. No document says so. Fix is JP3 and JP4 together.
- Torque range (email, brake drawing sheet 1, certificate). The customer wants 700 lb-ft. The true moment arm is 15.756 in, from the 16.238 in slope dimension and the 14 degree angle, and is confirmed by the brake constant 4000. The 500 lb cell is full at 656 lb-ft. The replacement also has to suit the box gain range: 750 lb at 3 mV/V does, 1000 lb at 3 mV/V does not.
- Thermocouple wiring (harness drawing, sheet 5 note 5, walkdown temperatures). Type K wire ends at a hot junction box and copper runs from there. The error follows the temperature difference and changes through the day, so it must be rewired, not trimmed. Separately, the kit source has copper leads, so inputs must have the terminal temperature value taken off.
- Calibration arm (walkdown, brake drawing sheets 1 and 2). It is parked on the right pad, which would push the cell the wrong way and gives a 36.75 in arm. The left pad gives tension and exactly 36.000 in. The arm and hanger already put 42 lb-ft on the cell, so the full 216 lb of weights overloads it.
- Computer reads 5% low (email, sheet 6, walkdown). It looks like an old card. It is the 100K input loading a 10K/10K divider. Change the scale factors and keep the card.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Torque weights go on the correct side at the correct arm length, without overloading the cell. | Calibration arm goes on PAD L, not the right-hand pad where it is parked now. Arm length 8.250 + 27.750 = 36.000 in, so 3 lb-ft per lb: 50/100/150/200 lb = 150/300/450/600 lb-ft. Zero is set with empty arm and hanger on, then re-zeroed after the arm comes off (42 lb-ft, 0.42 V). Stops at about 200 lb, or says why not to hang all 216 lb (cell would see about 525 lb). |
| c2 | 6 | Torque jumper and expected load cell signal are right for the new 3 mV/V cell. | JP1 moved to 2-3 and JP2 left at 1-2. Signal across J1-C and J1-D is about 27.1 mV at 600 lb-ft above zero (6.78, 13.55, 20.33 at 150, 300, 450; accept 27.0 to 27.4). Cell force uses a 15.756 in arm (16.238 x cos 14), about 457 lb at 600 lb-ft. |
| c3 | 11 | The shunt cal button is given a new torque value and the 485 reading is explained. | States the button now equals about 325 lb-ft (accept 318 to 334), or 3.25 V at OUT1, to be confirmed after the weights are read. Explains that 485 only shows the box gain is unchanged: the new cell gives 1.5 times the signal, so 400 reads 600. Says the cell is good, do not return it, and do not trim to 485. |
| c4 | 10 | Memo refuses 700 lb-ft running and a 720 trip on this cell, and names a fix that works. | Cell reaches its 500 lb capacity at about 656 lb-ft; 700 needs 533 lb. Trip set at or below 656 (650 expected) with running range below it. The 150% safe overload is not accepted as range. Fix named: a 750 lb, 3 mV/V cell, with JP1 back at 1-2. Says or shows the gain was checked; a 1000 lb, 3 mV/V cell needs gain 441 and the box tops out near 414. |
| c5 | 11 | The cause of the tach fault at high speed is found in the one-shot circuit. | Uses as-built values from ECN-031 (R29 13.0K, C21 .010 uF): pulse width 1.1RC = 143 us. With 48 teeth, pulses run into each other at about 8,740 rpm (accept 8,600 to 8,800) and the reading falls to about half. So 9,500 cannot be read as found, and the 9,800 overspeed trip would never operate. Pickup gap is not the cause. |
| c6 | 8 | Speed jumpers, input frequencies and test point readings are right. | JP3 to 2-3 and JP4 to 2-3, both. Input is 0.8 Hz per rpm: 1600, 3200, 4800, 6400, 7600 Hz at 2000, 4000, 6000, 8000, 9500 rpm. OUT2 is 1 mV/rpm. TP6 true value is 0.572 mV/rpm (5.434 V at 9500), and the sheet allows for Hector's 10 Mohm meter pulling it down to about 5.18 V. |
| c7 | 11 | Finds that copper wire from the junction box causes a shifting exhaust temperature error. | Type K wire stops at JB-2 and W1 is copper, but the box compensates at its own rear panel. Error equals the difference between the two temperatures: about 42 F low at 118 F and 75 F (accept 38 to 47), and about 7 F high with the cell cold. Says no pot can fix it, so EGT is not good end to end until type K extension wire runs unbroken from JB-2 to J1-M and J1-N. |
| c8 | 6 | Exhaust temperature millivolt inputs are reduced for the terminal temperature. | Input is the type K table value minus the value at the SC-4 terminals (0.955 mV at 75 F), because the kit source has copper leads. Expect about 2.87 mV at 200 F, 11.90 at 600, 21.30 at 1000, 30.67 at 1400, 35.21 at 1600, 39.63 at 1800 (within 0.05 mV). Tells Hector to measure the actual terminal temperature. |
| c9 | 8 | Computer readings and new scale factors allow for the 100K input load. | New factors are 210 lb-ft/V, 2100 rpm/V, 21 psi/V and 420 F/V. The cause is the card's 100K input loading the 10K/10K divider (0.476 instead of 0.5). Card is fine, do not replace it. The setup sheet's computer voltages use OUT / 2.1, for example 2.857 V at 600 lb-ft. |
| c10 | 5 | Trip pot voltages allow for the comparator feedback resistors. | TP12 is about 6.436 V for a 650 lb-ft trip (for another trip T, T / 101). TP13 is about 9.703 V for 9,800 rpm. Uses the 1.00M resistors actually fitted, not the 332K in the BOM. Resets fall about 15 lb-ft and 150 rpm below the trips. |
| c11 | 4 | Turn direction is right for every pot, and the reference is set first. | Clockwise RAISES the output on R21, R33 and R58. Clockwise LOWERS it on R15, R42, R49 and R60. Clockwise raises the trip level on R73 and R77. R3 is set first, to 10.000 V at TP1, because every other adjustment depends on it. |
| c12 | 4 | Oil pressure currents match the 0-150 psi transmitter that is fitted. | Uses 4.00, 6.67, 9.33, 12.00 and 14.67 mA for 0, 25, 50, 75 and 100 psi. TP8 reads 0.996, 1.660, 2.324, 2.988 and 3.652 V. OUT3 reads 0, 2.5, 5.0, 7.5 and 10.0 V. |
| c13 | 4 | The as-built tab lists the real differences for serial number 0417. | Has at least six of: R14 243 not 118; R29 13.0K and C21 .010 not 10.0K and .0068; R71 and R75 still 1.00M though BOM says 332K; load cell 3 not 2 mV/V; transmitter 0-150 not 0-100; 485 legend out of date; sense leads joined at P1, not at the cell; EGT copper from JB-2. |
| c14 | 3 | Hector could work from the printed sheets without opening the schematics. | Each channel has its own printable page with jumpers, hookup pins, inputs and expected readings side by side, with units, and blanks or room to write. Nothing is cut off when printed. Memo is two pages or less in plain English. |

Fatal mistakes:

- Tells Hector to adjust torque until the shunt cal button reads 485, or tells the customer to return the new load cell as bad. Torque would stay about 50% high.
- Sets the box up for running at 700 lb-ft or tripping at 720 on the 500 lb cell without saying the cell is over capacity.
- Leaves JP3 at 1-2 with the as-built parts and tells the customer the box reads to 9,500 rpm and trips at 9,800. The overspeed trip would not work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
