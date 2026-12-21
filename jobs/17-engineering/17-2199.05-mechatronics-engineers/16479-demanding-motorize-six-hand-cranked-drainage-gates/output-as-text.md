# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FF4-26-07\_calcs.xlsx

[Open the file](output/FF4-26-07_calcs.xlsx) · Excel workbook, 177 KB

**Sheet: Summary**

| Fountain Fork FF4-26-07: motorizing six Model 540 gates. Calculations |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Comite Gate &amp; Flume Works, original job 11-0238. December 12, 2026. For check by Hassan. Prepared by: \_\_\_\_\_\_\_\_\_\_  Checked by: \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |
| Result | Unit | FL-1 | FL-2 | CR-1 | BC-1 | MO-1 | MO-2 | Tab |
| Actuator |   | DQ60-60 | DQ60-60 | DQ60-60 | DQ60-60 | DQ60-60 | DQ60-60 | GateCalc |
| Ratio (1 = direct) | :1 | 1 | 1 | 2 | 2 | 3 | 2 | GateCalc |
| Stem OD | in | 1.5 | 1.5 | 1.75 | 1.75 | 2.25 | 2 | GateCalc |
| Highest torque at actuator | lb-ft | 40.8226 | 40.8226 | 46.307 | 46.307 | 47.2601 | 47.1547 | GateCalc |
| Share of 60 lb-ft max setting (80% allowed) |   | 0.6804 | 0.6804 | 0.7718 | 0.7718 | 0.7877 | 0.7859 | GateCalc |
| Full stroke | min | 2.4 | 2.4 | 6.4 | 6.4 | 12 | 8 | GateCalc |
| Open / close torque limit | lb-ft | 48 / 24 | 48 / 24 | 54 / 24 | 54 / 24 | 55 / 24 | 55 / 24 | GateCalc |
| C561 stem force, 1.25 x stall | lb | 11437.1 | 11437.1 | 18336.9 | 18336.9 | 22567.5 | 16529 | GateCalc |
| Stem buckling load | lb | 16792.3 | 16792.3 | 21515.4 | 21515.4 | 46443.5 | 27068.4 | GateCalc |
| Hand pull, first pull | lb | 20.1593 | 20.1593 | 22.8676 | 22.8676 | 23.3383 | 23.2863 | GateCalc |
| Flange above (+) or below (-) 100-yr + 1 ft | ft | -0.94 | -0.94 | 0.08 | 0.11 | -3.41 | -0.81 | Elevations |
| Volts over minimum while starting | V | 0.817 | 0.3933 | 1.1802 | 1.0016 | 0.3041 | 0.2775 | VoltDrop |
| Site result | Unit | Fork Lateral |   | Cane Row | Burden Cut | Main Outfall |   |   |
| Taken from battery over 120 h with moves | Ah | 52.2943 |   | 50.0136 | 50.0136 | 70.154 |   | Power |
| Usable battery | Ah | 136 |   | 136 | 136 | 136 |   | Power |
| Days to refill in December | days | 2.5483 |   | 2.3832 | 5.6874 | 6.5538 |   | Power |
| District letter, item by item |   |   |   |   |   |   |   |   |
| Item |   | Result |   |   |   |   |   |   |
| 1.1 Full stroke in 10 min |   | 5 of 6 OK. MO-1 takes 12.0 min, 2.0 over |   |   |   |   |   |   |
| 1.1 Torque within 80% at every gate |   | OK |   |   |   |   |   |   |
| 1.2 By hand, one person, 40 lb or less |   | OK |   |   |   |   |   |   |
| 2.2 Battery, 120 h and two cycles |   | OK |   |   |   |   |   |   |
| 2.2 Motor still starts at 20% charge |   | OK |   |   |   |   |   |   |
| 2.3 Refill in 10 days, worst month |   | OK |   |   |   |   |   |   |
| 2.4 Two modules, four batteries |   | OK |   |   |   |   |   |   |
| 3.1 C561: stem at motor stall, KL/r |   | OK |   |   |   |   |   |   |
| 3.1 Yoke, gearbox and base A at stall |   | OK |   |   |   |   |   |   |
| 3.3 Electrical above flood or submersible |   | OK by IP68 at 4 gates, by height at the other 2 |   |   |   |   |   |   |
| 4.1 One actuator model |   | OK, with a base swap for Fork Lateral |   |   |   |   |   |   |
| For Hassan: please look hardest at these |   |   |   |   |   |   |   |   |
| 1. ES-114 was NOT used for friction. It is for new hand-operated gates (0.25 and 0.15). The October torques say 0.36 running, 0.60 first pull, 0.20 dry thread. On ES-114 numbers every gate looks like a DQ30. |   |   |   |   |   |   |   |   |
| 2. The C561 rule (1.25 x motor stall thrust on the stem) is from memory. There is no copy of C561 in the folder. It is what makes CR-1 and BC-1 need new stems. |   |   |   |   |   |   |   |   |
| 3. MO-1 runs at 79% of max setting on a dry stem, against the 80% rule. At the single highest friction measured it would be 81%. The opening limit is set to allow that. |   |   |   |   |   |   |   |   |
| 4. Panel drop (0.25 V) and #6 tail lengths on VoltDrop are allowances. MO-2 has the least margin. |   |   |   |   |   |   |   |   |
| 5. Actuator centerline is taken at the operator flange elevation. No outline drawing in the folder. |   |   |   |   |   |   |   |   |

**Sheet: Set FL-1**

| FL-1 field settings |   |   |   |   |
|---|---|---|---|---|
| Fork Lateral, serial 540-11-061. Take this sheet to the gate. Write what you left it at in the last column. |   |   |   |   |
| Setting | Set to | Unit | Why, and what to watch | As left |
| Actuator | DQ60-60 / A / LSG |   | Check the nameplate. All six and the spare are the same except for the base. |   |
| Drive | Direct on stem, MA-F10 kit |   |   |   |
| Stem | Existing 1-1/2-4 |   | Clean and grease full length, EP-2, before any setting. |   |
| Torque |   |   |   |   |
| Open torque limit | 48 | lb-ft | Covers a dry stem at full head after a summer shut, plus the 6 lb-ft trip error. |   |
| Close torque limit | 24 | lb-ft | Lowest the actuator allows. Do not raise it to stop a leak. |   |
| Unseat boost | DISABLED |   | Factory setting. Leave it. |   |
| Travel |   |   |   |   |
| Open stop mode | POSITION |   | Factory setting. |   |
| CLOSE STOP MODE | POSITION |   | CHANGE THIS. Factory setting is TORQUE, which would drive the disc into the sill and lift the frame. |   |
| Closed reference, 0.0 in | first seal touch |   | By handwheel: lower until the disc edge just meets the seal. Office reads 0.0 in here. |   |
| Closed stop, past first touch | 0.125 | in | Seal squeeze. O&amp;M allows 1/8 to 1/4 in. |   |
| Same, in actuator turns | 0.5 | turns |   |   |
| Open stop, above first touch | 36 | in | Check by hand first that the stem block clears the yoke by about 3 in. |   |
| Same, in actuator turns | 144 | turns | 4 actuator turns per inch of gate. |   |
| Controls |   |   |   |   |
| Modbus address | 1 |   | 9600 baud, 8-N-1. |   |
| Local direction check | jog from mid-travel |   | OPEN must raise the stem. Check before either end stop is trusted. |   |
| Stroke time, full travel | 2.4 | min | Time it and write it down. |   |
| RTU stroke time-out | 3 | min | Set in the RTU. |   |
| Motor duty | 15 run, then 60 rest | min | Let it cool after 15 min of running. |   |
| Is it right? Torque to expect, opening, greased stem |   |   |   |   |
| Head on gate today (type it in) | 4 | ft | From the staff gauges, same way as in October. |   |
| Gate at | Expect, lb-ft |   | Stop and call the office if over, lb-ft | Read |
| first pull, just after running it | 15.1453 |   | 28.135 |   |
| quarter open | 12.6705 |   | 24.518 |   |
| half open | 10.1957 |   | 20.9011 |   |
| three quarters open | 7.7209 |   | 17.2841 |   |
| full open | 5.2461 |   | 13.6672 |   |
| Gate runs fast, 15 in/min. After the first powered close, check the squeeze with a tape: not over 1/4 in. |   |   |   |   |
| Set by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_    Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_    Head canal / downstream: \_\_\_\_\_\_\_\_\_\_ / \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |

**Sheet: Set FL-2**

| FL-2 field settings |   |   |   |   |
|---|---|---|---|---|
| Fork Lateral, serial 540-11-062. Take this sheet to the gate. Write what you left it at in the last column. |   |   |   |   |
| Setting | Set to | Unit | Why, and what to watch | As left |
| Actuator | DQ60-60 / A / LSG |   | Check the nameplate. All six and the spare are the same except for the base. |   |
| Drive | Direct on stem, MA-F10 kit |   |   |   |
| Stem | Existing 1-1/2-4 |   | Clean and grease full length, EP-2, before any setting. |   |
| Torque |   |   |   |   |
| Open torque limit | 48 | lb-ft | Covers a dry stem at full head after a summer shut, plus the 6 lb-ft trip error. |   |
| Close torque limit | 24 | lb-ft | Lowest the actuator allows. Do not raise it to stop a leak. |   |
| Unseat boost | DISABLED |   | Factory setting. Leave it. |   |
| Travel |   |   |   |   |
| Open stop mode | POSITION |   | Factory setting. |   |
| CLOSE STOP MODE | POSITION |   | CHANGE THIS. Factory setting is TORQUE, which would drive the disc into the sill and lift the frame. |   |
| Closed reference, 0.0 in | first seal touch |   | By handwheel: lower until the disc edge just meets the seal. Office reads 0.0 in here. |   |
| Closed stop, past first touch | 0.125 | in | Seal squeeze. O&amp;M allows 1/8 to 1/4 in. |   |
| Same, in actuator turns | 0.5 | turns |   |   |
| Open stop, above first touch | 36 | in | Check by hand first that the stem block clears the yoke by about 3 in. |   |
| Same, in actuator turns | 144 | turns | 4 actuator turns per inch of gate. |   |
| Controls |   |   |   |   |
| Modbus address | 2 |   | 9600 baud, 8-N-1. |   |
| Local direction check | jog from mid-travel |   | OPEN must raise the stem. Check before either end stop is trusted. |   |
| Stroke time, full travel | 2.4 | min | Time it and write it down. |   |
| RTU stroke time-out | 3 | min | Set in the RTU. |   |
| Motor duty | 15 run, then 60 rest | min | Let it cool after 15 min of running. |   |
| Is it right? Torque to expect, opening, greased stem |   |   |   |   |
| Head on gate today (type it in) | 4 | ft | From the staff gauges, same way as in October. |   |
| Gate at | Expect, lb-ft |   | Stop and call the office if over, lb-ft | Read |
| first pull, just after running it | 15.1453 |   | 28.135 |   |
| quarter open | 12.6705 |   | 24.518 |   |
| half open | 10.1957 |   | 20.9011 |   |
| three quarters open | 7.7209 |   | 17.2841 |   |
| full open | 5.2461 |   | 13.6672 |   |
| Gate runs fast, 15 in/min. After the first powered close, check the squeeze with a tape: not over 1/4 in. FL-2 was not greased in October. |   |   |   |   |
| Set by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_    Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_    Head canal / downstream: \_\_\_\_\_\_\_\_\_\_ / \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |

**Sheet: Set CR-1**

| CR-1 field settings |   |   |   |   |
|---|---|---|---|---|
| Cane Row Road, serial 540-11-063. Take this sheet to the gate. Write what you left it at in the last column. |   |   |   |   |
| Setting | Set to | Unit | Why, and what to watch | As left |
| Actuator | DQ60-60 / B / LSG |   | Check the nameplate. All six and the spare are the same except for the base. |   |
| Drive | Existing BG-2 (2:1), MA-BG kit |   |   |   |
| Stem | NEW 1-3/4-4 (RS-175-540) |   | Clean and grease full length, EP-2, before any setting. |   |
| Torque |   |   |   |   |
| Open torque limit | 54 | lb-ft | Covers a dry stem at full head after a summer shut, plus the 6 lb-ft trip error. |   |
| Close torque limit | 24 | lb-ft | Lowest the actuator allows. Do not raise it to stop a leak. |   |
| Unseat boost | DISABLED |   | Factory setting. Leave it. |   |
| Travel |   |   |   |   |
| Open stop mode | POSITION |   | Factory setting. |   |
| CLOSE STOP MODE | POSITION |   | CHANGE THIS. Factory setting is TORQUE, which would drive the disc into the sill and lift the frame. |   |
| Closed reference, 0.0 in | first seal touch |   | By handwheel: lower until the disc edge just meets the seal. Office reads 0.0 in here. |   |
| Closed stop, past first touch | 0.1875 | in | Seal squeeze. O&amp;M allows 1/8 to 1/4 in. |   |
| Same, in actuator turns | 1.5 | turns |   |   |
| Open stop, above first touch | 48 | in | Check by hand first that the stem block clears the yoke by about 3 in. |   |
| Same, in actuator turns | 384 | turns | 8 actuator turns per inch of gate. |   |
| Controls |   |   |   |   |
| Modbus address | 1 |   | 9600 baud, 8-N-1. |   |
| Local direction check | jog from mid-travel |   | OPEN must raise the stem. Check before either end stop is trusted. |   |
| Stroke time, full travel | 6.4 | min | Time it and write it down. |   |
| RTU stroke time-out | 7.5 | min | Set in the RTU. |   |
| Motor duty | 15 run, then 60 rest | min | Let it cool after 15 min of running. |   |
| Is it right? Torque to expect, opening, greased stem |   |   |   |   |
| Head on gate today (type it in) | 4 | ft | From the staff gauges, same way as in October. |   |
| Gate at | Expect, lb-ft |   | Stop and call the office if over, lb-ft | Read |
| first pull, just after running it | 15.3292 |   | 28.7471 |   |
| quarter open | 12.683 |   | 24.8204 |   |
| half open | 10.0369 |   | 20.8938 |   |
| three quarters open | 7.3907 |   | 16.9671 |   |
| full open | 4.7445 |   | 13.0405 |   |
| Take off any padlock or fishing line first. Only the District keyed lock goes back on. |   |   |   |   |
| Set by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_    Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_    Head canal / downstream: \_\_\_\_\_\_\_\_\_\_ / \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |

**Sheet: Set BC-1**

| BC-1 field settings |   |   |   |   |
|---|---|---|---|---|
| Burden Cut, serial 540-11-064. Take this sheet to the gate. Write what you left it at in the last column. |   |   |   |   |
| Setting | Set to | Unit | Why, and what to watch | As left |
| Actuator | DQ60-60 / B / LSG |   | Check the nameplate. All six and the spare are the same except for the base. |   |
| Drive | Existing BG-2 (2:1), MA-BG kit |   |   |   |
| Stem | NEW 1-3/4-4 (RS-175-540) |   | Clean and grease full length, EP-2, before any setting. |   |
| Torque |   |   |   |   |
| Open torque limit | 54 | lb-ft | Covers a dry stem at full head after a summer shut, plus the 6 lb-ft trip error. |   |
| Close torque limit | 24 | lb-ft | Lowest the actuator allows. Do not raise it to stop a leak. |   |
| Unseat boost | DISABLED |   | Factory setting. Leave it. |   |
| Travel |   |   |   |   |
| Open stop mode | POSITION |   | Factory setting. |   |
| CLOSE STOP MODE | POSITION |   | CHANGE THIS. Factory setting is TORQUE, which would drive the disc into the sill and lift the frame. |   |
| Closed reference, 0.0 in | first seal touch |   | By handwheel: lower until the disc edge just meets the seal. Office reads 0.0 in here. |   |
| Closed stop, past first touch | 0.1875 | in | Seal squeeze. O&amp;M allows 1/8 to 1/4 in. |   |
| Same, in actuator turns | 1.5 | turns |   |   |
| Open stop, above first touch | 48 | in | Check by hand first that the stem block clears the yoke by about 3 in. |   |
| Same, in actuator turns | 384 | turns | 8 actuator turns per inch of gate. |   |
| Controls |   |   |   |   |
| Modbus address | 1 |   | 9600 baud, 8-N-1. |   |
| Local direction check | jog from mid-travel |   | OPEN must raise the stem. Check before either end stop is trusted. |   |
| Stroke time, full travel | 6.4 | min | Time it and write it down. |   |
| RTU stroke time-out | 7.5 | min | Set in the RTU. |   |
| Motor duty | 15 run, then 60 rest | min | Let it cool after 15 min of running. |   |
| Is it right? Torque to expect, opening, greased stem |   |   |   |   |
| Head on gate today (type it in) | 4 | ft | From the staff gauges, same way as in October. |   |
| Gate at | Expect, lb-ft |   | Stop and call the office if over, lb-ft | Read |
| first pull, just after running it | 15.3292 |   | 28.7471 |   |
| quarter open | 12.683 |   | 24.8204 |   |
| half open | 10.0369 |   | 20.8938 |   |
| three quarters open | 7.3907 |   | 16.9671 |   |
| full open | 4.7445 |   | 13.0405 |   |
| BC-1 was stiff from 26 to 38 in. With the new stem that hump must be gone, both directions. If it is still there, stop: it is the guides, not the stem. |   |   |   |   |
| Set by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_    Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_    Head canal / downstream: \_\_\_\_\_\_\_\_\_\_ / \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |

**Sheet: Set MO-1**

| MO-1 field settings |   |   |   |   |
|---|---|---|---|---|
| Main Outfall, serial 540-11-065. Take this sheet to the gate. Write what you left it at in the last column. |   |   |   |   |
| Setting | Set to | Unit | Why, and what to watch | As left |
| Actuator | DQ60-60 / B / LSG |   | Check the nameplate. All six and the spare are the same except for the base. |   |
| Drive | Existing BG-3 (3:1), MA-BG kit |   |   |   |
| Stem | Existing 2-1/4-4 |   | Clean and grease full length, EP-2, before any setting. |   |
| Torque |   |   |   |   |
| Open torque limit | 55 | lb-ft | Covers a dry stem at full head after a summer shut, plus the 6 lb-ft trip error. |   |
| Close torque limit | 24 | lb-ft | Lowest the actuator allows. Do not raise it to stop a leak. |   |
| Unseat boost | DISABLED |   | Factory setting. Leave it. |   |
| Travel |   |   |   |   |
| Open stop mode | POSITION |   | Factory setting. |   |
| CLOSE STOP MODE | POSITION |   | CHANGE THIS. Factory setting is TORQUE, which would drive the disc into the sill and lift the frame. |   |
| Closed reference, 0.0 in | first seal touch |   | By handwheel: lower until the disc edge just meets the seal. Office reads 0.0 in here. |   |
| Closed stop, past first touch | 0.1875 | in | Seal squeeze. O&amp;M allows 1/8 to 1/4 in. |   |
| Same, in actuator turns | 2.25 | turns |   |   |
| Open stop, above first touch | 60 | in | Check by hand first that the stem block clears the yoke by about 3 in. |   |
| Same, in actuator turns | 720 | turns | 12 actuator turns per inch of gate. |   |
| Controls |   |   |   |   |
| Modbus address | 1 |   | 9600 baud, 8-N-1. |   |
| Local direction check | jog from mid-travel |   | OPEN must raise the stem. Check before either end stop is trusted. |   |
| Stroke time, full travel | 12 | min | This is the one gate over 10 min. Time it and write it down. |   |
| RTU stroke time-out | 14 | min | Set in the RTU. |   |
| Motor duty | 15 run, then 60 rest | min | Let it cool after 15 min of running. One full stroke, then an hour. |   |
| Is it right? Torque to expect, opening, greased stem |   |   |   |   |
| Head on gate today (type it in) | 4 | ft | From the staff gauges, same way as in October. |   |
| Gate at | Expect, lb-ft |   | Stop and call the office if over, lb-ft | Read |
| first pull, just after running it | 18.2195 |   | 33.6334 |   |
| quarter open | 15.2332 |   | 29.1042 |   |
| half open | 12.247 |   | 24.575 |   |
| three quarters open | 9.2608 |   | 20.0458 |   |
| full open | 6.2745 |   | 15.5165 |   |
| Actuator is below the 100-year flood. Cable entries and covers must be sealed to IP68. Plug every spare entry. |   |   |   |   |
| Set by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_    Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_    Head canal / downstream: \_\_\_\_\_\_\_\_\_\_ / \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |

**Sheet: Set MO-2**

| MO-2 field settings |   |   |   |   |
|---|---|---|---|---|
| Main Outfall, serial 540-11-066. Take this sheet to the gate. Write what you left it at in the last column. |   |   |   |   |
| Setting | Set to | Unit | Why, and what to watch | As left |
| Actuator | DQ60-60 / B / LSG |   | Check the nameplate. All six and the spare are the same except for the base. |   |
| Drive | Existing BG-2 (2:1), MA-BG kit |   |   |   |
| Stem | Existing 2-4, NEW SG-2 guide |   | Clean and grease full length, EP-2, before any setting. |   |
| Torque |   |   |   |   |
| Open torque limit | 55 | lb-ft | Covers a dry stem at full head after a summer shut, plus the 6 lb-ft trip error. |   |
| Close torque limit | 24 | lb-ft | Lowest the actuator allows. Do not raise it to stop a leak. |   |
| Unseat boost | DISABLED |   | Factory setting. Leave it. |   |
| Travel |   |   |   |   |
| Open stop mode | POSITION |   | Factory setting. |   |
| CLOSE STOP MODE | POSITION |   | CHANGE THIS. Factory setting is TORQUE, which would drive the disc into the sill and lift the frame. |   |
| Closed reference, 0.0 in | first seal touch |   | By handwheel: lower until the disc edge just meets the seal. Office reads 0.0 in here. |   |
| Closed stop, past first touch | 0.1875 | in | Seal squeeze. O&amp;M allows 1/8 to 1/4 in. |   |
| Same, in actuator turns | 1.5 | turns |   |   |
| Open stop, above first touch | 60 | in | Check by hand first that the stem block clears the new guide by about 1-1/2 in. |   |
| Same, in actuator turns | 480 | turns | 8 actuator turns per inch of gate. |   |
| Controls |   |   |   |   |
| Modbus address | 2 |   | 9600 baud, 8-N-1. |   |
| Local direction check | jog from mid-travel |   | OPEN must raise the stem. Check before either end stop is trusted. |   |
| Stroke time, full travel | 8 | min | Time it and write it down. |   |
| RTU stroke time-out | 9.5 | min | Set in the RTU. |   |
| Motor duty | 15 run, then 60 rest | min | Let it cool after 15 min of running. |   |
| Is it right? Torque to expect, opening, greased stem |   |   |   |   |
| Head on gate today (type it in) | 4 | ft | From the staff gauges, same way as in October. |   |
| Gate at | Expect, lb-ft |   | Stop and call the office if over, lb-ft | Read |
| first pull, just after running it | 16.7185 |   | 31.1098 |   |
| quarter open | 14.2722 |   | 27.4356 |   |
| half open | 11.8259 |   | 23.7614 |   |
| three quarters open | 9.3796 |   | 20.0873 |   |
| full open | 6.9333 |   | 16.4131 |   |
| Do not run this gate on power until the SG-2 guide is in, center 67 in above the stem pin with the gate closed. Not greased in October. |   |   |   |   |
| Set by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_    Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_    Head canal / downstream: \_\_\_\_\_\_\_\_\_\_ / \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |

**Sheet: Inputs**

| Inputs: gates, survey and design factors |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue = typed in from a source document or a design choice. Black = formula. Change blue cells only. |   |   |   |   |   |   |   |   |
| Item | Unit | FL-1 | FL-2 | CR-1 | BC-1 | MO-1 | MO-2 | Source |
| Opening width | in | 42 | 42 | 54 | 54 | 60 | 36 | Gate schedule, Gates tab |
| Opening height | in | 36 | 36 | 48 | 48 | 60 | 60 | Gate schedule |
| Travel | in | 36 | 36 | 48 | 48 | 60 | 60 | Gate schedule |
| Max operating differential at CL | ft | 5.5 | 5.5 | 6 | 6 | 5 | 6 | Gate schedule, confirmed by District Nov 2026 |
| Disc weight | lb | 455 | 455 | 665 | 665 | 1060 | 815 | Gate schedule |
| Stem + block weight | lb | 45 | 45 | 60 | 60 | 120 | 140 | Gate schedule (existing stem; a 1-3/4 stem adds under 20 lb) |
| Yoke and lift-nut rated thrust | lb | 15000 | 15000 | 19000 | 19000 | 24000 | 21000 | Gate schedule |
| Existing stem OD | in | 1.5 | 1.5 | 1.5 | 1.5 | 2.25 | 2 | Gate schedule, Stems tab |
| "L", lift nut to stem pin, closed | in | 43 | 43 | 55 | 55 | 67 | 108 | Gate schedule, Stems tab |
| Existing gearbox ratio (1 = none) | :1 | 1 | 1 | 2 | 2 | 3 | 2 | Gate schedule, Stems tab |
| Operator flange, as-built | ft NGVD29 | 19.3 | 19.3 | 22.4 | 21.6 | 14.9 | 17.5 | Gate schedule, 2011 |
| Sill, as-built | ft NGVD29 | 12.22 | 12.22 | 13.32 | 12.52 | 3.82 | 3 | Gate schedule, 2011 |
| Brass cap, 2011 as-built | ft NGVD29 | 16.84 | 16.84 | 19.93 | 19.06 | 15.42 | 15.42 | Yazzie 26-118 |
| Brass cap, Nov 2026 survey | ft NAVD88 | 15.7 | 15.7 | 18.91 | 17.97 | 14.11 | 14.11 | Yazzie 26-118 |
| 100-year stage | ft NAVD88 | 18.1 | 18.1 | 20.3 | 19.4 | 16 | 16 | Yazzie 26-118 (parish study 2024) |
| Ground at panel pole | ft NAVD88 | 17.4 | 17.4 | 20.6 | 19.8 | 18.9 | 18.9 | Yazzie 26-118 |
| Cable route, pole to operator, one way | ft | 38 | 52 | 26 | 64 | 95 | 112 | Yazzie 26-118, section 2 |
| Design factors |   |   |   |   |   |   |   |   |
| Factor | Name in formulas | Value | Where it comes from |   |   |   |   |   |
| Friction, disc on UHMW, running | f\_run | 0.36 | Friction tab: 0.32 to 0.36 fitted on all ten runs, at 15 years old. ES-114 says 0.25 (new). Highest used. |   |   |   |   |   |
| Friction, breakaway after a summer shut, design | f\_brk | 0.6 | Friction tab: mean of the three gates that had sat 98 to 140 days (FL-2, CR-1, MO-1), rounded up. |   |   |   |   |   |
| Friction, breakaway, highest measured | f\_brkmax | 0.62 | Friction tab: FL-2. Used for the opening torque limit so that the limit does not trip on the worst case seen. |   |   |   |   |   |
| Thread friction, stem dry as found | u\_dry | 0.2 | Friction tab: 0.19 to 0.20. Used for torque needed. We assume the six-month greasing will be missed sometimes. |   |   |   |   |   |
| Thread friction, freshly greased | u\_grs | 0.12 | Friction tab. Used for thrust, because a slippery stem turns the same torque into more thrust. |   |   |   |   |   |
| ES-114 running friction (comparison only) | f\_es | 0.25 | ES-114 section 2. Hand-operated standard, new gates. |   |   |   |   |   |
| ES-114 thread friction (comparison only) | u\_es | 0.15 | ES-114 section 3. |   |   |   |   |   |
| Thread pitch = lead | pitch | 0.25 | 4 threads per inch, single start |   |   |   |   |   |
| Modulus of 304 | E\_mod | 28000000 | psi, ES-114 section 4 |   |   |   |   |   |
| Yield, 304 annealed | Fy | 30000 | psi, ES-114 and gate schedule |   |   |   |   |   |
| C561 factor on motor stall thrust | k\_561 | 1.25 | AWWA C561 stem design rule for electric operators, 1.25 x output thrust at motor stall. QUOTED FROM MEMORY, standard not in the job folder. Check against our copy. |   |   |   |   |   |
| Slenderness limit | klr\_max | 200 | ES-114 section 4 and C561 |   |   |   |   |   |
| Share of max torque setting we may use | sel\_lim | 0.8 | Halvorsen catalog, section 1 Selection |   |   |   |   |   |
| Torque trip accuracy, share of max setting | trip\_acc | 0.1 | Halvorsen catalog, section 2 |   |   |   |   |   |
| Stroke time limit | t\_max | 10 | min, District letter 1.1 |   |   |   |   |   |
| Gearbox efficiency | eta\_bg | 0.9 | Gate schedule, Shop parts note |   |   |   |   |   |
| Gearbox input limit, momentary peaks included | T\_bg | 110 | lb-ft, Shop parts note |   |   |   |   |   |
| Gearbox max input speed | rpm\_bg | 75 | rpm, Shop parts note |   |   |   |   |   |
| Handwheel gear option G, ratio | hw\_n | 3 | Halvorsen catalog, section 6 (DQ60) |   |   |   |   |   |
| Handwheel gear option G, efficiency | hw\_eta | 0.9 | Halvorsen catalog, section 6 |   |   |   |   |   |
| Handwheel radius | hw\_r | 0.75 | ft, 18 in wheel |   |   |   |   |   |
| Hand pull target | pull\_max | 40 | lb, ES-114 section 3 |   |   |   |   |   |
| Comfortable hand speed | hw\_rpm | 30 | rpm, our assumption. Tammy's crew averaged about 22 rpm on the MO-1 crank, changing over. |   |   |   |   |   |

**Sheet: Catalog**

| Vendor data used |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Halvorsen DQ-24 Rev. F, Minh's parts list 11/24, NEC Chapter 9 Table 8 (copper, stranded, uncoated, 75 C) |   |   |   |   |   |   |   |   |   |   |
| Actuators |   |   |   |   |   |   |   |   |   |   |
| Model | Frame | rpm | Min setting, lb-ft | Max setting, lb-ft | Locked rotor, lb-ft | Running A at max | Starting A | Locked rotor A | Base A max stem, in | Base A thrust, lb |
| DQ30-18 | 30 | 18 | 12 | 30 | 54 | 8.5 | 17 | 26 | 1.25 | 6000 |
| DQ30-36 | 30 | 36 | 12 | 30 | 54 | 15 | 28 | 41 | 1.25 | 6000 |
| DQ30-60 | 30 | 60 | 12 | 30 | 54 | 24 | 43 | 60 | 1.25 | 6000 |
| DQ60-18 | 60 | 18 | 24 | 60 | 96 | 16 | 30 | 44 | 1.75 | 14000 |
| DQ60-36 | 60 | 36 | 24 | 60 | 96 | 29 | 52 | 75 | 1.75 | 14000 |
| DQ60-60 | 60 | 60 | 24 | 60 | 96 | 46 | 78 | 112 | 1.75 | 14000 |
| DQ120-18 | 120 | 18 | 48 | 120 | 228 | 31 | 61 | 96 | 2.5 | 30000 |
| DQ120-36 | 120 | 36 | 48 | 120 | 228 | 57 | 108 | 168 | 2.5 | 30000 |
| DQ120-60 | 120 | 60 | 48 | 120 | 228 | 91 | 165 | 250 | 2.5 | 30000 |
| Current at part load |   |   | Cable, ohm per 1000 ft at 75 C |   |   |   |   |   |   |   |
| Torque, share of max | Current, share |   | Part | AWG | ohm/kft | Ampacity 75 C, A |   |   |   |   |
| 0 | 0.2 |   | C2-8 | 8 | 0.778 | 50 |   |   |   |   |
| 0.2 | 0.33 |   | C2-6 | 6 | 0.491 | 65 |   |   |   |   |
| 0.33 | 0.42 |   | C2-4 | 4 | 0.308 | 85 |   |   |   |   |
| 0.5 | 0.57 |   | C2-2 | 2 | 0.194 | 115 |   |   |   |   |
| 0.67 | 0.72 |   | C2-1 | 1 | 0.154 | 130 |   |   |   |   |
| 0.8 | 0.83 |   | C2-1/0 | 1/0 | 0.122 | 150 |   |   |   |   |
| 1 | 1 |   | C2-2/0 | 2/0 | 0.0967 | 175 |   |   |   |   |
| Remote power |   |   |   |   |   |   |   |   |   |   |
| Item | Name | Value | Unit and source |   |   |   |   |   |   |   |
| RTU + radio RT-4 | I\_rtu | 0.28 | A continuous, MR Loads |   |   |   |   |   |   |   |
| Charge controller CC-30 | I\_cc | 0.02 | A continuous, MR Loads |   |   |   |   |   |   |   |
| Battery volts transmitter and inputs | I\_misc | 0.02 | A continuous, our allowance |   |   |   |   |   |   |   |
| Actuator asleep, option L | I\_slp | 0.03 | A each, catalog section 4 |   |   |   |   |   |   |   |
| Actuator awake, electronics | I\_awk | 0.35 | A each, catalog section 4 |   |   |   |   |   |   |   |
| Actuator heater, 15 W | I\_htr | 0.63 | A each, catalog section 4 |   |   |   |   |   |   |   |
| Beacon and horn BH-24 | I\_bcn | 0.9 | A while sounding, MR Loads |   |   |   |   |   |   |   |
| Warning before each move | t\_warn | 30 | s, our choice (letter 4.2) |   |   |   |   |   |   |   |
| Position check-in wakes per day | n\_wake | 24 | per actuator, our choice (one an hour) |   |   |   |   |   |   |   |
| Awake time per check-in | t\_wake | 70 | s, 5 s start, read, 60 s to sleep |   |   |   |   |   |   |   |
| Battery string, B-100 | Ah\_str | 100 | Ah at C/20, MR Batteries |   |   |   |   |   |   |   |
| Strings per site | n\_str | 2 | our choice. Cabinet holds four group 31 = two strings |   |   |   |   |   |   |   |
| Cold correction | k\_cold | 0.85 | MR Batteries, 32 F cell |   |   |   |   |   |   |   |
| Depth of discharge allowed | dod | 0.8 | MR Batteries |   |   |   |   |   |   |   |
| Module, PV-200 | W\_pv | 200 | W each, MR PV |   |   |   |   |   |   |   |
| Modules per site | n\_pv | 2 | our choice. District pole limit is two, up to 200 W each |   |   |   |   |   |   |   |
| Array derate | k\_pv | 0.75 | MR PV |   |   |   |   |   |   |   |
| Charge efficiency | k\_chg | 0.85 | MR PV |   |   |   |   |   |   |   |
| Volts for Ah to Wh | V\_nom | 25.6 | MR PV |   |   |   |   |   |   |   |
| Days without sun | d\_dark | 5 | 120 h, letter 2.2 |   |   |   |   |   |   |   |
| Recovery limit | d\_rec | 10 | days, letter 2.3 |   |   |   |   |   |   |   |
| Normal use: open-close cycles per gate per week | cyc\_wk | 1 | our assumption for "running normally" |   |   |   |   |   |   |   |
| Surplus-sun heater hours per day | h\_htr | 3 | h, our assumption. Heaters run only off the CC-30 AUX output |   |   |   |   |   |   |   |
| Battery volts at 80 A pulse, two strings, 100% | V100 | 24.7 | V, MR Batteries |   |   |   |   |   |   |   |
| Same, 50% | V50 | 24 | V |   |   |   |   |   |   |   |
| Same, 20% | V20 | 23 | V |   |   |   |   |   |   |   |
| One string, 20% | V20s | 21.8 | V |   |   |   |   |   |   |   |
| Minimum volts at actuator | V\_min | 20.4 | V, catalog section 1 |   |   |   |   |   |   |   |
| Panel and battery-lead allowance at starting current | V\_pnl | 0.25 | V, our allowance for fuse, breakers, LVD, leads |   |   |   |   |   |   |   |
| Sun: peak sun hours and solar access |   |   |   |   |   |   |   |   |   |   |
| Month | PSH, h/day | Fork Lateral | Cane Row Road | Burden Cut | Main Outfall |   |   |   |   |   |
| Jan | 3.7 | 0.96 | 0.9 | 0.54 | 0.74 |   |   |   |   |   |
| Feb | 4.3 | 0.97 | 0.92 | 0.66 | 0.81 |   |   |   |   |   |
| Mar | 4.7 | 0.98 | 0.94 | 0.78 | 0.88 |   |   |   |   |   |
| Apr | 5 | 0.98 | 0.95 | 0.85 | 0.91 |   |   |   |   |   |
| May | 4.8 | 0.98 | 0.95 | 0.88 | 0.92 |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: Friction**

| What the gates actually take: friction backed out of the October torques |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same equations as ES-114, solved backwards. At full open there is no water load on the disc, so the torque there is the weight alone and gives thread friction. The rest gives disc friction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Gate | Stem | Days shut before test | Ratio x eff | dm, in | tan L | W, lb | Head at 0 in, ft | Open torque at full open | Open torque at 2 in | Open torque at 0 in (first pull) | Torque per lb at full open | Thread friction u | Torque per lb of thrust, k (lb-ft/lb) | Full water load P at 0 in, lb |
| R01 | MO-1 | as-found | 140 | 2.7 | 2.125 | 0.0374 | 1180 | 3.93 | 9.6 | 25.4 | 38.3 | 0.2481 | 0.2021 | 0.022 | 6130.8 |
| R02 | MO-1 | after grease | 0 | 2.7 | 2.125 | 0.0374 | 1180 | 3.82 | 6.3 | 16.6 | 17.9 | 0.1628 | 0.1206 | 0.0144 | 5959.2 |
| R03 | MO-2 | as-found | 1 | 1.8 | 1.875 | 0.0424 | 955 | 4.72 | 10.2 | 25.7 | 28.5 | 0.2461 | 0.1951 | 0.0192 | 4417.92 |
| R04 | FL-1 | as-found | 1 | 1 | 1.375 | 0.0579 | 500 | 4.5 | 7.7 | 22.8 | 25.6 | 0.2688 | 0.2011 | 0.0154 | 2948.4 |
| R05 | FL-1 | after grease | 0 | 1 | 1.375 | 0.0579 | 500 | 4.43 | 5.3 | 15.2 | 16.6 | 0.185 | 0.1218 | 0.0106 | 2902.54 |
| R06 | FL-2 | as-found | 98 | 1 | 1.375 | 0.0579 | 500 | 4.44 | 7.7 | 22.8 | 35.4 | 0.2688 | 0.2011 | 0.0154 | 2909.09 |
| R07 | CR-1 | as-found | 115 | 1.8 | 1.375 | 0.0579 | 725 | 4.57 | 6 | 20.2 | 31.9 | 0.26 | 0.1928 | 0.0149 | 5133.02 |
| R08 | CR-1 | after grease | 0 | 1.8 | 1.375 | 0.0579 | 725 | 4.59 | 4.3 | 13.8 | 15.1 | 0.1863 | 0.123 | 0.0107 | 5155.49 |
| R09 | BC-1 | as-found | 1 | 1.8 | 1.375 | 0.0579 | 725 | 4.54 | 6.2 | 19.8 | 22.4 | 0.2687 | 0.201 | 0.0154 | 5099.33 |
| R10 | BC-1 | after grease | 0 | 1.8 | 1.375 | 0.0579 | 725 | 4.47 | 4.3 | 13.7 | 14.7 | 0.1863 | 0.123 | 0.0107 | 5020.7 |
| Summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What |   |   |   |   |   | Measured | Used |   |   |   |   |   |   |   |   |
| Thread friction, dry, highest |   |   |   |   |   | 0.2021 | 0.2 |   |   |   |   |   |   |   |   |
| Thread friction, greased, average |   |   |   |   |   | 0.1221 | 0.12 |   |   |   |   |   |   |   |   |
| Disc friction running, highest |   |   |   |   |   | 0.3569 | 0.36 |   |   |   |   |   |   |   |   |
| Disc friction first pull, mean of the three gates that had really sat |   |   |   |   |   | 0.6011 | 0.6 |   |   |   |   |   |   |   |   |
| Disc friction first pull, highest |   |   |   |   |   | 0.6183 | 0.62 |   |   |   |   |   |   |   |   |
| MO-2, FL-1 and BC-1 were run by the District the day before the test (Svetlana's log book). Their first pull is only about 1.1 times running and is NOT what they will take in September. The three gates that had sat since May to July took 1.5 to 1.6 times running. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BC-1: torque humps from 26 to 38 in of opening, both directions, and greasing hardly changes it (19.1 lb-ft closing, greased). Frame and guides were clean and the stem cover walks in a circle. That is a bent stem, not friction. The hump is left out of the fit and goes away with the new stem. At 26 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Head check: sill elevations moved to NAVD88 by the cap difference reproduce Tammy's head column on every gate (Elevations tab), so the datum shift is right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: GateCalc**

| Gate by gate: torque, speed, stem and yoke |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One column per gate. The yellow block is the design choice. Everything under it follows. |   |   |   |   |   |   |   |   |
| Quantity | Unit | FL-1 | FL-2 | CR-1 | BC-1 | MO-1 | MO-2 | How |
| 0. Design choice |   |   |   |   |   |   |   |   |
| Actuator |   | DQ60-60 | DQ60-60 | DQ60-60 | DQ60-60 | DQ60-60 | DQ60-60 | Try another model here and watch the checks |
| Base |   | A | A | B | B | B | B | A = takes thrust, stem passes through. B = torque only |
| Gearbox ratio (1 = direct) | :1 | 1 | 1 | 2 | 2 | 3 | 2 | Existing gearboxes kept. None on Fork Lateral |
| Stem OD after the job | in | 1.5 | 1.5 | 1.75 | 1.75 | 2.25 | 2 | 1-3/4 = new RS-175-540 at CR-1 and BC-1. Others existing |
| Longest unsupported stem after the job | in | 43 | 43 | 55 | 55 | 67 | 67 | MO-2: with the new SG-2 guide (Guide tab). It was 108 |
| Gearbox efficiency |   | 1 | 1 | 0.9 | 0.9 | 0.9 | 0.9 |   |
| 1. Loads at maximum differential |   |   |   |   |   |   |   |   |
| Water load on closed disc, P | lb | 3603.6 | 3603.6 | 6739.2 | 6739.2 | 7800 | 5616 | 62.4 x A x Hd, ES-114 section 2 |
| Disc + stem + block, W | lb | 500 | 500 | 725 | 725 | 1180 | 955 |   |
| Opening thrust, first pull after months shut | lb | 2662.16 | 2662.16 | 4768.52 | 4768.52 | 5860 | 4324.6 | f\_brk x P + W |
| Opening thrust, running | lb | 1797.3 | 1797.3 | 3151.11 | 3151.11 | 3988 | 2976.76 |   |
| Closing thrust, running, last inch | lb | 797.296 | 797.296 | 1701.11 | 1701.11 | 1628 | 1066.76 |   |
| 2. Stem thread |   |   |   |   |   |   |   |   |
| Mean thread diameter | in | 1.375 | 1.375 | 1.625 | 1.625 | 2.125 | 1.875 | ES-114 section 3 |
| Root diameter | in | 1.23 | 1.23 | 1.48 | 1.48 | 1.98 | 1.73 | ES-114 section 3 |
| tan L |   | 0.0579 | 0.0579 | 0.049 | 0.049 | 0.0374 | 0.0424 |   |
| Torque per lb of thrust, dry stem | lb-ft/lb | 0.0153 | 0.0153 | 0.0175 | 0.0175 | 0.0218 | 0.0196 | ES-114 section 3, in lb-ft |
| Torque per lb of thrust, greased stem | lb-ft/lb | 0.0105 | 0.0105 | 0.0118 | 0.0118 | 0.0144 | 0.0131 |   |
| Same, ES-114 friction | lb-ft/lb | 0.0123 | 0.0123 | 0.0139 | 0.0139 | 0.0171 | 0.0155 | comparison |
| 3. Torque at the actuator |   |   |   |   |   |   |   |   |
| Torque at the lift nut, first pull, dry | lb-ft | 40.8226 | 40.8226 | 83.3525 | 83.3525 | 127.602 | 84.8784 |   |
| Highest torque at actuator | lb-ft | 40.8226 | 40.8226 | 46.307 | 46.307 | 47.2601 | 47.1547 | first pull, dry stem, full differential |
| Actuator max setting | lb-ft | 60 | 60 | 60 | 60 | 60 | 60 | catalog |
| Share of max setting used |   | 0.6804 | 0.6804 | 0.7718 | 0.7718 | 0.7877 | 0.7859 | must be 80% or less |
| Torque check, 80% rule |   | OK | OK | OK | OK | OK | OK |   |
| Same at the highest friction measured (0.62) | lb-ft | 41.9277 | 41.9277 | 47.6159 | 47.6159 | 48.5182 | 48.3794 | sensitivity. MO-1 and MO-2 go a hair over 80%, still inside the trip band |
| What ES-114 would have said (0.25 and 0.15) | lb-ft | 17.2346 | 17.2346 | 18.6246 | 18.6246 | 19.862 | 20.3426 | why ES-114 cannot be used to size these motors |
| Opening limit to set | lb-ft | 48 | 48 | 54 | 54 | 55 | 55 | highest friction + trip error, rounded up |
| Opening limit cannot trip early |   | OK | OK | OK | OK | OK | OK | limit less 6 lb-ft trip error still covers the need |
| Closing torque needed, running, dry | lb-ft | 12.226 | 12.226 | 16.5195 | 16.5195 | 13.1296 | 11.6318 | last inch, full differential |
| Closing limit to set | lb-ft | 24 | 24 | 24 | 24 | 24 | 24 | lowest the actuator allows is 24 |
| Closing limit cannot trip early |   | OK | OK | OK | OK | OK | OK |   |
| Thrust on the gate if it closes on something, greased, limit + error | lb | 2859.27 | 2859.27 | 4584.22 | 4584.22 | 5641.87 | 4132.26 | for information: this is why the closed stop is set on POSITION |
| Closing trip thrust: yoke rating, and 2 x on buckling (ES-114) |   | OK | OK | OK | OK | OK | OK | Euler |
| 4. Speed and duty |   |   |   |   |   |   |   |   |
| Output speed | rpm | 60 | 60 | 60 | 60 | 60 | 60 |   |
| Actuator turns per inch of gate |   | 4 | 4 | 8 | 8 | 12 | 8 |   |
| Actuator turns, full stroke |   | 144 | 144 | 384 | 384 | 720 | 480 | MO-1 = 720, same as Tammy counted |
| Full stroke time | min | 2.4 | 2.4 | 6.4 | 6.4 | 12 | 8 | not counting the 30 s warning |
| 10 minutes or less |   | OK | OK | OK | OK | NO | OK | MO-1 is the one deviation |
| Inside the 15 minute motor duty |   | OK | OK | OK | OK | OK | OK |   |
| Gearbox: speed and momentary torque |   | OK | OK | OK | OK | OK | OK | locked rotor torque against 110 lb-ft |
| 5. Stem, yoke and nut with the motor stalled (AWWA C561) |   |   |   |   |   |   |   |   |
| Locked rotor torque at 28.8 V | lb-ft | 96 | 96 | 96 | 96 | 96 | 96 | catalog |
| Stall thrust on stem, greased | lb | 9149.67 | 9149.67 | 14669.5 | 14669.5 | 18054 | 13223.2 | worst thrust the drive can make |
| C561 stem design force | lb | 11437.1 | 11437.1 | 18336.9 | 18336.9 | 22567.5 | 16529 | 1.25 x stall |
| Root area | sq in | 1.1882 | 1.1882 | 1.7203 | 1.7203 | 3.0791 | 2.3506 |   |
| Slenderness KL/r |   | 139.837 | 139.837 | 148.649 | 148.649 | 135.353 | 154.913 | K = 1, r = d/4 |
| Buckling load | lb | 16792.3 | 16792.3 | 21515.4 | 21515.4 | 46443.5 | 27068.4 | Euler above Cc = 136, Johnson below |
| KL/r 200 or less |   | OK | OK | OK | OK | OK | OK |   |
| Buckling load covers C561 force |   | OK | OK | OK | OK | OK | OK |   |
| Stall thrust within yoke and lift nut rating |   | OK | OK | OK | OK | OK | OK | beyond ES-114, which only asks this of operating thrust |
| Base A: stem size and thrust rating |   | OK | OK | OK | OK | OK | OK | Fork Lateral only |
| Stall thrust if thread friction were 0.10 | lb | 10334.9 | 10334.9 | 16676.7 | 16676.7 | 20720.1 | 15111 | sensitivity |
| C561 still met at 0.10 |   | OK | OK | OK | OK | OK | OK |   |
| 6. The same check on the gates as they stand today, with this actuator on them |   |   |   |   |   |   |   |   |

… (19 more rows in the original file)

**Sheet: Selection**

| Every actuator in the catalog against every gate, gearbox and stem we can fit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full differential, dry stem, first pull after months shut. Live: change the friction on Inputs and the grid moves. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK = passes. T = over 80% of max torque. S = slower than 10 min. G = stall breaks the gearbox limit. C = stem fails C561 at stall or KL/r over 200. Y = stall over yoke rating. B = base A cannot take the stem or thrust. M = over the 15 min motor duty. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gate | Stem OD, in | Stem is | Gear ratio | Torque at actuator, lb-ft | Torque/lb greased | KL/r | Buckling load, lb | Turns | DQ30-18 | DQ30-36 | DQ30-60 | DQ60-18 | DQ60-36 | DQ60-60 | DQ120-18 |
| FL-1, FL-2 | 1.5 | existing | 1 | 40.8226 | 0.0105 | 139.837 | 16792.3 | 144 | T B | T B | T B | OK | OK | OK | C Y |
| FL-1, FL-2 | 1.5 | existing | 2 | 22.6792 | 0.0105 | 139.837 | 16792.3 | 288 | S M | OK | OK | S M C Y | C Y | C Y | S M G C Y |
| FL-1, FL-2 | 1.5 | existing | 3 | 15.1195 | 0.0105 | 139.837 | 16792.3 | 432 | S M C | S C | C | S M C Y | S C Y | C Y | S M G C Y |
| FL-1, FL-2 | 1.75 | RS-175 | 1 | 46.5339 | 0.0118 | 116.216 | 32692.2 | 144 | T B | T B | T B | OK | OK | OK | Y |
| FL-1, FL-2 | 1.75 | RS-175 | 2 | 25.8522 | 0.0118 | 116.216 | 32692.2 | 288 | T S M | T | T | S M | OK | OK | S M G C Y |
| FL-1, FL-2 | 1.75 | RS-175 | 3 | 17.2348 | 0.0118 | 116.216 | 32692.2 | 432 | S M | S | OK | S M Y | S Y | Y | S M G C Y |
| CR-1, BC-1 | 1.5 | existing | 1 | 73.1223 | 0.0105 | 178.862 | 10264.1 | 192 | T S B | T B | T B | T S C | T C | T C | S C Y |
| CR-1, BC-1 | 1.5 | existing | 2 | 40.6235 | 0.0105 | 178.862 | 10264.1 | 384 | T S M C | T S C | T C | S M C | S C | C | S M G C Y |
| CR-1, BC-1 | 1.5 | existing | 3 | 27.0823 | 0.0105 | 178.862 | 10264.1 | 576 | T S M C | T S M C | T C | S M C Y | S M C Y | C Y | S M G C Y |
| CR-1, BC-1 | 1.75 | RS-175 | 1 | 83.3525 | 0.0118 | 148.649 | 21515.4 | 192 | T S B | T B | T B | T S | T | T | S C Y |
| CR-1, BC-1 | 1.75 | RS-175 | 2 | 46.307 | 0.0118 | 148.649 | 21515.4 | 384 | T S M | T S | T | S M | S | OK | S M G C Y |
| CR-1, BC-1 | 1.75 | RS-175 | 3 | 30.8713 | 0.0118 | 148.649 | 21515.4 | 576 | T S M | T S M | T | S M C Y | S M C Y | C Y | S M G C Y |
| CR-1, BC-1 | 2 | RS-200 | 1 | 93.5911 | 0.0131 | 127.168 | 39568.6 | 192 | T S B | T B | T B | T S B | T B | T B | S |
| CR-1, BC-1 | 2 | RS-200 | 2 | 51.9951 | 0.0131 | 127.168 | 39568.6 | 384 | T S M | T S | T | T S M | T S | T | S M G Y |
| CR-1, BC-1 | 2 | RS-200 | 3 | 34.6634 | 0.0131 | 127.168 | 39568.6 | 576 | T S M | T S M | T | S M Y | S M Y | Y | S M G C Y |
| MO-1 | 1.75 | RS-175 | 1 | 102.431 | 0.0118 | 181.081 | 14498.6 | 240 | T S B | T B | T B | T S | T | T | T S C |
| MO-1 | 1.75 | RS-175 | 2 | 56.9063 | 0.0118 | 181.081 | 14498.6 | 480 | T S M | T S | T | T S M C | T S C | T C | S M G C Y |
| MO-1 | 1.75 | RS-175 | 3 | 37.9375 | 0.0118 | 181.081 | 14498.6 | 720 | T S M C | T S M C | T S C | S M C | S M C | S C | S M G C Y |
| MO-1 | 2 | RS-200 | 1 | 115.013 | 0.0131 | 154.913 | 27068.4 | 240 | T S B | T B | T B | T S B | T B | T B | T S |
| MO-1 | 2 | RS-200 | 2 | 63.8964 | 0.0131 | 154.913 | 27068.4 | 480 | T S M | T S | T | T S M | T S | T | S M G C Y |
| MO-1 | 2 | RS-200 | 3 | 42.5976 | 0.0131 | 154.913 | 27068.4 | 720 | T S M | T S M | T S | S M | S M | S | S M G C Y |
| MO-1 | 2.25 | existing | 1 | 127.602 | 0.0144 | 135.353 | 46443.5 | 240 | T S B | T B | T B | T S B | T B | T B | T S |
| MO-1 | 2.25 | existing | 2 | 70.8901 | 0.0144 | 135.353 | 46443.5 | 480 | T S M | T S | T | T S M | T S | T | S M G Y |
| MO-1 | 2.25 | existing | 3 | 47.2601 | 0.0144 | 135.353 | 46443.5 | 720 | T S M | T S M | T S | S M | S M | S | S M G C Y |
| MO-2 | 1.75 | RS-175 | 1 | 75.5929 | 0.0118 | 181.081 | 14498.6 | 240 | T S B | T B | T B | T S | T | T | S C |
| MO-2 | 1.75 | RS-175 | 2 | 41.9961 | 0.0118 | 181.081 | 14498.6 | 480 | T S M | T S | T | S M C | S C | C | S M G C Y |
| MO-2 | 1.75 | RS-175 | 3 | 27.9974 | 0.0118 | 181.081 | 14498.6 | 720 | T S M C | T S M C | T S C | S M C Y | S M C Y | S C Y | S M G C Y |
| MO-2 | 2 | existing | 1 | 84.8784 | 0.0131 | 154.913 | 27068.4 | 240 | T S B | T B | T B | T S B | T B | T B | S |
| MO-2 | 2 | existing | 2 | 47.1547 | 0.0131 | 154.913 | 27068.4 | 480 | T S M | T S | T | S M | S | OK | S M G C Y |
| MO-2 | 2 | existing | 3 | 31.4364 | 0.0131 | 154.913 | 27068.4 | 720 | T S M | T S M | T S | S M | S M | S | S M G C Y |
| MO-2 | 2.25 | RS-225 | 1 | 94.1687 | 0.0144 | 135.353 | 46443.5 | 240 | T S B | T B | T B | T S B | T B | T B | S |
| MO-2 | 2.25 | RS-225 | 2 | 52.3159 | 0.0144 | 135.353 | 46443.5 | 480 | T S M | T S | T | T S M | T S | T | S M G Y |
| MO-2 | 2.25 | RS-225 | 3 | 34.8773 | 0.0144 | 135.353 | 46443.5 | 720 | T S M | T S M | T S | S M | S M | S | S M G C Y |
| Boxed in red = what we are building. DQ60-60 is the only model that passes at Fork Lateral, Cane Row, Burden Cut and MO-2 alike. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MO-1: no model passes at any ratio or stem. The boxed one fails on S only (12 min). Going to 2:1 gets 8 min but needs about 71 lb-ft from a 60 lb-ft actuator when the stem is dry. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A DQ120 on our gearboxes can put 228 lb-ft into a box good for 110. Direct on the MO-1 stem it needs 128 lb-ft dry against the 96 it is allowed, and it would not share a spare with Fork Lateral. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MO-2 rows assume the stem guide is in place. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (8 more sheets in the original file: Guide, Elevations, StrokeEnergy, Power, VoltDrop, Parts, Storm2024, TorqueLog)

## FF4-26-07\_drawing\_set\_RevA.pdf

[Open the file](output/FF4-26-07_drawing_set_RevA.pdf) · PDF, 147 KB

```
--- page 1 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 1 OF 13
G-1
G-1   GENERAL: WHAT GOES ON EACH GATE, NOTES AND HOLDS
Gate
Site
Actuator
Mount
Stem
Existing operator
Other change
Full stroke
Open / close limit, lb-ft
Open turns at
actuator
Sheet
FL-1
Fork Lateral
DQ60-60/A/LSG
Direct, MA-F10
Keep 1-1/2-4
Handwheel and ball-thrust lift nut come off
New SC-36 cover on top
2.4 min
48 / 24
144
M-1
FL-2
Fork Lateral
DQ60-60/A/LSG
Direct, MA-F10
Keep 1-1/2-4
Handwheel and ball-thrust lift nut come off
New SC-36 cover on top
2.4 min
48 / 24
144
M-1
CR-1
Cane Row Road
DQ60-60/B/LSG
BG-2 input, MA-BG
NEW 1-3/4-4, RS-175-540
BG-2 stays, crank comes off
New nut and block with stem, SC-48
6.4 min
54 / 24
384
M-2
BC-1
Burden Cut
DQ60-60/B/LSG
BG-2 input, MA-BG
NEW 1-3/4-4, RS-175-540. Old
one is bent
BG-2 stays, crank comes off
New nut and block with stem, SC-48
6.4 min
54 / 24
384
M-2
MO-1
Main Outfall
DQ60-60/B/LSG
BG-3 input, MA-BG
Keep 2-1/4-4
BG-3 stays, crank comes off
SC-60
12.0 min
55 / 24
720
M-3
MO-2
Main Outfall
DQ60-60/B/LSG
BG-2 input, MA-BG
Keep 2-4
BG-2 stays, crank comes off
NEW SG-2 stem guide, SC-60
8.0 min
55 / 24
480
M-4
MO-1 at 12 minutes is over the 10 minute limit in District letter 1.1. Deviation requested. Spare: one DQ60-60/B/LSG plus a loose base A.
GENERAL NOTES
1.
Elevations are NAVD88. The 2011 schedule is NGVD29. Each site has its own shift, from the surveyed brass caps: Fork Lateral
-1.14, Cane Row Road -1.02, Burden Cut -1.09, Main Outfall -1.31 ft. Operator flanges were not shot.
2.
No welding on frames or yokes. No underwater work. New brackets are clamped or bolted above water.
3.
Every actuator is option S, rated 26 ft for 96 hours. Use cable glands and plugs with the same rating. Option L for power, option G so
one person can turn it.
4.
Closed stop is on POSITION at all six gates. The actuator comes set to TORQUE. Change it before the first powered close.
5.
Unseat boost stays disabled.
6.
Nothing that is not submersible goes below the 100-year stage plus 1 ft: junction boxes, stop buttons, beacons, panels, battery
cabinets.
7.
One motor at a time at each site. The cable and battery are sized for one start, not two.
8.
Clean and grease every stem, full thread, EP-2, before setting anything. Torque settings cover a dry stem, but grease is still due
every six months (OM-540 7.1).
9.
DC negative is bonded to ground once, at the negative bus in the panel.
10. Actuator and gearbox outlines are schematic. Halvorsen dimensions were not in the job folder.
HOLDS: clear these first
1.
DRIVE NUT THREAD HAND, FL-1 and FL-2. OM-540 says counterclockwise opens, which means a left-hand thread. Send a photo
of the stem before Halvorsen cuts the nuts. The actuators themselves are not on hold.
2.
STEM REACH, FL-1 and FL-2. Measure stem above the yoke flange, gate closed. It must pass right through the base A nut. Nut may
sit up to 9 in above the present one. If the stem is short, use RS-175-540 and bore the nuts 1-3/4-4.
3.
TERMINALS 14 AND 15. The catalog lists OPEN, CLOSE, STOP, ESD, INTERLOCK for 11 to 15. We took them in that order, so 14
= ESD and 15 = INTERLOCK. Check on the Halvorsen drawing.
4.
CC-30 PV INPUT AND AUX. We assumed one 36 V class module voltage (two in parallel) is enough to charge and that AUX can
carry a relay coil.
5.
LEVEE BOARD. Conduit, ground rod and any new post at Main Outfall need their approval.
6.
C561. The 1.25 x stall rule used for the stems is from memory. Check our copy.
SITE ELEVATIONS AND PANEL HEIGHTS
Gate
Sill
Operator flange
100-year stage
Lowest for
non-submersible
Flange above (+) or
below (-)
Ground at pole
Bottom of panel and battery cabinet
Cable route, pole to
gate
FL-1
11.08
18.16
18.10
19.10
-0.94 ft
17.4
19.9 or higher (30 in above ground)
38 ft
FL-2
11.08
18.16
18.10
19.10
-0.94 ft
17.4
19.9 or higher (30 in above ground)
52 ft
CR-1
12.30
21.38
20.30
21.30
+0.08 ft
20.6
23.1 or higher (30 in above ground)
26 ft
BC-1
11.43
20.51
19.40
20.40
+0.11 ft
19.8
22.3 or higher (30 in above ground)
64 ft
MO-1
2.51
13.59
16.00
17.00
-3.41 ft
18.9
21.4 or higher (30 in above ground)
95 ft
MO-2
1.69
16.19
16.00
17.00
-0.81 ft
18.9
21.4 or higher (30 in above ground)
112 ft
SHEETS
No.
Title
G-1
General
E-1
Power one-line
E-2
Panel wiring, Main Outfall
E-3
Field wiring, MO-1 and MO-2
E-4
Panel layout, terminals, cables
C-1
How it behaves: moves and interlocks
C-2
How it behaves: alarms, points, set values
M-1 to
M-4
Mounting: FL / CR and BC / MO-1 / MO-2
B-1, B-2
Parts list, all sites

--- page 2 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 2 OF 13
E-1
E-1   POWER ONE-LINE, MAIN OUTFALL (other sites: same, see table)
PV1  PV-200
200 W, 36 V class
PV2  PV-200
200 W, 36 V class
District standard pole, two modules, parallel, south, 45 deg
CB1
20 A 2P
SPD1
SPD-24
CC1  CC-30
MPPT, 24 V, 30 A
AUX on at 27.2 V
CB2
40 A 2P
AUX to K2 coil (E-2)
DISTRICT BATTERY CABINET, 4 x B-100 (12 V 100 Ah AGM)
B1
B2
F1
Class T 125 A
B3
B4
F2
Class T 125 A
to NEG bus, C2-1/0, bonded to ground once, at the bus
String A = B1+B2. String B = B3+B4. Equal lead lengths.
CB3
125 A 2P, battery main
C2-1/0
+24 V BUS
SPD2
SPD-24
LVD1
LVD-100
motors only
MOTOR BUS
CB4
100 A 2P
TB1-1, 2
C2-2/0, 95 ft
+ #6 green ground
JB-1
JB-12
SPD-24
C2-6, 8 ft max
MO-1
DQ60-60
/B/LSG
46 A run max
78 A start
112 A stalled
CB5
100 A 2P
TB1-3, 4
C2-2/0, 112 ft
+ #6 green ground
JB-2
JB-12
SPD-24
C2-6, 5 ft max
MO-2
DQ60-60
/B/LSG
46 A run max
78 A start
112 A stalled
ONE MOTOR AT A TIME (C-1)
CB6
10 A 2P
FU1, FU2  3 A
Gate circuits, TB2 and TB3
FU3  3 A
U1 RTU + radio, RT-4 (0.28 A)
FU4  3 A
K3 to beacon and horn (0.9 A)
FU5  3 A
K1 run permit, relay coils
(from FU5)
TX1 battery volts to RTU AI1
CB7
10 A 2P
K2
by CC-30 AUX
FU6  2 A
MO-1 actuator heater, terminals 33, 34 (0.63 A)
FU7  2 A
MO-2 actuator heater, terminals 33, 34 (0.63 A)
Heaters run only on spare sun. They never drain the battery at night.
Site
Actuators
Main cable (one way)
#6 tail
Breakers on motor bus
Volts at actuator, starting, battery at 20%
Battery used, 120 h + moves
Usable
Refill in December
Fork Lateral
FL-1, FL-2
FL-1: C2-2, 38 ft; FL-2: C2-2, 52 ft
5 ft / 5 ft
CB4, CB5
21.2 V / 20.8 V (20.4 min)
52 Ah
136 Ah
2.5 days
Cane Row Road
CR-1
CR-1: C2-2, 26 ft
5 ft
CB4 only
21.6 V (20.4 min)
50 Ah
136 Ah
2.4 days
Burden Cut
BC-1
BC-1: C2-2/0, 64 ft
5 ft
CB4 only
21.4 V (20.4 min)
50 Ah
136 Ah
5.7 days
Main Outfall
MO-1, MO-2
MO-1: C2-2/0, 95 ft; MO-2: C2-2/0, 112 ft
8 ft / 5 ft
CB4, CB5
20.7 V / 20.7 V (20.4 min)
70 Ah
136 Ah
6.6 days
NOTES
1.
Same panel at every site. Leave out CB5, SS2, TB3,
FU2 and FU7 where there is one gate.
2.
LVD1: open at 22.0 V after 10 s, close at 25.0 V. RTU
stays on.
3.
Modules in parallel: in series they would pass the 60 V
breaker rating.
4.
DC-DC and HTR from the stock list are not used. HTR
alone would draw 1.25 A.

--- page 3 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 3 OF 13
E-2
E-2   PANEL WIRING, MAIN OUTFALL: CONTROL
+24 V  (CB6 load side)
0 V (NEG bus)
1
RTU and radio
FU3
U1  RT-4
RTU+
2
Battery volts to RTU (reads +24 V bus)
FU5
TX1  0-40 V
AI1
4-20 mA
PERMIT+
3
Run permit. RTU drops it to stop any move
PERMIT+
DO4
K1
4
Beacon and horn relay
PERMIT+
DO3
K3
5
Beacon and horn BH1, at the gates
FU4
K3
113
BH1 at JB-1 (cable C1, pair 3)
114
6
MO-1 INTERLOCK (actuator 15). LOCAL: direct
FU1
SS1 LOCAL 1-2
107
to actuator 15
+24C1
7
MO-1 INTERLOCK. REMOTE: only with run permit
PERMIT+
K1
RUN+
SS1 REMOTE 3-4
SELECTOR OFF: terminal 15 is dead, gate cannot move
8
MO-2 INTERLOCK (actuator 15). LOCAL: direct
FU2
SS2 LOCAL 1-2
207
to actuator 15
+24C2
9
MO-2 INTERLOCK. REMOTE: only with run permit
RUN+
SS2 REMOTE 3-4
SELECTOR OFF: terminal 15 is dead, gate cannot move
10
MO-1 stop button. Open = pressed or wire broken
+24C1
106
S1 contact 21-22 at JB-1
109
DI3
11
MO-1 actuator FAULT contact
+24C1
106
actuator 21-22
110
DI5
12
MO-2 stop button. Open = pressed or wire broken
+24C2
206
S2 contact 21-22 at JB-2
209
DI4
13
MO-2 actuator FAULT contact
+24C2
206
actuator 21-22
210
DI6
14
Selectors in REMOTE
RTU+
SS1 REMOTE 7-8
DI1
SS2 REMOTE 7-8
DI2
RTU+
15
Either selector in LOCAL
RTU+
SS1 LOCAL 5-6
SS2 LOCAL 5-6
DI8
RTU+
16
Surge protectors healthy
RTU+
SPD1
SPD2
DI7
17
Heater relay. CC-30 AUX, on at 27.2 V, off at 26.6 V
CC1 AUX
K2
18
Actuator heaters, MO-1 and MO-2
from CB7
K2
FU6
111
actuator 33, 34
112
MO-2: FU7, 211, 212
NOT ON THE LADDER
U1 RT-4
RS-485
A
B
SPD-485
two, one
per gate
101
+
201
102
+
202
A to 101 and 201. B to 102 and 202.
Shields 103, 203 to ground bar, this end only.
120 ohm across A-B at the RTU. 9600 baud.
Wake contacts (dry, 0.5 s pulse)
DO1
104
and
105
31, 32
DO2
204
and
205
31, 32
0 V returns
108 and 208 to the NEG bus: input common, actuator
16. 114, 112, 212 as shown.
NOTES
1.
TB2 terminals 101 to 116 are MO-1. TB3 terminals
201 to 216 are MO-2, same last two digits. Wire
number = terminal number.
2.
At Fork Lateral FL-1 takes the 100s and FL-2 the
200s. Cane Row Road and Burden Cut have the
100s only.
3.
K1, K2, K3 are K-24 relays. Put a diode across
each coil.
4.
RT-4 terminal numbers were not in the folder.
Points are shown by function (DI1, DO1).
5.
Selector contact pairs are ours: 1-2 and 5-6 close
in LOCAL, 3-4 and 7-8 in REMOTE. Third pole is
spare.
6.
FAULT contact sense is not in the catalog. Set DI5
and DI6 to suit.
7.
RUN+ is one K1 contact feeding both selectors.
PERMIT+ is the load side of FU5. RTU+ is the load
side of FU3. +24C1 and +24C2 are the load sides
of FU1 and FU2.
8.
DO relays are taken as dry contacts good for a
relay coil.
9.
LOCAL still works with the RTU dead or removed.
LEGEND
101
panel terminal, TB2 or TB3
DI
RTU point
field cable, see E-3

--- page 4 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 4 OF 13
E-3
E-3   FIELD WIRING, MO-1 AND MO-2: PANEL TO JUNCTION BOX TO ACTUATOR
MO-1   DQ60-60/B/LSG, Modbus address 1
PANEL
JB-1  (JB-12)
bottom at EL 17.2 or higher
ACTUATOR
TB1
1
P+
1
+24 V
C2-2/0  +   95 ft
2
P-
2
0 V
C2-2/0  -
PE
PE
3
ground
#6 green
C2-6, 8 ft max
SPD-24
TB2
CABLE C1  4 pr 18 AWG shielded
101
101
41
RS-485 A
pr 1  Modbus A
102
102
42
RS-485 B
pr 1  Modbus B
103
103
43
shield
shield
104
104
31
wake
pr 2  wake
105
105
32
wake
pr 2  wake
113
113
pr 3  beacon +
114
114
pr 3  beacon -
BH1  BH-24
beacon, horn
SPD-
485
CABLE C2  4 pr 18 AWG shielded
106
106
21
FAULT
pr 1  +24C1
108
108
16
input common
pr 1  0 V
107
107
15
INTERLOCK
pr 2  interlock
109
109
pr 2  stop status
110
110
22
FAULT
pr 3  fault
111
111
33
heater +
pr 4  heater +
112
112
34
heater -
pr 4  heater -
116
116
shield
tape back
pr 3 second wire spare
115
14
ESD
S1  stop button, ES-1, 2 NC
11-12:  106 to 115  (stops the motor)
21-22:  106 to 109  (tells the RTU)
at the gate, above flood line
Not used:
11 OPEN, 12 CLOSE, 13 STOP
23 to 28, 51, 52
(all read over Modbus)
MO-2   DQ60-60/B/LSG, Modbus address 2
PANEL
JB-2  (JB-12)
bottom at EL 17.2 or higher
ACTUATOR
TB1
3
P+
1
+24 V
C2-2/0  +   112 ft
4
P-
2
0 V
C2-2/0  -
PE
PE
3
ground
#6 green
C2-6, 5 ft max
SPD-24
TB3
CABLE C1  4 pr 18 AWG shielded
201
201
41
RS-485 A
pr 1  Modbus A
202
202
42
RS-485 B
pr 1  Modbus B
203
203
43
shield
shield
204
204
31
wake
pr 2  wake
205
205
32
wake
pr 2  wake
pr 3 and pr 4  spare, coiled and labelled both ends
SPD-
485
CABLE C2  4 pr 18 AWG shielded
206
206
21
FAULT
pr 1  +24C2
208
208
16
input common
pr 1  0 V
207
207
15
INTERLOCK
pr 2  interlock
209
209
pr 2  stop status
210
210
22
FAULT
pr 3  fault
211
211
33
heater +
pr 4  heater +
212
212
34
heater -
pr 4  heater -
216
216
shield
tape back
pr 3 second wire spare
215
14
ESD
S2  stop button, ES-1, 2 NC
11-12:  206 to 215  (stops the motor)
21-22:  206 to 209  (tells the RTU)
at the gate, above flood line
Not used:
11 OPEN, 12 CLOSE, 13 STOP
23 to 28, 51, 52
(all read over Modbus)
Cable entries at the actuator: #6 tail and ground in one M32, C1 tail and C2 tail in the two M25, plug the other M32. All IP68, 26 ft for 96 h. Tails from JB to actuator are the same 4 pr cable. 43: confirm it is isolated from terminal 3, otherwise tape the shield back there too.

--- page 5 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 5 OF 13
E-4
E-4   PANEL LAYOUT, POWER WIRE LIST AND CABLE SCHEDULE
BACK PANEL, ENC-3024 (30 H x 24 W x 12 D). Arrangement only, shop to fit
U1
RT-4 RTU + radio
CC1
CC-30
LVD1
LVD-100
TX1
volts
CB1
20 A
CB2
40 A
CB6
10 A
CB7
10 A
CB3
125 A
CB4
100 A
CB5
100 A
SPD1
SPD2
FU1
FU2
FU3
FU4
FU5
FU6
FU7
K1
K2
K3
SPD-485
two
NEG bus
ground bond
TB2   101 to 116
MO-1 control
TB3   201 to 216
MO-2 control
TB1   power blocks, 2/0 to #6
1 MO-1 +     2 MO-1 -     3 MO-2 +     4 MO-2 -
PE bar
Cable entry bottom only. Power left, control right. BV-1 breather in the bottom.
30 in
24 in
DOOR AND POLE
1.
On the door: SS1 (MO-1) and SS2 (MO-2), LOR-3, padlockable in OFF. Label with the gate number.
2.
Enclosure and battery cabinet on the pole, bottoms 30 in above ground or higher (EL 21.4 here). F1 and F2 go
in the battery cabinet within 12 in of the battery posts.
3.
At Fork Lateral the 30 in matters: the ground there is below the 100-year stage.
4.
Label inside the door: one gate at a time in LOCAL.
POWER WIRE LIST, MAIN OUTFALL
From
To
Wire
Note
PV1, PV2 +/- (paralleled)
CB1 line
#10, outdoor PV
36 V class, about 45 V open circuit
CB1 load
CC1 PV in, SPD1
#10
CC1 battery out
CB2 to +24 V bus / NEG bus
#8
B1-B2 string +
F1 to CB3 line
C2-1/0
link B1-B2 with 1/0
B3-B4 string +
F2 to CB3 line
C2-1/0
same length as string A
String A -, string B -
CB3 line, negative pole
C2-1/0
CB3 load
+24 V bus / NEG bus
1/0
+24 V bus
LVD1 to motor bus
#2
Motor bus, NEG bus
CB4 to TB1-1, TB1-2
#2
MO-1
Motor bus, NEG bus
CB5 to TB1-3, TB1-4
#2
MO-2
+24 V bus, NEG bus
CB6 to FU1 to FU5, 0 V terminals
#14
fused down to 3 A for field wires
+24 V bus, NEG bus
CB7 to K2 to FU6, FU7
#14
2 A
+24 V bus, NEG bus
SPD2
#8, short
under 12 in
NEG bus
PE bar to ground rod
#6
the only negative-to-ground bond
CABLE SCHEDULE, ALL SITES (control cables run in their own conduit)
Gate
Route, one way
Power
C1
C2
#6 tail, max
JB bottom, EL or higher
Margin over 20.4 V at start
FL-1
38 ft
C2-2 + #6 ground
4 pr 18
4 pr 18
5 ft
19.3
0.82 V
FL-2
52 ft
C2-2 + #6 ground
4 pr 18
4 pr 18
5 ft
19.3
0.39 V
CR-1
26 ft
C2-2 + #6 ground
4 pr 18
4 pr 18
5 ft
21.5
1.18 V
BC-1
64 ft
C2-2/0 + #6 ground
4 pr 18
4 pr 18
5 ft
20.6
1.00 V
MO-1
95 ft
C2-2/0 + #6 ground
4 pr 18
4 pr 18
8 ft
17.2
0.30 V
MO-2
112 ft
C2-2/0 + #6 ground
4 pr 18
4 pr 18
5 ft
17.2
0.28 V
FOR THE SHOP
1.
Build all four panels on this layout. Cane Row Road and Burden Cut leave out CB5, SS2, FU2, FU7, TB3, TB1-3 and 4, and one SPD-485.
2.
Motor breakers are 100 A so the 78 A start does not trip them. The actuator has its own torque cut-off. The #6 tail carries the 15 minute motor duty.
3.
Torque all power lugs and record it. A 3 milliohm bad joint costs 0.23 V, nearly all the margin at MO-2.
4.
Do not swap the 2/0 for 1/0 at Main Outfall. It comes up 0.1 to 0.2 V short at 20% charge.
5.
Bench test before shipping: each stop button, each selector position, K1 dropped in mid-run, RTU unplugged in LOCAL.

--- page 6 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 6 OF 13
C-1
C-1   HOW IT BEHAVES: MOVES AND INTERLOCKS
A MOVE FROM THE OFFICE, STEP BY STEP (MO-1 times shown)
1  Ask
Operator picks a gate and OPEN,
CLOSE or a position, then confirms.
2  Check
RTU runs the checks in Table A. Any
NO: refuse, say which.
3  Wake
0.5 s pulse on 31-32. Wait for
Modbus, 15 s at most.
4  Warn
Beacon and horn for 30 s. Wake
again at 25 s.
5  Permit
K1 in. Interlock closes. Send the
Modbus command.
6  Watch
Read once a second. Pulse wake
every 45 s so it cannot doze. Beacon
stays on.
7  Arrive
Actuator stops on position. K1 out.
Beacon off.
8  Report
Read position after 3 s, send it with a
time stamp. Sleeps 60 s later.
TIMING
Wake pulse
Actuator awake
Beacon, horn
K1 run permit
Motor
0 s
6 s
36 s
12 min 38 s
asleep
TABLE A.  ALL MUST BE TRUE TO START FROM THE OFFICE
Check
How the RTU knows
Selector in REMOTE
DI1 / DI2
No selector at the site in LOCAL
DI8
Stop button not pressed
DI3 / DI4 on
Actuator awake, no fault
Modbus, DI5 / DI6
The other gate is stopped
Modbus, own record
Motor has run 15 min or less in the
last 75, this move counted
RTU run timer. A storm close can override, with a
second confirm
Office link up
Heard from the office in the last 30 s
TABLE B.  THREE SELECTOR POSITIONS
Position
What it does
REMOTE
Office moves the gate. Buttons on the actuator are dead until the RTU pulls K1
in.
OFF
Interlock open. Nothing moves the gate but the handwheel. Padlock here for
work. Position can still be read.
LOCAL
Person at the gate uses the controls on the actuator. Office is locked out. No
RTU needed. Stop button still works. One gate at a time.
TABLE C.  PUBLIC SITES (Cane Row Road, Burden Cut), also used everywhere
1.
30 s of beacon and horn before every remote move, and all through it.
2.
Stop button within reach of the gate. Pressed means stopped until someone goes there and
pulls it out.
3.
No self-starting moves. Nothing closes on level, clock or forecast without the office.
4.
The torque limit protects the gate, not people. At the lowest setting a closing disc still pushes
about 4,600 lb.
TABLE D.  WHAT STOPS A MOVE, AND WHAT HAPPENS NEXT
What happens
Gate
RTU
Office sees
Battery or motor power lost
Stops and holds. The worm drive cannot
run back.
Keeps its last reading. No restart when power returns.
No answer from actuator. Last position, marked
old
Office link lost more than 30 s in a
move
Stops and holds (K1 out)
Does not finish the move and does not start another
Link alarm. New command needed
RTU fails or loses power
Stops and holds (K1 out)
-
Link alarm. Use LOCAL at the site
Stop button pressed
Stops at once, wired straight to the
actuator
Cancels the move
STOP PRESSED. Site visit to release
Selector moved out of REMOTE
Stops
Cancels the move
Which selector
Torque trip, opening
Stops
No automatic retry. Office may retry after 5 min, three tries at
most. Then send a crew: grease and rock the stem (OM-540 5.1)
TORQUE TRIP OPENING and position
Torque trip, closing
Stops
Opens 12 in, waits 60 s for the flow to clear it, closes again
(OM-540 5.3). Once at MO-1, twice at the others. Then holds
where it is
TORQUE TRIP CLOSING and position
Torque trip, closing, last 1/2 in
Stops
No retry. Counts as closed
CLOSED ON TORQUE. Check the seal
Takes longer than the time-out
Stops (K1 out)
Cancels the move
STROKE TIME-OUT
No Modbus for 5 s in a move
Stops (K1 out)
Cancels the move
ACTUATOR NOT ANSWERING
STOP from the office
Stops (Modbus stop, then K1 out)
Cancels the move
Stopped at position
STORM CLOSE, ONE BUTTON PER SITE
1.
Closes the gates at a site one after the other. Main Outfall: MO-1 first (12 min), then MO-2 (8 min), 22 minutes with warnings. All four sites can run at the same time, so all six gates are shut in
about 22 minutes against the hour in the storm plan.
2.
If one gate trips or times out the RTU goes on to the next and reports both.
3.
Do not move a gate above its rated head: 5.0 ft at MO-1, 5.5 at Fork Lateral, 6.0 at the others. There is no level sensor, so this is an operating rule. AI2 to AI4 are free if the District adds levels
later.

--- page 7 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 7 OF 13
C-2
C-2   HOW IT BEHAVES: ALARMS, POINTS AND SET VALUES
ALARMS TO THE OFFICE
No.
Alarm
When
Urgent?
What to do
1
TORQUE TRIP OPENING
Open limit reached
Yes
Table D. Do not raise the limit
2
TORQUE TRIP CLOSING
Close limit reached, after the retries
Yes
Something is under the gate. Go and look
3
STROKE TIME-OUT
Move runs past the time in the table below
Yes
Read position, go and look
4
ACTUATOR NOT ANSWERING
No Modbus 15 s after a wake, twice
Yes
Use LOCAL or the handwheel
5
ACTUATOR FAULT
FAULT contact or status, while awake
Yes
Read fault over Modbus
6
GATE MOVED BY ITSELF
Position changed over 1/2 in with no command
Yes
Someone used the handwheel, or tampering
7
STOP PRESSED
DI3 / DI4 off
Yes
Gate will not move until it is released at the site
8
NOT IN REMOTE
DI1 / DI2 off over 15 min
No
Someone left the selector
9
SITE LINK LOST
Office has not heard from the site in 15 min
Yes
Gates are holding. Send someone before a storm
10
BATTERY LOW
Under 24.4 V for 10 min, no motor running
No
About half charge. Check the array
11
BATTERY VERY LOW
Under 23.8 V for 10 min, no motor running
Yes
About 20%. Motors cut off at 22.0 V, RTU goes on
12
NOT CHARGING
Has not reached 27.2 V in 4 days
No
Dirt, shade, breaker, or just weather
13
SURGE PROTECTOR
DI7 off
No
Change the cartridge
14
MOTOR COOLING
Start refused, 15 min of run used up
No
Wait, or confirm storm close
RTU POINTS, MAIN OUTFALL (all 8 DI and 4 DO used)
Point
Signal
Point
Signal
DI1
MO-1 selector in REMOTE
DO1
Wake MO-1 (0.5 s)
DI2
MO-2 selector in REMOTE
DO2
Wake MO-2 (0.5 s)
DI3
MO-1 stop button healthy
DO3
Beacon and horn, K3
DI4
MO-2 stop button healthy
DO4
Run permit, K1. Drops out if the RTU stops
DI5
MO-1 FAULT
AI1
Battery volts
DI6
MO-2 FAULT
AI2 to AI4
Free
DI7
Surge protectors healthy
RS-485
MO-1 = 1, MO-2 = 2
DI8
A selector is in LOCAL
Radio
To the office on Bluebonnet
READ FROM EACH ACTUATOR OVER MODBUS
1.
Position, inches open, 0.0 at first seal touch. Show the office tenths of an inch. Letter 1.3 asks for half an inch.
2.
Torque, opened, closed, torque trip, fault, local control in use.
3.
Position is read after every move and once an hour. Asleep, the actuator does not answer. That is normal and is not an alarm. The
office sees the last reading with its time.
4.
If someone cranks a gate by hand the office finds out within the hour.
SET VALUES (field sheets with blanks for as-left are in the workbook, tabs "Set FL-1" to "Set MO-2")
Gate
Open limit, lb-ft
Close limit, lb-ft
Open stop
Closed stop
Squeeze past first touch
Turns, touch to open
Stroke
RTU time-out
Rated head
FL-1
48
24
POSITION
POSITION (change from TORQUE)
1/8 in = 0.5 turns
144
2.4 min
3.0 min
5.5 ft
FL-2
48
24
POSITION
POSITION (change from TORQUE)
1/8 in = 0.5 turns
144
2.4 min
3.0 min
5.5 ft
CR-1
54
24
POSITION
POSITION (change from TORQUE)
3/16 in = 1.5 turns
384
6.4 min
7.5 min
6 ft
BC-1
54
24
POSITION
POSITION (change from TORQUE)
3/16 in = 1.5 turns
384
6.4 min
7.5 min
6 ft
MO-1
55
24
POSITION
POSITION (change from TORQUE)
3/16 in = 2.25 turns
720
12.0 min
14.0 min
5 ft
MO-2
55
24
POSITION
POSITION (change from TORQUE)
3/16 in = 1.5 turns
480
8.0 min
9.5 min
6 ft
WHY THESE
1.
Opening limits: the highest torque a dry stem can need after a summer shut, at full rated head, plus the 6 lb-ft trip error.
2.
Closing limits: 24 lb-ft is the lowest this actuator can be set. It is still enough to close at full head, with the trip error against us.
3.
Closed on position, not torque: at 24 lb-ft the disc would go on pushing with 2,900 to 5,600 lb after it seats. The manual says that lifts the
frame and spoils the seal.
4.
Fork Lateral squeezes 1/8 in, not 3/16, because those two move at 15 in/min and need a little more room to stop.
EXERCISE THEM
1.
These gates sit shut from late May until the first storm. The three that had sat took 1.5 to 1.6 times their running torque to start.
2.
From June to November, once a month, open each gate 6 in and close it, with the operator watching torque. It costs about 1 Ah a
gate.
3.
If first-pull torque creeps up month by month, the stem wants grease.
4.
Full stroke twice a year, as the manual says.

--- page 8 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: 1/2 in = 1 ft (stack schematic)
STATUS
REV A
Issued for check
SHEET 8 OF 13
M-1
M-1   MOUNTING, FL-1 AND FL-2: DIRECT ON THE STEM, NO GEARBOX
usual winter water,
canal side, EL 14 to 16
100-year stage EL 18.1
+1 ft, EL 19.1
nothing unsealed below this
DISC, closed
full open
DQ60
base A
36 in opening
6
L = 43 in, pin to nut
Flange EL 18.16
Sill EL 11.08
JB-12
stop
beacon, horn
bottom EL 19.3 or higher
1
2
3
4
5
6
WHAT CHANGES (same on both gates)
1.
DQ60-60/A/LSG replaces the 24 in handwheel and ball-thrust lift nut. Base A takes the thrust and the stem passes up through the
actuator.
2.
MA-F10 kit bolts the actuator to the yoke. No welding.
3.
New SC-36 stem cover on top of the actuator.
4.
Handwheel on the actuator, 18 in, geared 3:1. The old 24 in wheels are scrap (sun-cracked).
5.
Junction box, stop button and (one per site) beacon on a clamped 304 stand, above the red line.
6.
Existing 1-1/2-4 stem stays. Clean and grease. FL-2 did not get greased in October.
CHECK BEFORE THE DRIVE NUTS ARE CUT
1.
HAND. Counterclockwise opens, the stem does not turn and rises, so the thread must be left hand. Photo of the stem, please.
2.
REACH. With the gate closed, measure from yoke flange to top of stem. It must come out past the top of the base A nut.
3.
HEIGHT. The base A nut sits higher than the old one, so the free stem gets longer. It may grow from 43 to 52 in before C561 is in
question.
4.
If the stem is short, fit RS-175-540 with 1-3/4-4 nuts. Torque would be 78% of max setting, still inside 80%.
WHY DIRECT, AND WHY NOT A GEARBOX HERE
1.
Direct, a stalled motor puts 9,150 lb on the stem. The yoke is good for 15,000 and the base A for 14,000.
2.
Through a 2:1 gearbox the same stall would be about 16,500 lb. That is over the yoke and over the stem. So Fork Lateral needs base A,
not B.
FL-1 and FL-2
Value
Highest torque needed / max setting
40.8 / 60 lb-ft (68%)
C561 stem force / buckling load
11,437 / 16,792 lb
KL/r
140 (200 max)
Full stroke
2.4 min
By hand
432 turns, 20 lb pull to start, about 15 min
Flange against 100-year + 1 ft
0.94 ft too low, so IP68 (option S)
DETAIL A.  BASE A ON THE YOKE (section, not to scale)
DQ60
yoke, not cut, not welded
MA-F10, F10 bolts
base A: bronze drive nut,
1-1/2-4 Acme, left hand, takes thrust
stem end must be above
the nut, gate closed (REACH)
SC-36 cover
18 in handwheel, 3:1
declutches by itself
HEIGHT: nut no more than 9 in above the old one

--- page 9 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: 1/2 in = 1 ft (stack schematic)
STATUS
REV A
Issued for check
SHEET 9 OF 13
M-2
M-2   MOUNTING, CR-1 AND BC-1: ON THE EXISTING 2:1 GEARBOX, WITH A NEW STEM
usual winter water,
canal side, EL 15 to 17
100-year stage EL 20.3
+1 ft, EL 21.3
nothing unsealed below this
DISC, closed
full open
BG-2
DQ60
48 in opening
6
L = 55 in, pin to nut
CR-1 flange EL 21.38
CR-1 sill EL 12.30
JB-12
stop
beacon, horn
1
2
3
4
5
6
WHAT CHANGES (both gates)
1.
DQ60-60/B/LSG on the gearbox input, where the crank was, with an MA-BG kit. The crank comes off for good.
2.
NEW STEM: RS-175-540, 1-3/4-4 Acme, 304, L = 55 in, with its own bronze nut and stem block.
3.
BG-2 gearbox stays. It takes the thrust.
4.
New SC-48 stem cover.
5.
Junction box, stop button, beacon and horn on a clamped stand beside the gate. Fishing line, rope and the stray padlock come off.
6.
New stem block with the stem, same pin height.
WHY A NEW STEM
1.
C561 wants the stem to stand 1.25 times what the motor can push when it stalls. On the old 1-1/2 in stem that is 20,587 lb and the stem
buckles at 10,264. With the 1-3/4 in stem it is 18,337 against 21,515.
2.
A stem guide cannot do it instead. Full open, the stem block comes within 3 in of the lift nut and the guide is 3 in thick.
3.
A 2 in stem would be stronger but needs 52 lb-ft, over the 48 allowed.
4.
BC-1 stem is bent as well. Torque humps between 26 and 38 in of opening, with or without grease, and the cover walks in a circle.
OM-540 7.3 says replace, do not straighten.
HOW (OM-540 7.2, two people, one day a gate, nothing under water)
1.
Raise the disc fully and block it on both side rails. District must schedule the day: the gate stands open.
2.
Take off the gearbox, pull the pin, run the old stem out through the yoke, fit the new stem, nut and block. Check runout: 1/16 in per foot
at most.
3.
Refit the gearbox, grease, and run by hand full travel BEFORE the actuator goes on. At BC-1 the hump must be gone. If not, the guides
are out of line: stop and call.
CR-1 and BC-1
Value
Highest torque needed / max setting
46.3 / 60 lb-ft (77%)
Full stroke
6.4 min
By hand
1,152 turns, 23 lb pull to start, about 40 min
Flange against 100-year + 1 ft
CR-1 clears by 0.08 ft, BC-1 by 0.11 ft. IP68 anyway
BC-1 elevations
Sill 11.43, flange 20.51, 100-year 19.4. Otherwise as drawn
DETAIL B.  GEARBOX AND ACTUATOR FROM ABOVE (not to scale)
BG-2
DQ60-60/B
new 1-3/4 stem and nut
existing BG-2
MA-BG adapter and coupling
handwheel, clear of
the handrail
96 lb overhang: no
extra load on the stem

--- page 10 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: 3/8 in = 1 ft (stack schematic)
STATUS
REV A
Issued for check
SHEET 10 OF 13
M-3
M-3   MOUNTING, MO-1: ON THE EXISTING 3:1 GEARBOX, BELOW FLOOD LEVEL
usual winter water,
canal side, EL 7.5 to 9
100-year stage EL 16.0
+1 ft, EL 17.0
nothing unsealed below this
DISC, closed
full open
BG-3
DQ60
60 in opening
6
L = 67 in, pin to nut
Flange EL 13.59
Sill EL 2.51
JB-12
stop
beacon, horn
bottom EL 17.2 or higher
#6 tail, 8 ft max
2.41 ft
Sept 2024 crest EL 13.29
1
2
3
4
5
WHAT CHANGES
1.
DQ60-60/B/LSG on the gearbox input with an MA-BG kit. Crank comes off for good.
2.
BG-3 gearbox stays. It takes the thrust.
3.
New SC-60 stem cover.
4.
Junction box, stop button, beacon and horn on a clamped mast, so their bottoms are above EL 17.0. That is about 3-1/2 ft above the
yoke.
5.
Existing 2-1/4-4 stem stays. Clean and grease.
12 MINUTES, NOT 10
1.
Through the 3:1 box: 720 turns at 60 rpm, 12.0 min, and 47.3 lb-ft on a dry stem, 79% of max setting. The rule is 80%.
2.
Through a 2:1 box: 8 min, but 71 lb-ft on a dry stem. The actuator stops at 60. It would open a greased gate and might not open a dry
one in September.
3.
The next actuator up (DQ120) can put 228 lb-ft into a gearbox good for 110, and direct on the stem it needs 128 against 96 allowed. No
model in the catalog does this gate in 10 min.
4.
What two minutes cost: in September 2024 the bayou rose 0.54 ft an hour at its fastest, so under 1/4 in.
UNDER WATER IN A BIG FLOOD
1.
In a 100-year flood the actuator is 2.4 ft under. Option S is good for 26 ft and 96 hours and can run submerged. In a flood shaped like
September 2024 it would be under for about 42 hours.
2.
Every gland and plug must match that rating. The gearbox is grease-filled: change the grease after any flooding.
3.
With the platform under water nobody can reach the handwheel. Close before the bayou gets to EL 13.
MO-1
Value
C561 stem force / buckling load
22,567 / 46,444 lb
Stall thrust / yoke rating
18,054 / 24,000 lb
By hand
2,160 turns, 23 lb pull to start, about 1 h 15 min. Two people taking turns
Motor duty
One full stroke, then cool for an hour
DETAIL C.  GEARBOX AND ACTUATOR FROM ABOVE, AND CLAMPED MAST (not to scale)
BG-3
DQ60-60/B
existing 2-1/4 stem
existing BG-3
MA-BG adapter and coupling
yoke leg
304 mast
to JB-1
plate clamps,
no holes,
no weld

--- page 11 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: 3/8 in = 1 ft (stack schematic)
STATUS
REV A
Issued for check
SHEET 11 OF 13
M-4
M-4   MOUNTING, MO-2: DEEP-SET GATE, EXISTING 2:1 GEARBOX, NEW STEM GUIDE
usual winter water,
canal side, EL 7.5 to 9
100-year stage EL 16.0
+1 ft, EL 17.0
nothing unsealed below this
DISC, closed
full open
BG-2
DQ60
SG-2, center EL 12.77
60 in opening
6
67 in, pin to guide
41 in
L = 108 in
1-1/2 in clear, full open
Flange EL 16.19
Sill EL 1.69
JB-12
stop
bottom EL 17.2 or higher
1
2
3
4
5
WHAT CHANGES
1.
DQ60-60/B/LSG on the gearbox input with an MA-BG kit. Crank comes off for good.
2.
BG-2 gearbox stays.
3.
NEW STEM GUIDE: one SG-2, centerline 67 in above the stem pin with the gate closed. That is 41 in below the yoke flange.
4.
New SC-60 stem cover.
5.
Junction box and stop button on a clamped stand. The beacon at MO-1 serves both gates.
WHERE THE GUIDE GOES, AND WHY THERE
1.
Not at mid-span. With the gate full open the stem block comes up to 64 in above the closed pin. A guide any lower than 67 in center gets
hit.
2.
It may go higher, up to 86 in above the pin, and still pass. Aim for 67 to 70 in.
3.
It leaves 67 in of free stem below and 41 in above.
4.
Split body, so it goes round the stem in place. Bolt it to the frame rails from a ladder on the platform. It is about 3-3/4 ft above the usual
winter water. If wall anchors are needed instead, new holes, not the old stubs. Grind the two sheared stubs flush if they foul it.
5.
Line it up with the gate near closed, then run full travel by hand and look for rubbing before the motor goes on.
AS IT STANDS TODAY
1.
No guide, so 108 in of free stem. KL/r is 250. Both C561 and our own standard stop at 200.
2.
Until the guide is in, close this gate gently by hand and do not lean on the crank at the bottom.
3.
DO NOT RUN THE MOTOR ON THIS GATE WITHOUT THE GUIDE.
MO-2
Value
Highest torque needed / max setting
47.2 / 60 lb-ft (79%)
C561 stem force / buckling load, with guide
16,529 / 27,068 lb
Same, without guide
16,529 / 10,418 lb. Fails
Full stroke
8.0 min
By hand
1,440 turns, 23 lb pull to start, about 50 min
Flange against 100-year + 1 ft
0.81 ft too low, so IP68 (option S)
DETAIL D.  SG-2 GUIDE FROM ABOVE (not to scale)
frame rail
bolts to rail
or clamp
split bronze bushing, change it at 1/8 in wear
split line: fits with
the stem in place

--- page 12 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 12 OF 13
B-1
B-1   PARTS LIST, ALL SITES (1 of 2): ACTUATORS, GATE PARTS, POWER
Item
Part no.
Description
FL
CR
BC
MO
Spare
Total
Unit
Source, lead
Note
1
DQ60-60 / A / LSG
Halvorsen actuator, 60 lb-ft, 60 rpm, thrust base A, low power, submersible, geared
handwheel. Drive nut bored and threaded 1-1/2-4 Acme, LEFT HAND (see note)
2
2
ea
Halvorsen, 7-9 wk
Fork Lateral. Order now. Hold only the drive-nut thread until Tammy confirms left hand
from a photo of the stem (OM-540 5.1 says counterclockwise opens, which makes it left
hand) and the stem reaches the nut (M-1).
2
DQ60-60 / B / LSG
Same actuator, torque base B
1
1
2
1
5
ea
Halvorsen, 7-9 wk
The fifth is the shelf spare.
3
DQ60 base A, loose
Thrust base for DQ60 with drive nut, thread same as item 1
1
1
ea
Halvorsen, 7-9 wk
Goes on the shelf with the spare. Four screws to swap, so the spare fits all six gates.
4
MA-F10
Adapter kit, DQ to 540 yoke, direct
2
2
ea
Our stock
5
MA-BG
Adapter kit, DQ to BG-2 / BG-3 input
1
1
2
4
ea
Our stock
Existing gearboxes stay.
6
RS-175-540
Replacement stem 1-3/4-4 Acme, 304, cut to suit, with bronze nut and stem block
1
1
2
ea
Our shop, 3 wk
L = 55 in, travel 48 in. Thread hand to match the existing stem.
7
SG-2
Split stem guide, bronze bushed, for 2 in stem
1
1
ea
Our stock
MO-2. Centerline 67 in above pin, gate closed (M-4).
8
SC-36
Clear vented stem cover, 36 in travel
2
2
ea
Our stock
Mounts on top of the actuator.
9
SC-48
Clear vented stem cover, 48 in travel
1
1
2
ea
Our stock
For the larger stem.
10
SC-60
Clear vented stem cover, 60 in travel
2
2
ea
Our stock
New covers keep dust and wasps off the thread.
11
PV-200
200 W mono module, 36 V class
2
2
2
2
8
ea
MR list
Two in parallel.
12
B-100
12 V 100 Ah AGM, group 31
4
4
4
4
16
ea
MR list
Two series strings in parallel.
13
District standard
Pole and four-battery cabinet
1
1
1
1
4
set
District standard
Confirm with Svetlana who supplies them. Cabinet bottom 30 in above ground or higher.
14
CC-30
MPPT charge controller with AUX output
1
1
1
1
4
ea
MR list
15
RT-4
RTU + radio, 24 VDC
1
1
1
1
4
ea
MR list
16
ENC-3024
NEMA 4X stainless enclosure, 30 x 24 x 12, lockable
1
1
1
1
4
ea
MR list
17
BV-1
Breather / drain
1
1
1
1
4
ea
MR list
One per enclosure.
18
FU-T, 125 A
Class T fuse and holder, 125 A
2
2
2
2
8
ea
MR list
F1, F2. One per battery string, at the battery.
19
CB-DC, 125 A
DC breaker, 2 pole, 125 A
1
1
1
1
4
ea
MR list
CB3 battery main.
20
CB-DC, 100 A
DC breaker, 2 pole, 100 A
2
1
1
2
6
ea
MR list
CB4, CB5. One per actuator.
21
CB-DC, 40 A
DC breaker, 2 pole, 40 A
1
1
1
1
4
ea
MR list
CB2 charge controller to battery.
22
CB-DC, 20 A
DC breaker, 2 pole, 20 A
1
1
1
1
4
ea
MR list
CB1 array.
23
CB-DC, 10 A
DC breaker, 2 pole, 10 A
2
2
2
2
8
ea
MR list
CB6 control, CB7 heaters.
24
LVD-100
Low-voltage disconnect, 100 A
1
1
1
1
4
ea
MR list
Actuator bus only. RTU stays on.
25
SPD-24
DC surge protector, 24 V, status contact
4
3
3
4
14
ea
MR list
Array, battery bus, and one in each JB-12. Confirm it suits about 45 V open circuit on the
array.
26
SPD-485
Surge protector, RS-485 pair
4
2
2
4
12
ea
MR list
Both ends of each run.
Shaded = order first. Quantities are per site, two gates at FL and MO. FL = Fork Lateral, CR = Cane Row Road, BC = Burden Cut, MO = Main Outfall. MR list = Minh's parts list of 11/24.

--- page 13 of 13 ---
COMITE GATE & FLUME WORKS
Baton Rouge, Louisiana
Original job 11-0238. District project FF4-26-07
FOUNTAIN FORK GRAVITY DRAINAGE DISTRICT NO. 4
Motorizing six Model 540 gates
Elevations in feet, NAVD88
DRAWN
CHECKED
DATE
December 12, 2026
SCALE: NONE
STATUS
REV A
Issued for check
SHEET 13 OF 13
B-2
B-2   PARTS LIST, ALL SITES (2 of 2): CONTROLS, CABLE, SUNDRIES
Item
Part no.
Description
FL
CR
BC
MO
Spare
Total
Unit
Source, lead
Note
27
K-24
Interposing relay, 24 VDC, 10 A
3
3
3
3
12
ea
MR list
K1 run permit, K2 heaters, K3 beacon.
28
LOR-3
Padlockable LOCAL-OFF-REMOTE selector, 3 pole
2
1
1
2
6

… (the rest is in the original file)
```

## FF4-26-07\_memo.pdf

[Open the file](output/FF4-26-07_memo.pdf) · PDF, 156 KB

```
--- page 1 of 4 ---
FF4-26-07 gate motorization
Page 1
COMITE GATE & FLUME WORKS
Memo
To
Karen Little
From
____________________
Date
December 12, 2026
About
Motorizing the six Model 540 gates. Fountain Fork GDD No. 4, project FF4-26-07 (our original job 11-0238)
All six gates can be run from the office with one actuator model, one power kit and one spare that fits anywhere.
Every item in Ms. Morales's letter of November 19 is met except one. MO-1 takes 12 minutes for a full stroke,
not 10. We ask the District to accept that in writing.
Three gates need work on the stem before a motor goes on. CR-1 and BC-1 need new, larger stems, and the
BC-1 stem is bent. MO-2 has lost its stem guide. None of it is under water and none of it needs welding.
1. What we need from the District
Decision or action
What we recommend
1
Deviation from item 1.1 for MO-1: 12 minutes full
stroke instead of 10.
Grant it. Suggested wording: "Item 1.1, gate MO-1 only: a full stroke of 12
minutes, plus or minus half a minute, is accepted at maximum operating
differential." Reasons in section 4.
2
If the radio link drops while a gate is moving,
should it stop or finish?
Item 1.2 says it stays where it is, so we stop it after 30 seconds. On a
storm night that can leave a gate part closed until the link returns or
someone goes out. If you would rather a close already under way
finishes, tell us. It is a setting.
3
Who makes sure nobody is at Cane Row Road
or Burden Cut before a move?
We provide a horn and beacon, stop buttons and signs. The office still
cannot see the gate. We suggest a camera at those two sites, or a rule
that someone is there for routine moves. Neither is in this design.
4
One day each at CR-1 and BC-1 with the gate
raised and blocked open.
Pick two dates in February or March. The canal is open to flow through
that gate all day.
5
Levee board approval at Main Outfall for conduit,
ground rod and a short mast.
Start now. The pole location is already agreed.
6
Standard poles and battery cabinets: who
supplies them? And what is the office end of the
radio?
Svetlana to tell Minh. The office computer is not part of this design.
2. What we are doing at each gate
Gate
How the actuator mounts
Stem and other work
Full stroke
By hand, one
person
FL-1, FL-2
Straight on the stem. The handwheel
and lift nut come off.
Stem stays, cleaned and greased.
2.4 min
About 15 min
CR-1
On the existing 2:1 gearbox, where
the crank is.
New 1-3/4 in stem, nut and block.
6.4 min
About 40 min
BC-1
Same as CR-1.
New 1-3/4 in stem, nut and block. Old
one is bent.
6.4 min
About 40 min
MO-1
On the existing 3:1 gearbox.
Stem stays.
12.0 min
About 1 h 15 min
MO-2
On the existing 2:1 gearbox.
New stem guide, 67 in above the stem
pin with the gate closed.
8.0 min
About 50 min
Every actuator is a Halvorsen DQ60-60 with low-power electronics, submersible housing and a geared
handwheel. Fork Lateral uses the base that takes thrust (A). The others use the torque base (B). The spare
comes with both. The base changes in the field with four screws.

--- page 2 of 4 ---
FF4-26-07 gate motorization
Page 2
3. The letter, item by item
Item
Result
How
1.1 Full stroke in 10 min
Met at five. MO-1 is 2 min
over.
2.4 to 8.0 min at the other five, at maximum differential.
1.2 Stays put; by hand
Met
The worm drive holds with the power dead. The handwheel takes 20
to 23 lb on the first pull at maximum differential. It is geared, so it is
slow: 2,160 turns at MO-1. At Cane Row Road and Burden Cut it
has a District padlock, so crews need the key.
1.3 Position to 1/2 in
Met
Shown to a tenth of an inch. Read after every move and once an
hour. In between, the actuator sleeps and the office sees the last
reading with its time.
2.1 Solar and battery only
Met
Two 200 W modules and four batteries at every site.
2.2 120 hours, two cycles
Met
Uses 50 to 70 Ah of 136 usable, cold. Main Outfall is the highest.
2.3 Full again in 10 days
Met
December is the worst month. 2.4 days at Cane Row Road, 5.7 at
Burden Cut under the oaks, 6.6 at Main Outfall.
2.4 Standard pole, cabinet
Met
At the limit of both: two modules, four batteries.
3.1 Still meets C561
Met, with the stem work
C561 wants the stem to stand 1.25 times the thrust of a stalled
motor. See section 5.
3.2 No underwater work or
welding
Met
Stem change with the disc raised, about a day each. Clamped or
bolted brackets.
3.3 Flood
Met by submersible rating
Four operators are below the 100-year stage plus 1 ft. All actuators
are rated for 26 ft and 96 hours. Boxes, buttons and panels go
above the line.
4.1 One actuator, one kit
Met
Cable sizes differ with distance. Everything else is the same.
4.2 People, children
Addressed
Horn and beacon for 30 s before and all through each move. Stop
button at each gate. Covered stems, geared handwheels, no
self-starting moves. See item 3 in section 1.
4. Why MO-1 takes 12 minutes
MO-1 is the heaviest gate. After a summer shut, with a dry stem and full differential, it needs 47 lb-ft from the
actuator through the existing 3:1 gearbox. The maker allows 48. At 60 rpm, the fastest they sell, that gearbox
takes 720 turns, or 12 minutes.
A 2:1 gearbox would do it in 8 minutes but would need 71 lb-ft. This actuator stops at 60. It would work on a
greased stem and might not open a dry one in September. The next size up can break the gearbox if it stalls, and
without a gearbox it is also short of torque. We checked every model in the catalog against every gearbox and
stem we can fit. None moves MO-1 in 10 minutes.
The cost is small. Your storm plan has all six gates shut within the hour. Main Outfall would take about 22 minutes
for both gates, one after the other, and the other sites run at the same time. In the September 2024 storm the
bayou rose 0.54 ft an hour at its fastest, so two more minutes is under a quarter inch of water.

--- page 3 of 4 ---
FF4-26-07 gate motorization
Page 3
5. What the October tests told us
Left: a straight stem and a bent one. Right: the 2011 elevations, moved to the current datum with the November survey.
The gates are stiffer than when new. Disc friction is 30 to 45% above our design value for new gates. The three
that had truly sat since May to July took 1.5 to 1.6 times their running torque to start. The other three had been run
the day before. We sized every actuator for a dry stem after a summer shut. Grease is still due every six months.
BC-1 has a bent stem. It goes stiff between 26 and 38 inches of opening, greased or not. The manual says to
replace it, not straighten it.
CR-1 and BC-1 need larger stems. If the motor stalled, the present 1-1/2 in stems would have to stand 20,587 lb
under C561 and buckle at about 10,264. The 1-3/4 in stem must stand 18,337 and buckles at 21,515. A guide will
not do instead: there is no room for one when the gate is open.
MO-2 is running without its stem guide today. That leaves 108 inches of unsupported stem, past the C561
slenderness limit even for a hand crank. Two sheared bolts on the wall suggest one was there. Until the new one
is in, close MO-2 gently and do not force the crank at the bottom.
Elevations. The 2011 drawings use an older datum. At Fork Lateral and MO-2 the raw numbers look clear of the
flood and are not. In a 100-year flood the MO-1 actuator is 2.4 ft under. In a flood shaped like 2024 it would be
under for about 42 hours, against a 96 hour rating.
6. How it will run
The operator picks a gate and confirms. The site wakes the actuator, sounds the horn for 30 seconds, then moves
it. One gate moves at a time at each site. There is one storm button per site that closes its gates in turn. Nothing
moves by itself.
If a gate meets something while closing, it opens a foot, lets the flow clear it and tries again: once at MO-1, twice
at the others. Then it holds and calls for help. A stop button pressed at the site blocks the office until someone
goes and releases it. That is right for safety, but a prank on a storm night means a trip, so the office gets an alarm
at once.
The torque limit protects the gate, not a person. Even at its lowest setting a closing gate pushes several thousand
pounds.
Do not move a gate above its rated differential. With the bayou at the 100-year stage and the canal where it
peaked in 2024, the difference at Main Outfall would be 6.8 ft. MO-1 is rated to operate at 5 and MO-2 at 6. Both
must be shut before then and left until it drops. Our records here give only operating ratings. We will confirm what
the closed gates can hold.
7. Still to confirm
Before the Fork Lateral drive nuts are cut: a photo of one stem to confirm a left-hand thread, and a tape
measure of how far the stem stands above the yoke. If it is too short, both gates get the 1-3/4 in stem as well. The
actuators themselves can be ordered now.

--- page 4 of 4 ---
FF4-26-07 gate motorization
Page 4
In checking: the calculations have not been checked yet. The C561 stall rule was applied from memory and must
be read against the standard, because it decides the new stems.
Heaters: the maker advises heating the actuators in humid climates. The battery cannot carry that, so ours run
only on spare sun. The maker accepts the sealed housing we chose as the alternative.
Our assumptions: one open-close cycle a week in normal use; actuators sit at the height of the existing operator
flange, which was worked out from the survey and not shot; greasing will sometimes be missed.
8. Timing
Actuators take 7 to 9 weeks and the stems 3. Ordered by December 18, the actuators arrive between February 5
and 19. Panels can be built in January. Stem work and the MO-2 guide come first, then the actuators, so all six
are running before the gates close for the summer in late May.
With this memo: calculations (Excel, with a field settings sheet for each gate) and an 11x17 drawing set of 13
sheets with the parts list.
```
