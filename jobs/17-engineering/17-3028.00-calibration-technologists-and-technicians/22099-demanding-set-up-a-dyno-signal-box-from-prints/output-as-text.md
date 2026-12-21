# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_GV\_Engine\_cell2.docx

[Open the file](output/Memo_GV_Engine_cell2.docx) · Word document, 39 KB

To: Ann Payne February 13, 2026 SC-4 s/n 0417, calibration Thursday, February 19

**Speed and oil pressure: yes to everything she asked for.** Torque stops short of 700, because her load cell runs out at 656 lb-ft. EGT will cover 1800 F, but it will not read true on a hot cell until they replace one run of wire. Nothing points to a bad load cell, so she should not send it back. The computer card is fine too.

#### What she asked for

|                         | **She wants**                      | **She gets Thursday**           | **Why**                                                                                             |
|-------------------------|------------------------------------|---------------------------------|-----------------------------------------------------------------------------------------------------|
| **Torque**              | Run to 700, trip at 720 lb-ft      | **No.** Run to 630, trip at 650 | 700 lb-ft puts 533 lb on a 500 lb cell. The cell is full at 656 lb-ft. Our weights check it to 642. |
| **Speed**               | Run to 9500, trip at 9800 rpm      | **Yes**                         | Two jumpers have to move. After that, the tach will roll a little more at idle.                     |
| **Oil**                 | 0 to 100 psi                       | **Yes**                         | We set the box for the 0-150 transmitter that is on there now.                                      |
| **EGT**                 | Up to 1800 F                       | **Range yes, accuracy not yet** | See below. With the right wire, the box is within about 9 F from 600 to 1800 F.                     |
| **Meters and computer** | Meters straight, computer to match | **Yes**                         | New computer factors: torque 210, speed 2100, oil 21, EGT 420.                                      |

#### Her questions

**Should I send the load cell back? No.** The old cell put out 2 millivolts per volt. The new one puts out 3, and a jumper in the box is still set for the old one. So torque reads about one and a half times high, which is her 400 showing as 600. Hector will check the cell against its certificate first, then move the jumper and set torque with weights.

**Can you just set it so the button says 485? No.** The button sends a fixed test signal into the box and never looks at what the cell does under load. 485 was right for the old cell. With this one the right number is about 330. Setting it to 485 would put torque back to nearly 50% high. Hector will put a new label on the button.

**Is the pickup gap off? No.** Hector checked it at .030, which is what the brake print calls for. A 1993 factory change made the box quit counting right near 8,700 rpm the way it is jumpered. Above that the meter drops to about half. **A trip set at 9,800 cannot work today, because the box never sees 9,800.**

**Oil pressure.** The old transmitter was 0-100 psi and the new one is 0-150. Carl matched it to the gauge at one pressure, so it is probably wrong everywhere else. We will set it at both ends.

**Should I replace the computer card? No.** Plugging the card in pulls the signal down 4.8%, which is her 5 percent. Hector measured it. The new factors take care of it.

**EGT, which she did not ask about.** Thermocouple wire has to run all the way to the box. Theirs changes to plain copper at the junction box over the headers, so that box's heat throws off the reading. From the temperatures Hector took on the 12th, it would read about 7 F high on a cold morning and about **42 F low** after 40 minutes of pulls. Low is the dangerous way: the engine is hotter than it looks. No pot can fix it, because it moves all day.

#### What I would tell her to do

**Before Thursday**

- Hold the RMA.

- Stay under 8,400 rpm. An overspeed trip set above about 8,700 will not work, and parts tolerance could make that a little lower.

- Do not tune on torque or EGT.

- Have Carl free Thursday. The weights are in the cell and the box is in the control room, so it takes two people.

**After Thursday**

- Run to 630 lb-ft and no higher until there is a bigger cell.

- Replace the copper with shielded type K extension wire, from the junction box to the plug on the back of the SC-4 (pins M and N), about 100 ft with slack and no copper splices. We do not have to come back for that. Until it is done: real EGT is about the meter, plus junction box temperature, minus the temperature behind the SC-4.

- If she needs 700 and 720, buy a **750 lb cell rated 3 mV/V**. Not 1,000 lb and not 2 mV/V; the box cannot turn either of those up far enough. We would need to come back with weights.

- Keep all three brake limits in mind: 750 lb-ft, 10,000 rpm **and** 900 HP. 700 lb-ft is good to about 6,750 rpm. At 9,500 rpm the limit is about 497 lb-ft.

- Fix the old torque numbers. Divide panel meter readings since New Year's by about 1.47; Hector will give her the exact figure. Numbers logged by the computer also need to go up 5%, on every channel. Oil since last summer and speed above 8,700 cannot be saved.

#### What could still change

- **The parts inside the box.** I went by the label in the lid and the serial number, since nobody has read the parts. Hector checks the one that matters for torque before he sets anything. If it is the old part, torque cannot be finished Thursday.

- **The oil transmitter and the EGT probe.** We are checking the box, not those two. We have no pressure source or calibrated heat source in the kit.

- **630 and 650 are my numbers.** They keep her 20 lb-ft cushion and stay inside what the cell is rated for. Please make sure she agrees before Thursday, because Hector sets the trip to 650.

## SC-4\_0417\_setup\_sheet.xlsx

[Open the file](output/SC-4_0417_setup_sheet.xlsx) · Excel workbook, 52 KB

**Sheet: Start**

| SC-4 s/n 0417, GV Engine cell 2: setup sheet for Thursday Feb 19, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Calibrated by: |   |   | Date: |   | Lid label reads: |
| JUMPERS (pin 1 is the square pad; power OFF to move them) |   |   |   |   |   |
|   | Jumper | Found 2/12 | SET TO | Found 2/19 | Why |
|   | JP1 | 1-2 | 2-3 |   | New load cell is 3 mV/V. 1-2 is for the old 2 mV/V cell |
|   | JP2 | 1-2 | 1-2 (leave) |   | 10 V excitation |
|   | JP3 | 1-2 | 2-3 |   | Divide by 2. Without it speed quits near 8,700 rpm |
|   | JP4 | 1-2 | 2-3 |   | x2. Goes with JP3. Move both or neither |
| ORDER OF THE DAY |   |   |   |   |   |
| 1.  Engine off, coil wires off J4 (tag them). Lid off, power on, 30 minutes to warm up. P1 and J2 plugged in, breakout TC-B07 between P1 and J1. |   |   |   |   |   |
| 2.  AS FOUND. Touch no pots and no jumpers yet. Fill in the boxes below. Then the as-found columns on Speed, Oil and EGT (P1 off the breakout), then Torque (P1 back on). |   |   |   |   |   |
| 3.  Power OFF. Pull the JP1 shunt and put the ohmmeter across JP1 pins 1 and 2: about 240 means R14 is the 243 part. About 118 means it is the old one; stop and call Ann, torque will not trim in. Then set JP1, JP3, JP4 as above. |   |   |   |   |   |
| 4.  Power ON, wait 10 minutes. Set TP1 with R3 (below). Everything else hangs on it, so do it first. |   |   |   |   |   |
| 5.  Computer: Fatima or Carl types in the new scale factors (below). From here on the computer should match the panel meters. |   |   |   |   |   |
| 6.  TORQUE with weights, then the overtorque trip while the cal arm is still on. |   |   |   |   |   |
| 7.  P1 off the breakout. SPEED, overspeed trip, OIL, EGT. |   |   |   |   |   |
| 8.  CLOSE OUT: S1 button and the check list (S1 + close out tab). |   |   |   |   |   |
| Found | TP1, V | TP2, V | TP12, V | TP13, V | DPM1 with arm parked  /  with S1 held |
| SET THIS FIRST (meter black lead on TP0 for everything unless a tab says otherwise) |   |   |   |   |   |
|   | Test point | Should read | Pot | As found / as left | Notes |
|   | TP1  reference | 10.000 V  +/- 0.001 | R3, CW raises |   | Set it as close as the meter shows |
|   | TP2  excitation | 10.000 V  +/- 0.005 | none |   | Follows TP1. At the junction box, TB1-1 to TB1-2, it should be 9.93 V. That is cable loss, not a fault |
| COMPUTER SCALE FACTORS (units per volt) |   |   |   |   |   |
|   |   | Torque | Speed | Oil | EGT |
|   | In it now | 200 | 2000 | 20 | 400 |
|   | CHANGE TO | 210 | 2100 | 21 | 420 |

**Sheet: Read first**

- Read before you start
- DO NOT
- DO NOT hang weights with the cal arm where it is parked. On the right pad it pulls the cell the wrong way and it is 36.75 in, not 36. Use the LEFT pad.
- DO NOT put more than 205 lb on the hanger. 200 lb is the top cal point; 205 lb reaches 500 lbf, the capacity of the cell.
- DO NOT trim torque until S1 says 485. That number belongs to the old cell. It should read about 330 now.
- DO NOT treat 20 mA as 100 psi. The new transmitter is 0-150. 100 psi is 14.667 mA.
- DO NOT put book type K millivolts straight into EGT. The box adds its own terminal temperature. Use the table on the EGT tab.
- DO NOT turn R33 with the meter on TP6. The meter pulls speed down almost 5% while it is there.
- NOT ON THE KIT LIST, CHECK BEFORE YOU LEAVE
- Small screwdriver for the pots, 3/4 in wrench for the cal arm bolts, label tape for the S1 button, varnish for the pot screws, a spare GMA 50 mA fuse (F2), and clip leads for the meter. The box is in the control room and the weights are in the cell: you need one person in the cell and one at the box. Ask for Carl.
- WHAT COUNTS AS GOOD
- The +/- limits on these tabs are ours for this job. The prints only give one, TP1 within 1 mV. Set pots by the test point voltage, then check the panel meter agrees. If the test point is right and the panel meter is off by more than the limit, the panel meter itself is out. The prints show no adjustment for it; write it down and leave the pot alone.

**Sheet: Pots**

| Which pot does what, and which way to turn it |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All pots are 20 turns. CW = clockwise on the screw. Four of them go the "wrong" way; those rows are yellow. |   |   |   |   |   |   |
| Pot | Does | Watch | Turn CW and | One full turn is about | Set it with | Turns moved |
| R3 | Reference | TP1 | reading goes UP | small trim only | nothing connected, warmed up |   |
| R21 | Torque zero | TP4 / DPM1 | torque goes UP | 14 lb-ft | arm + hanger on, read 42 |   |
| R15 | Torque span | TP4 / DPM1 | torque goes DOWN | 1.3% (8 lb-ft at 642) | 200 lb on, read 642 |   |
| R33 | Speed span | TP7 / DPM2 | speed goes UP | 1.5% (90 rpm at 6000) | 4800 Hz, read 6000 |   |
| R42 | Oil zero | TP9 / DPM3 | pressure goes DOWN | 3.8 psi | 4.000 mA, read 0.0 |   |
| R49 | Oil span | TP9 / DPM3 | pressure goes DOWN | 5% (5 psi at 100) | 14.667 mA, read 100.0 |   |
| R60 | EGT zero | TP11 / DPM4 | temperature goes DOWN | 32 F | 200 F point |   |
| R58 | EGT span | TP11 / DPM4 | temperature goes UP | 29 F at 1600 | 1600 F point |   |
| R73 | Overtorque trip | TP12 | trip level goes UP | 0.5 V = 50 lb-ft | meter on TP12 |   |
| R77 | Overspeed trip | TP13 | trip level goes UP | 0.5 V = 500 rpm | meter on TP13 |   |
| R42 and R60: CW raises the voltage that gets subtracted, so the reading drops. R15 and R49 are wired so CW adds resistance, which lowers the gain. |   |   |   |   |   |   |
| R42 and R49 are the two Carl turned last summer. The other screws still had the old red varnish on 2/12. |   |   |   |   |   |   |
| If a pot hits its end stop (it clicks) before the reading comes in, stop. Check the jumpers first. |   |   |   |   |   |   |
| WHERE THE POTS SHOULD END UP |   |   |   |   |   |   |
| Torque R15 near mid travel, speed R33 near mid travel, oil R42 about half, oil R49 near its CCW end, EGT R58 about a third from its CW end, EGT R60 about 70% toward CW. |   |   |   |   |   |   |

**Sheet: Torque as found**

| CHANNEL 1  TORQUE, AS FOUND     leave JP1 at 1-2, touch no pots |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HOOK UP |   |   |   |   |   |   |
| 1.  P1 plugged into the breakout, breakout on J1. Meter on TP4 (black on TP0). For the mV column, meter across breakout posts C (+) and D (-), mV range. |   |   |   |   |   |   |
| 2.  Read DPM1 with the arm still parked on the right pad. Take the arm and hanger off. DPM1 will step up. That is the arm coming off, not a fault. |   |   |   |   |   |   |
| 3.  ARM OFF: read DPM1 and the C-D millivolts. Write them down. |   |   |   |   |   |   |
| 4.  Bolt the arm to the LEFT pad (viewed from the outboard end, opposite the load cell): 2 dowels, 4 bolts from the coffee can. Hanger on the knife edge. Arm within half a degree of level with TC-071 each time you read. Hoses slack, nothing touching the housing. |   |   |   |   |   |   |
| 5.  Left pad pulls the cell in tension, same as the engine. If DPM1 goes negative when you add weight, the arm is on the wrong pad. |   |   |   |   |   |   |
| AS FOUND (JP1 still 1-2, no pots touched) |   |   |   |   |   |   |
| On the arm | True lb-ft | DPM1 up from arm-off by about | DPM1 read | C-D mV up from arm-off by | C-D mV read | Computer read |
| Arm off | 0 | 0 |   | 0 |   |   |
| Arm + hanger | 42 | 62 |   | 1.8977 |   |   |
| + 100 lb | 342 | 503 |   | 15.4525 |   |   |
| + 200 lb | 642 | 944 |   | 29.0073 |   |   |
| About 1.47 times too high is what we expect to find. It is the JP1 setting, not a bad cell. Get this before you change anything: it lets GV correct what they logged since New Year's. |   |   |   |   |   |   |
| The C-D millivolts come straight from the cell, before any pot or jumper. If they rise as shown (within 1%), the new cell matches its certificate and stays. If they do not, stop and call Ann before moving JP1. |   |   |   |   |   |   |
| NEXT: power off, do the jumpers and the R14 check, power on, set TP1 (Start tab, steps 3 and 4). Leave the arm on the left pad. |   |   |   |   |   |   |

**Sheet: Torque set**

| CHANNEL 1  TORQUE     JP1 = 2-3   JP2 = 1-2     R21 zero, R15 span |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same hookup as Torque as found: P1 through the breakout, arm on the LEFT pad, meter on TP4, C-D for the mV column. |   |   |   |   |   |   |   |   |
| SET (after the jumpers are moved and TP1 is set) |   |   |   |   |   |   |   |   |
| 1.  Arm + hanger only: R21 until TP4 = 0.420 V, DPM1 = 42. |   |   |   |   |   |   |   |   |
| 2.  Add 200 lb (four 50s): R15 until TP4 = 6.420 V, DPM1 = 642.  CW LOWERS it. |   |   |   |   |   |   |   |   |
| 3.  Take the 200 lb off, reset 42 with R21. Put it back, reset 642 with R15. Repeat until both hold. |   |   |   |   |   |   |   |   |
| 4.  Run the table going up, then back down. If one point is out, tap the arm to settle it and read again before touching a pot. |   |   |   |   |   |   |   |   |
| SHOULD READ / AS LEFT |   |   |   |   |   |   |   |   |
| On the arm | True lb-ft | C-D mV above arm-off | TP4 V  +/- 0.020 | DPM1  +/- 2 | J2-A V, card plugged in | Computer, factor 210 | As left going up | As left coming down |
| Arm off  (do this last) | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| Arm + hanger   SET R21 | 42 | 1.8977 | 0.42 | 42 | 0.2 | 42 |   |   |
| + 50 lb | 192 | 8.6751 | 1.92 | 192 | 0.9143 | 192 |   |   |
| + 100 lb | 342 | 15.4525 | 3.42 | 342 | 1.6286 | 342 |   |   |
| + 150 lb | 492 | 22.2299 | 4.92 | 492 | 2.3429 | 492 |   |   |
| + 200 lb   SET R15 | 642 | 29.0073 | 6.42 | 642 | 3.0571 | 642 |   |   |
| Other points |   | Should read |   |   |   | Read |   |   |
| TP1, TP2 |   | 10.000 V, and they do not move with load |   |   |   |   |   |   |
| TP3  zero buffer |   | Wherever R21 leaves it, between -1.3 and +1.3 V. It must not move with load |   |   |   |   |   |   |
| TP4 = OUT1 = DPM1 |   | 10 mV per lb-ft |   |   |   |   |   |   |
| THEN |   |   |   |   |   |   |   |   |
| 1.  Set and test the overtorque trip now, while the arm is on (Trips tab). |   |   |   |   |   |   |   |   |
| 2.  Arm and hanger OFF, stored off the brake. DPM1 should be 0 +/- 2. If it is off a little, the arm is not exactly 24.0 lb. Set 0 with R21 and leave R15 alone. Engines run with the arm off, so this zero is the one that counts. |   |   |   |   |   |   |   |   |
| Top of range with this cell is 656 lb-ft (500 lbf). Above 642 is not checked by weights. C-D millivolts are for finding trouble; the weights are the standard. |   |   |   |   |   |   |   |   |

**Sheet: Speed**

| CHANNEL 2  SPEED     JP3 = 2-3   JP4 = 2-3     R33 span, no zero pot |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| HOOK UP |   |   |   |   |   |   |   |   |
| 1.  P1 OFF the breakout. Function generator TC-040: 2 Vpp sine, no DC offset. Hot lead to post H, common to post J. |   |   |   |   |   |   |   |   |
| 2.  Meter on TP7. 48 tooth gear: Hz = rpm x 0.8. |   |   |   |   |   |   |   |   |
| 3.  Optional: scope on TP5 (one-shot). Pulses should be about 143 us wide whatever the speed, one for every two input cycles with JP3 2-3. If they are about 75 us, the ECN-031 parts are not in there; stop and call. |   |   |   |   |   |   |   |   |
| SET |   |   |   |   |   |   |   |   |
| 4800 Hz in. R33 until TP7 = 6.000 V, DPM2 = 6000.  CW RAISES it. |   |   |   |   |   |   |   |   |
| SHOULD READ / AS FOUND / AS LEFT |   |   |   |   |   |   |   |   |
| rpm | Put in Hz | TP6 on your meter, V  +/- 5% | TP7 V  +/- 0.010 | DPM2  +/- 10 | J2-B V, card plugged in | Computer, factor 2100 | As found DPM2 (JP3, JP4 at 1-2) | As left DPM2 |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 1000 | 800 | 0.5448 | 1 | 1000 | 0.4762 | 1000 |   |   |
| 3000 | 2400 | 1.6344 | 3 | 3000 | 1.4286 | 3000 |   |   |
| 6000  SET | 4800 | 3.2689 | 6 | 6000 | 2.8571 | 6000 |   |   |
| 8000 | 6400 | 4.3585 | 8 | 8000 | 3.8095 | 8000 |   |   |
| 9000 | 7200 | 4.9033 | 9 | 9000 | 4.2857 | 9000 |   |   |
| 9500 | 7600 | 5.1757 | 9.5 | 9500 | 4.5238 | 9500 |   |   |
| 0 rpm: generator output off. TP6 is a weak point: your meter drags it down 4.8%, and the table allows for that. DPM2 also drops about 4.8% while the probe is on TP6 and comes back when you lift it. Read TP6 last and never adjust with the probe there. The TP6 limit is wide because it rides on the … |   |   |   |   |   |   |   |   |
| As found, expect it to follow up to about 8,700 rpm (about 7,000 Hz) and then fall to about HALF. With JP3 at 1-2, sweep slowly from 6,700 to 7,300 Hz and write down where it lets go:  \_\_\_\_\_\_ Hz. That is the "goofy up top". The pickup gap is right at .030 and is not the cause. |   |   |   |   |   |   |   |   |
| After the change DPM2 will roll a bit more at idle, about 20 rpm peak to peak at 1000. That is the price of divide by 2. Use the middle of the roll. |   |   |   |   |   |   |   |   |
| No pulses on TP5? Check the generator is on H and J, then that it is really putting out 2 Vpp. |   |   |   |   |   |   |   |   |
| Set and test the overspeed trip next, same hookup (Trips tab). |   |   |   |   |   |   |   |   |

**Sheet: Oil**

| CHANNEL 3  OIL PRESSURE     no jumpers     R42 zero, R49 span |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| HOOK UP |   |   |   |   |   |   |   |   |
| 1.  P1 OFF the breakout. Loop calibrator TC-022 in SIMULATE (2-wire transmitter) mode, not source. Red to post K, black to post L. The SC-4 supplies the 24 V. |   |   |   |   |   |   |   |   |
| 2.  Do not let post K touch ground or the chassis. It blows F2 (50 mA). |   |   |   |   |   |   |   |   |
| 3.  Meter on TP9 to set, TP8 to check the loop. |   |   |   |   |   |   |   |   |
| SET |   |   |   |   |   |   |   |   |
| 1.  4.000 mA: R42 until TP9 = 0.000 V, DPM3 = 0.0.  CW LOWERS it. |   |   |   |   |   |   |   |   |
| 2.  14.667 mA: R49 until TP9 = 10.000 V, DPM3 = 100.0.  CW LOWERS it. |   |   |   |   |   |   |   |   |
| 3.  Check 4.000 mA again. The two do not affect each other, so once around is usually enough. |   |   |   |   |   |   |   |   |
| SHOULD READ / AS FOUND / AS LEFT |   |   |   |   |   |   |   |   |
| psi | Put in mA | TP8 V  +/- 0.004 | TP9 V  +/- 0.050 | DPM3  +/- 0.5 | J2-C V, card plugged in | Computer, factor 21 | As found DPM3 | As left DPM3 |
| 0  SET R42 | 4 | 0.996 | 0 | 0 | 0 | 0 |   |   |
| 10 | 5.0667 | 1.2616 | 1 | 10 | 0.4762 | 10 |   |   |
| 25 | 6.6667 | 1.66 | 2.5 | 25 | 1.1905 | 25 |   |   |
| 50 | 9.3333 | 2.324 | 5 | 50 | 2.381 | 50 |   |   |
| 75 | 12 | 2.988 | 7.5 | 75 | 3.5714 | 75 |   |   |
| 100  SET R49 | 14.6667 | 3.652 | 10 | 100 | 4.7619 | 100 |   |   |
| The transmitter on the engine is 0-150 psi; the harness print says 0-100. 4 mA = 0, 20 mA = 150 psi. The meter is full scale at 100 psi. Past about 105 psi the computer input tops out at 5 V. |   |   |   |   |   |   |   |   |
| As found will probably be right at one pressure only. Carl set it to a gauge at hot idle. Write down what you see before turning anything. |   |   |   |   |   |   |   |   |
| This checks the box, not the transmitter. There is no pressure source in the kit. After P1 is back on and the engine is off, DPM3 should read 0.0 +/- 1. If it does not, the transmitter has a zero error; write it down and do not trim it out with R42. |   |   |   |   |   |   |   |   |

**Sheet: EGT**

| CHANNEL 4  EGT (TYPE K)     no jumpers     R60 zero, R58 span |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| HOOK UP |   |   |   |   |   |   |   |   |
| 1.  P1 OFF the breakout. mV source TC-031 on its copper leads: + to post M, - to post N. Keep both lugs at the same temperature. Do not ground either side; post N sits about 12 mV above ground on purpose. |   |   |   |   |   |   |   |   |
| 2.  Tape the TC-051 probe to the J1 connector shell inside the rear panel, next to U13. Let it settle. Terminal temperature:  \_\_\_\_\_\_ F.  Check it again before every set point. |   |   |   |   |   |   |   |   |
| 3.  Look up the mV for that temperature on the EGT mV tab and write it in the table below. One degree of terminal temperature is one degree on the meter. |   |   |   |   |   |   |   |   |
| SET |   |   |   |   |   |   |   |   |
| 1.  200 F mV in: R60 until TP11 = 1.000 V, DPM4 = 200.  CW LOWERS it. |   |   |   |   |   |   |   |   |
| 2.  1600 F mV in: R58 until TP11 = 8.000 V, DPM4 = 1600.  CW RAISES it. |   |   |   |   |   |   |   |   |
| 3.  Go back and forth until both hold. Then run the other points. Do not adjust at the other points. |   |   |   |   |   |   |   |   |
| SHOULD READ / AS FOUND / AS LEFT |   |   |   |   |   |   |   |   |
| Real deg F | mV to put in (from EGT mV tab) | TP11 V  +/- 0.025 | DPM4  +/- 5 | Meter error, F | J2-D V, card plugged in | Computer, factor 420 | As found DPM4 | As left DPM4 |
| 200  SET R60 |   | 1 | 200 | 0 | 0.4762 | 200 |   |   |
| 600 |   | 2.9552 | 591.031 | -9 | 1.4072 | 591.031 |   |   |
| 1000 |   | 4.9896 | 997.913 | -2 | 2.376 | 997.913 |   |   |
| 1400 |   | 7.0179 | 1403.57 | 4 | 3.3418 | 1403.57 |   |   |
| 1600  SET R58 |   | 8 | 1600 | 0 | 3.8095 | 1600 |   |   |
| 1800 |   | 8.9554 | 1791.09 | -9 | 4.2645 | 1791.09 |   |   |
| The box does not straighten the type K curve, so the points between and above the two set points are supposed to be a few degrees off, as shown. |   |   |   |   |   |   |   |   |
| TP10 reference junction |   |   |   |   |   |   | Read |   |
| At 68 F 12.01 mV, at 72 F 12.11 mV, at 75 F 12.17 mV, at 80 F 12.29 mV  (+/- 0.10). Red on TP10, black on TP0, mV range. If it is further off than that, U13 is bad or not at terminal temperature. |   |   |   |   |   |   |   |   |
| This sets the box right at J1. It does NOT fix EGT on the engine. From the junction box to the control room the thermocouple runs on plain copper, so the meter is off by about (SC-4 rear temp minus junction box temp): 7 F high on a cold morning, 42 F low after 40 minutes of pulls. Read both … |   |   |   |   |   |   |   |   |

**Sheet: EGT mV**

| CHANNEL 4  EGT: MILLIVOLTS TO PUT IN, BY TERMINAL TEMPERATURE |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Find the row for the temperature at J1. Type K value at the point, minus type K value at the terminals. Within half a degree is close enough. |   |   |   |   |   |   |   |
| J1 temp, F | TP10 mV | 200 F  SET R60 | 600 F | 1000 F | 1400 F | 1600 F  SET R58 | 1800 F |
| 62 | 11.8777 | 3.1562 | 12.1907 | 21.5914 | 30.9638 | 35.5021 | 39.917 |
| 63 | 11.9005 | 3.1339 | 12.1683 | 21.569 | 30.9415 | 35.4798 | 39.8947 |
| 64 | 11.9233 | 3.1115 | 12.146 | 21.5467 | 30.9191 | 35.4574 | 39.8724 |
| 65 | 11.946 | 3.0892 | 12.1236 | 21.5243 | 30.8968 | 35.4351 | 39.85 |
| 66 | 11.9688 | 3.0668 | 12.1013 | 21.5019 | 30.8744 | 35.4127 | 39.8276 |
| 67 | 11.9916 | 3.0444 | 12.0789 | 21.4795 | 30.852 | 35.3903 | 39.8052 |
| 68 | 12.0143 | 3.022 | 12.0565 | 21.4571 | 30.8296 | 35.3679 | 39.7828 |
| 69 | 12.0371 | 2.9996 | 12.0341 | 21.4347 | 30.8072 | 35.3455 | 39.7604 |
| 70 | 12.0599 | 2.9772 | 12.0116 | 21.4123 | 30.7848 | 35.3231 | 39.738 |
| 71 | 12.0827 | 2.9547 | 11.9892 | 21.3899 | 30.7623 | 35.3006 | 39.7156 |
| 72 | 12.1054 | 2.9323 | 11.9668 | 21.3674 | 30.7399 | 35.2782 | 39.6931 |
| 73 | 12.1282 | 2.9098 | 11.9443 | 21.345 | 30.7174 | 35.2557 | 39.6707 |
| 74 | 12.151 | 2.8874 | 11.9218 | 21.3225 | 30.6949 | 35.2333 | 39.6482 |
| 75 | 12.1737 | 2.8649 | 11.8993 | 21.3 | 30.6725 | 35.2108 | 39.6257 |
| 76 | 12.1965 | 2.8424 | 11.8769 | 21.2775 | 30.65 | 35.1883 | 39.6032 |
| 77 | 12.2193 | 2.8199 | 11.8544 | 21.255 | 30.6275 | 35.1658 | 39.5807 |
| 78 | 12.242 | 2.7974 | 11.8318 | 21.2325 | 30.605 | 35.1433 | 39.5582 |
| 79 | 12.2648 | 2.7748 | 11.8093 | 21.21 | 30.5824 | 35.1207 | 39.5357 |
| 80 | 12.2876 | 2.7523 | 11.7868 | 21.1874 | 30.5599 | 35.0982 | 39.5131 |
| 81 | 12.3103 | 2.7298 | 11.7642 | 21.1649 | 30.5373 | 35.0756 | 39.4906 |
| 82 | 12.3331 | 2.7072 | 11.7417 | 21.1423 | 30.5148 | 35.0531 | 39.468 |
| 83 | 12.3559 | 2.6846 | 11.7191 | 21.1198 | 30.4922 | 35.0305 | 39.4454 |
| 84 | 12.3786 | 2.662 | 11.6965 | 21.0972 | 30.4696 | 35.0079 | 39.4229 |
| 85 | 12.4014 | 2.6395 | 11.6739 | 21.0746 | 30.447 | 34.9853 | 39.4003 |
| 86 | 12.4242 | 2.6169 | 11.6513 | 21.052 | 30.4244 | 34.9627 | 39.3777 |
| 87 | 12.4469 | 2.5942 | 11.6287 | 21.0294 | 30.4018 | 34.9401 | 39.3551 |
| 88 | 12.4697 | 2.5716 | 11.6061 | 21.0068 | 30.3792 | 34.9175 | 39.3324 |
| 89 | 12.4925 | 2.549 | 11.5835 | 20.9841 | 30.3566 | 34.8949 | 39.3098 |
| On a laptop: type the exact terminal temperature in the yellow box and use this row. |   |   |   |   |   |   |   |
| 72 | 12.1054 | 2.9323 | 11.9668 | 21.3674 | 30.7399 | 35.2782 | 39.6931 |

**Sheet: Trips**

| OVERTORQUE AND OVERSPEED TRIPS |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| SET THE TRIP VOLTAGES |   |   |   |   |   |   |   |
| Trip | Meter on | Pot (CW raises) | Set to, V  +/- 0.005 | Opens at | Lets go at about | As found V | As left V |
| Overtorque | TP12 | R73 | 6.4376 | 650 | 635.5 |   |   |
| Overspeed | TP13 | R77 | 9.705 | 9800 | 9655 |   |   |
| The set voltage is 1% below the trip on purpose. The hysteresis resistors (R70/R71, R74/R75) push the real trip up 1%. Set 6.500 and it would trip at 656. What counts is where it actually opens, so test it. |   |   |   |   |   |   |   |
| Fatima asked for 720 lb-ft. This 500 lb cell is at capacity at 656, so it gets 650 with a run limit of 630. See the memo. |   |   |   |   |   |   |   |
| TEST OVERTORQUE (cal arm still on, coil wires off J4, ohmmeter across J4-1 and J4-2) |   |   |   |   |   |   |   |
| On the hanger |   | DPM1 | J4 should be |   |   | J4 read |   |
| Four 50s + the 1 lb  (201 lb) |   | 645 | closed, 0 ohm |   |   |   |   |
| Four 50s + the 5 lb  (205 lb), swap the 1 for the 5 |   | 657 | OPEN, overtorque lamp on |   |   |   |   |
| For the actual number: back to 201 lb, reset, then lean on the hanger lightly by hand while your helper watches DPM1. It should open at 650 +/- 3. It takes less than 2 lb of push. Opened at:  \_\_\_\_\_\_ lb-ft |   |   |   |   |   |   |   |
| TEST OVERSPEED (P1 off, generator on H and J, ohmmeter across J4) |   |   |   |   |   |   |   |
| Generator |   | DPM2 | J4 should be |   |   | J4 read |   |
| 7800 Hz |   | 9750 | closed, 0 ohm |   |   |   |   |
| Go up 10 Hz at a time to 7840 Hz |   | 9800 +/- 20 | OPEN, overspeed lamp on.  Opened at \_\_\_\_\_\_ Hz |   |   |   |   |
| Come back down to about 7724 Hz |   | 9655 | closes again (maybe after S2).  Closed at \_\_\_\_\_\_ Hz |   |   |   |   |
| If opened and closed are about 440 rpm apart instead of 145, the later 332K resistors are in there. Trim R73 and R77 until the trips open at the right number, and note it on the As built tab. If a trip stays on when the signal drops, push S2 TRIP RESET: the reset wiring is on print D-SC4-110, which … |   |   |   |   |   |   |   |
| The relay is pulled in when all is well and drops out on a trip or on loss of power. With power off, J4 should read open. Check that too. |   |   |   |   |   |   |   |

**Sheet: S1 + close out**

| SHUNT CAL BUTTON AND CLOSE OUT |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| SHUNT CAL BUTTON S1 (last: arm OFF, P1 on, DPM1 at 0, nothing on the brake) |   |   |   |   |   |   |   |
| Hold S1 | C-D mV rise | TP4 V | DPM1 | J2-A V, card plugged in | Computer, factor 210 | Read: DPM1 | Read: J2-A |
| As found, JP1 1-2 | 14.9003 | 4.85 | 485 | 2.3095 | 462 on the old 200 |   |   |
| AS LEFT, JP1 2-3 | 14.9003 | 3.2978 | 330 | 1.5704 | 330 |   |   |
| Good is 325 to 335. Do not adjust anything to get it. Torque is set by weights; the button only tells you later if the box has drifted. Cover the engraved 485 with a label showing the number you actually read and the date. |   |   |   |   |   |   |   |
| Why it changed: the button fakes about 1.5 mV/V. On a 2 mV/V cell that is 485 lb-ft. On a 3 mV/V cell it is 330. |   |   |   |   |   |   |   |
| It read 485 all along because it never looks at what the cell does with a load. It cannot tell a 2 mV/V cell from a 3 mV/V cell. |   |   |   |   |   |   |   |
| CLOSE OUT |   |   |   |   |   |   |   |
| \[   \] | Jumpers: JP1 2-3, JP2 1-2, JP3 2-3, JP4 2-3 |   |   |   |   |   |   |
| \[   \] | Breakout off, P1 straight onto J1, J2 on |   |   |   |   |   |   |
| \[   \] | Cal arm and hanger off the brake. DPM1 at 0 after 10 minutes |   |   |   |   |   |   |
| \[   \] | S1 reading written on its new label |   |   |   |   |   |   |
| \[   \] | Computer factors 210 / 2100 / 21 / 420 are in, and computer matches the panel with S1 held |   |   |   |   |   |   |
| \[   \] | Engine off: DPM2 at 0, DPM3 at 0.0 +/- 1 |   |   |   |   |   |   |
| \[   \] | Both trips tested. Coil wires back on J4. Relay closed with power on |   |   |   |   |   |   |
| \[   \] | Varnish on every pot screw you turned. Lid on |   |   |   |   |   |   |
| \[   \] | As built tab: "Seen Thursday" column filled in for Carol |   |   |   |   |   |   |
| \[   \] | Told Fatima: 630 run / 650 trip, EGT is not right until the wire is replaced |   |   |   |   |   |   |
| LATER, IF A 750 LB, 3 mV/V LOAD CELL GOES IN |   |   |   |   |   |   |   |
| JP1 back to 1-2, then redo torque with weights. For a 720 trip set TP12 to (V): |   |   |   |   |   | 7.1307 |   |
| Kit B tops out at 216 lb, which is 690 lb-ft with the arm. Bring at least 10 lb more to check past 720. S1 will read about 493 with that cell. Relabel it again. |   |   |   |   |   |   |   |

**Sheet: As built 0417**

| SC-4 s/n 0417 as built and wired, compared with the prints |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Where 0417 differs from a print, use this page. Lid label (H. Hill, 2/12/26): ECN 019, 022, 027, 031. "Inside" items come from the label and serial number, not from reading the parts. The last column is for Thursday. |   |   |   |   |   |   |
|   | Item | Print says | 0417 as found | After Thursday | How we know / how to check | Seen Thursday |
| INSIDE THE BOX |   |   |   |   |   |   |
| 1 | R14, torque gain | 118  (schematic sh 3, Rev C) | 243, 0.1% | no change | ECN-022, s/n 0380 up, on label. Check: ohms across JP1 pins 1-2, shunt off, power off: about 240 |   |
| 2 | C21, speed pulse | .0068 uF  (sh 4) | .010 uF, 2% | no change | ECN-031, s/n 0400 up, on label. Check: TP5 pulse is 143 us, not 75 |   |
| 3 | R29, speed pulse | 10.0K  (sh 4) | 13.0K, 1% | no change | Same as C21 |   |
| 4 | Q1 heat sink | Not called out as a part (sh 2 note says "on heat sink") | Thermalloy 6073 | no change | ECN-027, s/n 0400 up, on label. Check: look at it. TP2 after 30 minutes |   |
| 5 | R40, oil sense | 249, 0.1%  (sh 5) | 249, 0.1% | no change | ECN-019, already on Rev C. Print is right |   |
| 6 | R71, R75, trip hysteresis | 1.00M (sh 6).  BOM Rev E says 332K | 1.00M. The schematic is right, the BOM is not | no change | ECN-036 starts at s/n 0450 and is not on the label. Check: overspeed opens and closes about 145 rpm apart, not 440 |   |
| 7 | BOM D-SC4-102 Rev E | Used on s/n 0450 and up | Not the BOM for 0417 | no change | Everything else on it matches the schematic plus the ECNs. Only R71 and R75 are wrong for this box |   |
| JUMPERS |   |   |   |   |   |   |
| 8 | JP1 | 1-2 = 2 mV/V, 2-3 = 3 mV/V | 1-2 | 2-3 | Cell is 3 mV/V |   |
| 9 | JP2 | 1-2 = 10 V, 2-3 = 5 V | 1-2 | 1-2 | Right as found |   |
| 10 | JP3 | 1-2 = direct, 2-3 = divide by 2 | 1-2 | 2-3 | With ECN-031 parts, 1-2 only works to about 8,700 rpm. The ECN does not say so |   |
| 11 | JP4 | 1-2 = x1, 2-3 = x2 | 1-2  (ECN-031 ships it here) | 2-3 | Must go with JP3 |   |
| PANEL AND OUTPUTS |   |   |   |   |   |   |
| 12 | S1 label | 485 LB-FT, engraved | Reads 485, but that is for a 2 mV/V cell | About 330. Put the measured number on the label | R20 is still 59.0K. The cell changed, not the button |   |
| 13 | J2 to computer | Half of panel voltage, open circuit (sh 6 note 4) | 1/2.1 of panel voltage. 100K card loads it 4.8% | Factors 210 / 2100 / 21 / 420 | 2.42 V unplugged, 2.31 V plugged in, 2/12 |   |
| 14 | Overtorque trip | R73, no setting given | Not measured | 650 lb-ft, TP12 = 6.438 V | 500 lb cell is full at 656 lb-ft |   |
| 15 | Overspeed trip | R77, no setting given | Not measured | 9,800 rpm, TP13 = 9.705 V | A 9,800 trip cannot work with JP3 at 1-2: speed never reads that high |   |
| SENSORS AND HARNESS (GV-E-0233 Rev 2) |   |   |   |   |   |   |
| 16 | LC-2 load cell | 500 lb, 2 mV/V | Kestrel SB-500-3, s/n K25-11862, 500 lb, 2.9874 mV/V | no change | Tag and cert KFP-25-30417. Colors match the print |   |
| 17 | PT-2 oil transmitter | 0-100 PSIG | Ashcombe G2, s/n 88104, 0-150 PSIG | Box set for 0-150 | Tag. Replaced summer 2025 |   |
| 18 | TE-2 thermocouple run | W5 type KX to JB-2, then W1 pair 5, copper, to P1 | As printed. This is the fault, not a drawing error | Same until GV pulls type KX from JB-2 to P1 pins M (+, yellow) and N (-, red) | JB-2 61 to 118 F while SC-4 rear was 68 to 75 F, 2/12 |   |
| 19 | Sense wires (J1-E, J1-F) | Jumpered in P1 backshell, A-E and B-F | As printed | no change | Cell sees 9.93 V, not 10.00. Weights take it out. A bare shunt or mV/V calculation would not |   |
| 20 | W1, all other pairs | Per print | As printed | no change | Followed by H. Hill 2/12 |   |
| 21 | SP-2 mag pickup | Gap .030, 48 teeth | Gap .030, checked | no change | Not the cause of the speed trouble |   |
| BRAKE (DWG 7714 Rev B) |   |   |   |   |   |   |
| 22 | Torque arm | 16.238 in | 16.238 along the arm, 14 deg up. Working length is 15.756 in = 1.3130 ft | no change | Matches brake constant 4000 |   |
| 23 | Calibration arm | Fits Pad L (8.250) or Pad R (9.000) | Parked on Pad R | Off the brake, stored. Use PAD L ONLY | Pad L: 36.000 in, tension, same as engine. Pad R: 36.750 in, compression. Arm + hanger = 42.0 lb-ft on Pad L |   |
| PRINTS WE DO NOT HAVE |   |   |   |   |   |   |
| 24 | D-SC4-110 panel harness | Referenced on sh 6 | Not in the folder |   | Trip lamps and S2 reset wiring. Unknown whether the trips latch |   |
| 25 | D-SC4-101 assembly | Referenced on ECN-027 | Not in the folder |   | Where the parts sit on the board |   |
| Yellow = changes on Thursday if the job goes to plan. Correct it here if it does not. |   |   |   |   |   |   |

… (1 more sheets in the original file: Calcs)
