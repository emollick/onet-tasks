# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Coleman\_OneTouch\_Work\_Mode.docx

[Open the file](output/Memo_Coleman_OneTouch_Work_Mode.docx) · Word document, 40 KB

**Miami Valley Mobile Equipment, Dayton: Memo**

**To:** Sandra Coleman  
**From:**  
**For:** Requirements review, Thursday, December 17, 2026, and your call with Maxine Sanders  
**Subject:** One-touch Work Mode on the 24 Olentangy trucks: what we decided and what Maxine has to approve

One key can run a whole stop on all three chassis with the hardware already on order. Of Olentangy's 24 items, 20 are met by design. Two need a written deviation from Maxine, and two on DPF cleaning depend on a depot routine she has to accept. We need her answers **in writing before software release**. These figures are calculated from our test data and the chassis books. Truck tests come after coding.

##### 1. What Maxine needs to approve

| **Item**                                                | **What we are asking**                                                                                             | **Trucks and when**                                                                                    | **Why**                                                                                                                                                                                                 |
|---------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A. Shredding rate** (CR-03, contract). Deviation      | Accept **4,104 lb/h** instead of 4,200. Short by 96 lb/h, **2.3%**. About a minute per ton.                        | 5 Tanabes, at all hours                                                                                | 4,200 lb/h needs 1,617 rpm. The Tanabe reaches her 78.0 dB(A) permit limit at 1,600. The permit is mandatory, so it wins. The truck cannot tell a Quiet site, so it stays quiet everywhere.             |
| **B. Restart after a jam** (CR-12, contract). Deviation | Driver closes the door, then **holds the lift lever down for 1 second**. No walk to the keypad.                    | All 24, after a jam or any STOP                                                                        | A door that starts the cutters when it closes can injure someone. It has started a shredder once already, when a helper leaned on it (October 2025, no injury). It conflicts with her own CR-10.        |
| **C. Depot DPF cleaning** (CR-16, contract)             | Run a depot cleaning, **20 to 45 minutes, the night the message shows**. Name who does it.                         | All 24, when the lamp comes on. Tanabe: within about 3 engine hours, which can mean leaving the route. | We block cleaning at customer sites (CR-13). On the road it needs about 20 minutes at 40 mph, and city routes average 22. The Columbus to Dayton runs will do some of it. The depot has to do the rest. |
| **D. Tanabe dash switch** (CR-13, mandatory)            | A **written driver rule**: the dash cleaning switch is used at the depot only. Maxine to confirm a rule is enough. | 5 Tanabes, parked with Work Mode off                                                                   | The Tanabe has no input that lets us block it. We also cannot stop a cleaning already running as the truck drives in. Corwin and Halvorsen are blocked whenever parked or under 20 mph.                 |

**If she says no to A:** we can add a day-rate key on the Tanabe (4,260 lb/h, 78.5 dB(A)). It starts quiet at every stop and is locked out at night, but one wrong press at a daytime Quiet site breaks her permit. It is a software change with no dealer visit. **If she says no to D:** we can hold the Tanabe at 900 rpm whenever it is parked. That blocks cleaning, but uses more fuel and gives up the normal idle in CR-07. **B and C have no good fallback.** A door that starts the cutters is not something we should build, and without depot cleaning some trucks will lose power on route again.

**Also tell her:** the hopper door lock has an outside key release. The key should stay with service staff, not in the cab. Below 50 F oil, the truck warms up for as long as 5 minutes before it shreds. Her 15-second limit starts at 50 F.

##### 2. What the trucks will do

|                                                               | **Her limit**     | **Corwin (11)** | **Halvorsen (8)** | **Tanabe (5)** |
|---------------------------------------------------------------|-------------------|-----------------|-------------------|----------------|
| Working engine speed, rpm                                     | lowest that works | 1,425           | 1,220             | 1,580          |
| Shredding rate, lb/h                                          | 4,200 or more     | 4,249           | 4,244             | **4,104**      |
| Sound at 25 ft, worst side, top of speed range, dB(A)         | 78.0 or less      | 76.9            | 75.6              | 77.9           |
| Standby engine speed, rpm                                     | 950 or less       | 860             | 865               | 900            |
| Key press to shredder ready, s (oil at 50 F or above)         | 15 or less        | 10.5            | 8.6               | 10.4           |
| Next cart clamped to shredder ready, s (paper arrives at 7.4) | 7.4 or less       | 5.4             | 5.5               | 6.9            |
| Alternator output against load in Standby, night, hot         | no voltage drop   | 120%            | 114%              | 126%           |

##### 3. The calls we made, and why

- **PTO clutches (CR-18).** All seven failures were Corwins on winter mornings. Below 40 F the Corwin idles at 1,050 rpm, and its clutch limit is 900. A spare output now brings the idle down, and the PTO waits for 850 rpm or less. We can show this fixes the cause. We cannot run 8,000 hours before delivery.

- **Surging and flat batteries (CR-17).** The old 700 rpm standby could not carry the lights and fans, so a battery boost kept kicking in. Standby is now fast enough to carry the load, and the boost is gone. The cooler fans stay off in Standby while the work lights are on.

- **Engine shutdowns (CR-07).** The Corwin shuts itself down after 5 minutes if asked for less than 850 rpm. Standby at 860 avoids that. Work Mode ends at 10 minutes.

- **Slow Halvorsens (CR-03).** The engine was dropping 12% under load. The engine holds its speed if we ask for that in our own message to it. No truck has run this way yet, so it is first on the test list.

- **Hopper door (CR-10, CR-11).** The rotor can turn for 3.4 seconds after STOP and the door opens in half a second. The new lock holds the door for 4.5 seconds, inside her 5.0. We do not rely on the rotor sensor alone, because it has read zero with the rotor turning.

- **Parking brake (CR-09).** The Tanabe does not report its brake on the data bus. All 24 trucks now use a wire from the brake switch, and work stops if the brake is released or the truck moves.

- **DPF (CR-13, CR-16).** Leaving the Halvorsen dash switch ON protected the pumps but blocked the filters. The controller now does the blocking, and only when parked or under 20 mph.

##### 4. What has to be set at the dealers, by mid-February

**Tanabe, 5 trucks:** Preset 1 = **900 rpm**, Preset 2 = **1,580 rpm**, Preset 3 = **1,640 rpm** (a spare, for the day-rate option). It is free until the trucks leave the dealer, and the presets cannot be changed in service. Get a print-out for each truck. **Corwin and Halvorsen:** nothing to program. At delivery, check that the Halvorsen dash inhibit switch is OFF. The old instruction to leave it ON (SB-25-07) must not go out with these trucks.

##### 5. What we still have to prove

Before coding, Zach checks that the spare controller pins can be linked to the door lock and the chassis without a harness change and that the E-stop wiring does not cut the work lights or the Halvorsen DPF block (drawing E-1107 was not in the folder), and Kai confirms that hot oil can stand 10 minutes without fans. On the demo trucks, Svetlana tests the Halvorsen engine setting and repeats the rotor stop test on the Halvorsen and Tanabe. You may also want a machine-safety review of the door lock, since one controller handles it. The full set is in the workbook: 127 requirements, with every 4.6 and Olentangy item accounted for.

## OTW\_Requirement\_Set\_MRS-28.xlsx

[Open the file](output/OTW_Requirement_Set_MRS-28.xlsx) · Excel workbook, 81 KB

**Sheet: Requirements**

| MRS-28 One-Touch Work Mode: requirement set (OTW), rev A draft for review 17 December 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-118, 24 trucks: 11 Corwin C650, 8 Halvorsen 4300, 5 Tanabe FX260. Laid out to ENG-STD-012 rev 3. Words in CAPITALS\_WITH\_UNDERSCORES are values in the Parameters tab. Modes and faults are in the Modes tab. Where three calculated values are given they are Corwin / Halvorsen / Tanabe. … |   |   |   |   |   |
| ID | Requirement | Chassis | Source | Verification | Pass criterion |
| OTW-001 | With the mode OFF, one press of K1 shall start the STARTING sequence, which runs through to WORKING with no other driver action. | All | CR-01; PTO-01 | T | One press of K1 and no other input: PTO engages, engine reaches WORK\_SPEED, rotor reaches ROTOR\_READY. 5 of 5 starts on each chassis. |
| OTW-002 | With oil at or above OIL\_COLD, the rotor shall reach ROTOR\_READY within READY\_TIME of the K1 press. | All | CR-02; BBR-27 6.4, 7.1; VIG-4300 3.3, 4.1; EMM C-4.1, C-4.3; Calcs D | T | 15.0 s or less on 5 starts per chassis. On Corwin at least 2 of the 5 with ambient below 40 F and coolant below 140 F, engine idling at 1,050 rpm before the press. Calculated: 10.5 / 8.6 / 10.4 s. |
| OTW-003 | With Work Mode in any active mode, a K1 press shall start the ENDING sequence. | All | CR-01; PTO-01; PTO-08 | T | From STANDBY and from WORKING: PTO off and engine at normal idle with no further input. |
| OTW-004 | In ENDING, DO-01 shall turn off only when P1 and P2 are in bypass and engine speed is below PTO\_OFF\_MAX, or when END\_FORCE\_T has passed. | All | PTO-09 | T | SPN 190 below 1,000 rpm and DO-02, DO-05 off at the moment DO-01 turns off, 5 of 5. Bench with speed held at 1,200 rpm: DO-01 off at 6.0 s. |
| OTW-005 | In ENDING started by K1, P2 shall stay available until the lift is stowed (DI-08 on) and the packer is retracted (DI-14 on), for no longer than END\_WAIT\_T. | All | HYD-2811 Lift timing | B | DI-08 off: shredder stops at once, PTO stays on, display "LOWER THE LIFT". PTO goes off when DI-08 turns on, or at 30 s. |
| OTW-006 | After DO-01 turns off in ENDING, the controller shall release the engine to its normal idle (TSC1 release, C-41 off, RP1 and RP2 open). | All | CR-07; BBR-27 6.4; VIG-4300 3.1; EMM C-4.1 | T | Within 1.0 s of DO-01 off no speed request is present. Engine settles at 700 rpm (Corwin warm, Halvorsen), 1,050 rpm (Corwin below 40 F), 750 rpm (Tanabe), each within 25 rpm. |
| OTW-007 | The key functions, display words and step order shall be the same on all three chassis. | All | CR-19 | I | One script of every key press and every display text run on D-041, D-043 and D-044. No difference in words, keys or order. |
| OTW-008 | Keys K6 and K7 shall have no function. | All | CR-19; ELEC-2806 I-O | B | Pressing K6 or K7 in every mode changes no output and no mode. |
| OTW-009 | No Work Mode function shall depend on the position of a dash switch. | All | CR-20; RGN-01; SB-25-07 | I | Review of the Interface tab: no dash switch is an input. On Halvorsen the sequence passes with the dash inhibit switch ON and with it OFF. |
| OTW-010 | After power-up or a controller reset the mode shall be OFF, with no output on except as the OFF row of the Modes tab allows. | All | PTO-08; Brightwell email 8 Dec 2026, item 2 | B | Power removed and restored in every mode: mode OFF, DO-01 to DO-12 and DO-14 off until a new K1 press. |
| OTW-011 | If the CAN keypad is not received for CAN\_TIMEOUT in any active mode, the controller shall take the STOP exit in the Modes tab. | All | CR-14 | B | Keypad messages removed in WORKING: P1 bypass and mode STOPPED within 0.7 s. DI-17 and DI-18 still work. |
| OTW-012 | DO-01 shall turn on only when every condition in the Start conditions table of the Modes tab is true. | All | CR-09; PTO-02; IL-01 | B | Each condition made false in turn: DO-01 stays off and the display gives the words in that table. |
| OTW-013 | From the K1 press until the PTO is confirmed, the controller shall request ENGAGE\_SPEED (TSC1 on Corwin and Halvorsen, RP1 and RP2 open on Tanabe). | All | PTO-03; BBR-27 6.2.5; CAN log A | B | TSC1 requested speed = 700.0 rpm on every frame in the interval. On Tanabe DO-09 and DO-10 off. |
| OTW-014 | DO-15 shall hold pin C-41 at battery voltage from the K1 press until DO-01 turns off. | Corwin | CR-02; CR-18; PTO-03; BBR-27 6.4, 10.3; CAN log A (held at 1,050 rpm with 700 requested); FS-1189 | T | Ambient below 40 F, coolant below 140 F: engine falls from 1,050 to 700 rpm, and holds STANDBY\_SPEED within SPEED\_TOL later in the session. |
| OTW-015 | DO-01 shall turn on only after engine speed (SPN 190) has been at or below ENGAGE\_MAX without a break for ENGAGE\_SETTLE. | All | CR-18; PTO-04; PTO-05; BBR-27 7.1; VIG-4300 4.1; EMM C-4.3 | T | Logged SPN 190 is 850 rpm or less at DO-01 on, 20 of 20 engagements per chassis, including 5 cold starts on Corwin. |
| OTW-016 | If the OTW-015 condition is not met within ENGAGE\_WAIT, the controller shall end the start with fault F40 and leave DO-01 off. | All | PTO-05; EMM C-4.3 | B | Simulated SPN 190 held at 1,050 rpm: DO-01 never turns on, F40 at 8.0 s, mode OFF. |
| OTW-017 | If engine speed rises above ENGAGE\_ABORT between DO-01 on and PTO confirm, DO-01 shall turn off within 100 ms and fault F40 be set. | All | CR-18; PTO-05; BBR-27 7.1.3; FS-1186, FS-1200, FS-1340 | B | Simulated speed step to ENGAGE\_ABORT + 10 rpm during lock-up: DO-01 off within 100 ms, F40 shown. |
| OTW-018 | If DI-03 (aux pressure above 150 psi) is not on within PTO\_CONFIRM\_T of DO-01 on, DO-01 shall turn off and fault F12 be set. | All | PTO-07; CAN logs A, B, C (confirm in 1.6, 1.2 and 2.0 s) | T | DI-03 wire open: DO-01 off and F12 at 3.0 s, within 0.1 s. Normal start: no F12. |
| OTW-019 | After fault F12 or F40, the controller shall not turn DO-01 on again until K1 is pressed again. | All | EMM C-4.3 | B | Fault injected: no DO-01 activity in the next 60 s without a key press. |
| OTW-020 | P1 and P2 shall stay in bypass from DO-01 on until BYPASS\_DWELL after PTO confirm. | All | PTO-06 | B | DO-02 and DO-05 off until 1.0 s after DI-03 on. |
| OTW-021 | If engine speed is above P1\_ENGINE\_MAX for 0.5 s with the PTO on, the controller shall put P1 and P2 in bypass, turn DO-01 off without waiting for PTO\_OFF\_MAX and set fault F44. | All | PTO-09; HYD-2811 Driveline (2,100 rpm P1 limit); VIG-4300 5.1; FS-1253, FS-1275 | B | Simulated SPN 190 at P1\_ENGINE\_MAX + 10 rpm: DO-01, DO-02, DO-05 off within 0.6 s, F44 shown. |
| OTW-022 | Each PTO engagement shall be counted and stored with the engine speed at DO-01 on. | All | CR-18; FS-1186, 1189, 1200, 1240, 1251, 1326, 1340 | A | Record present for every engagement in the test programme. CR-18 is shown by analysis: no stored engagement speed is above ENGAGE\_MAX. 8,000 h cannot be run before delivery. |
| OTW-023 | The engine speed request shall be the value the Modes tab gives for the active mode, and no other feature may request a speed. | All | CR-01; ESC-07; LVB-01; LVB-03; LVB-05; FS-1223, 1231, 1270, 1315, 1338, 1352, 1396 | B | All 13 modes stepped through with battery voltage, oil temperature, lift and lamp inputs varied: the request always equals the Modes tab value. |
| OTW-024 | While a speed request is active the controller shall send TSC1 (PGN 0) from source address 0x21 to the engine every TSC1\_PERIOD. | Corwin, Halvorsen | ESC-01; BBR-27 6.2.1; VIG-4300 3.1 | T | Bus log: average interval 10 ms, no gap of 50 ms or more in a full session. |
| OTW-025 | TSC1 byte 1 shall be TSC1\_CTL while a speed request is active. | Corwin, Halvorsen | ESC-02; ESC-03; VIG-4300 3.2; J1939-71 SPN 695, 696, 897; CAN log B (C1 sent) | B | Byte 1 = C1 on Corwin, CD on Halvorsen, on every active frame. |
| OTW-026 | On release the controller shall send TSC1 with override disabled (byte 1 = C0) for 5 frames and then stop sending. | Corwin, Halvorsen | ESC-02; J1939-71 SPN 695 | B | Five C0 frames, then no TSC1. |
| OTW-027 | The controller shall select engine speed with DO-09 (RP1) and DO-10 (RP2): both off = low idle, RP1 only = PRESET\_1, RP2 only = PRESET\_2. | Tanabe | ESC-04; EMM C-4.1, C-7.3 | T | Line states match the Modes tab in every mode. Engine within 15 rpm of the preset. DO-09 and DO-10 are never both on. |
| OTW-028 | The Tanabe presets shall be programmed by the dealer to PRESET\_1, PRESET\_2 and PRESET\_3 before delivery. | Tanabe | CR-03; ESC-04; EMM C-4.1; Zach Estrada email 8 Dec 2026 | I | Dealer print-out for each of the 5 trucks shows 900 / 1,580 / 1,640 rpm. Engine speed checked at delivery inspection, each within 15 rpm. |
| OTW-029 | With the PTO engaged, the engine speed request shall change at RAMP, up and down. | Corwin, Halvorsen | CR-18; ESC-06; BBR-27 6.2.4; VIG-4300 3.3 | B | Slope of the TSC1 request over any 0.5 s: 180 to 200 rpm/s on Corwin, 105 to 125 rpm/s on Halvorsen. |
| OTW-030 | The controller shall hold no steady speed request from 880 to 980 rpm. | Halvorsen | VIG-4300 3.3 | T | No request in the band for longer than 1.0 s in a full session log. Measured speed in STANDBY stays below 880 rpm. |
| OTW-031 | In SPIN-UP, WORKING, JAM CLEAR and COOLING the engine speed request shall be WORK\_SPEED. | All | CR-03; CR-04; CR-08; ESC-05; HYD-2811 Driveline, P1 efficiency; Calcs A | T | Mean SPN 190 over 60 s at no shredder load within SPEED\_TOL of WORK\_SPEED. |
| OTW-032 | Engine speed at full feed shall stay within SPEED\_TOL of WORK\_SPEED. | Corwin, Halvorsen | CR-03; ESC-05; BBR-27 6.2.2; VIG-4300 3.2; CAN log B (1,132 rpm against 1,285 requested); FS-1213, 1284, 1302, 1365, 1390 | T | 60 s at 2,600 psi or more: 1-s mean SPN 190 is 1,410 to 1,440 rpm on Corwin, 1,210 to 1,230 rpm on Halvorsen. |
| OTW-033 | At full feed with oil at 170 to 185 F, the shredding rate shall be at least RATE\_MIN. | All | CR-03; ESC-05; HYD-2811 (70 lb/h per gpm); TR-2608; Calcs A | T | Weighed office paper, mean of 3 runs: 4,200 lb/h or more on Corwin and Halvorsen, 4,060 lb/h or more on Tanabe (deviation, see Decisions D-06). |
| OTW-034 | At WORK\_SPEED and full feed the sound level at 25 ft shall not be above NOISE\_MAX on any side. | All | CR-04; ESC-05; TR-2639 in HYD-2811 Noise; Calcs B | T | TR-2639 method, four sides, full feed: highest side 78.0 dB(A) or less. Calculated at top of tolerance: 76.9 / 75.6 / 77.9. |
| OTW-035 | Accelerator pedal position shall not change the engine speed request or the mode while Work Mode is active. | Corwin, Halvorsen | CR-18; ESC-09; BBR-27 6.2.5; FS-1186, 1200, 1340 | T | Pedal pressed to 50% for 5 s in STARTING, STANDBY and WORKING: request unchanged. |
| OTW-036 | If EEC1 is not received for EEC1\_TIMEOUT, the controller shall put P1 and P2 in bypass, stop sending TSC1, turn DO-01 off and set fault F21. | All | ESC-08 | B | EEC1 removed in each active mode: all actions within 0.6 s. |
| OTW-037 | If oil is below OIL\_COLD at PTO confirm, the controller shall go to WARM-UP instead of SPIN-UP. | All | WU-01; CAN log A | B | AI-02 at 49 F: WARM-UP. AI-02 at 50 F: SPIN-UP. |
| OTW-038 | With the PTO off, low oil temperature shall cause no engine speed request. | Corwin, Halvorsen | CR-18; WU-03; CAN log A (1,100 rpm before and during lock-up); BBR-27 7.1 | T | Oil below 50 F, brake set, PTO off: no TSC1 on the bus for 5 min. |
| OTW-039 | In WARM-UP the engine speed request shall be WARMUP\_SPEED. | All | WU-02; HYD-2811 P1 limits | T | Engine within SPEED\_TOL of 1,100 rpm on Corwin and Halvorsen, 900 rpm on Tanabe. |
| OTW-040 | WARM-UP shall keep P1 in bypass and the shredder stopped, and go to SPIN-UP when oil reaches OIL\_COLD or WARMUP\_MAX has passed. | All | WU-04; WU-05 | T | DO-02, DO-03 and DO-04 off throughout. Exit at 50 F, or at 5.0 min if sooner. |
| OTW-041 | In SPIN-UP the controller shall turn on DO-03 and start loading P1 when engine speed is within START\_BAND of WORK\_SPEED and BYPASS\_DWELL has passed. | All | CR-01; SHR-01; SHR-02 | B | DO-02 first on with SPN 190 within 25 rpm of WORK\_SPEED. No K2 press needed. |
| OTW-042 | P1 shall load over P1\_LOAD\_T. | All | SHR-03; CAN logs B, C (rotor at 116 to 117 rpm 2.0 s after load starts) | B | DO-02 command rises from 0 to 100% in 1.0 s, within 0.1 s. |
| OTW-043 | DO-02, DO-03 and DO-04 shall be off unless both DI-05 (door closed) and DI-21 (door shut and bolt home) are on. | All | CR-10; GD-01; Brightwell email item 4; TR-2644 | T | Each input opened in turn in WORKING and in SERVICE: all three outputs off within 100 ms. |
| OTW-044 | Rotor speed shall be measured from DI-12 at 8 pulses per revolution, with 0 rpm declared after ROTOR\_ZERO\_T without a pulse. | All | CR-10; SHR-07; TR-2644 | T | Within 2 rpm of a shaft tachometer above 20 rpm. |
| OTW-045 | If WORKING is not reached within SPINUP\_MAX of the start of SPIN-UP, the controller shall go to STOPPED with fault F50. | All | Calcs D | B | Simulated engine held 50 rpm below WORK\_SPEED: F50 at 12 s. |
| OTW-046 | SPIN-UP shall change to WORKING when P1 is fully loaded and rotor speed is at or above ROTOR\_READY. | All | HYD-2811 (118 rpm at 60 gpm) | T | Display changes to "READY" at 105 rpm or more. |
| OTW-047 | P1 pressure above JAM\_PSI for JAM\_T shall be treated as a jam. | All | SHR-04; HYD-2811 (relief 3,200 psi) | B | AI-01 at 3,050 psi for 0.5 s: JAM CLEAR. For 0.4 s: no change. |
| OTW-048 | In JAM CLEAR the shredder shall reverse for JAM\_REV\_T and then run forward. | All | SHR-05 | T | DO-04 on for 2.0 s, within 0.1 s, then DO-03 on. Door locked throughout. |
| OTW-049 | After JAM\_COUNT jams within JAM\_WINDOW the controller shall go to STOPPED with fault F30. | All | SHR-05 | B | Third jam inside 60 s: STOPPED and F30. Third jam at 61 s: retry continues. |
| OTW-050 | Rotor speed below LOW\_ROTOR for LOW\_ROTOR\_T, with P1 loaded and pressure under JAM\_PSI, shall cause STOPPED with fault F31. | All | SHR-10; FS-1259 | B | DI-12 pulses removed in WORKING: F31 at 3.0 s, within 0.1 s. |
| OTW-051 | Oil above OIL\_HOT shall cause COOLING with fault F33. | All | SHR-09; FS-1212, 1219, 1383 | B | AI-02 at 191 F: shredder stopped, fans on, engine request WORK\_SPEED, F33 shown. |
| OTW-052 | COOLING shall go to STANDBY when oil is at or below OIL\_COOLED, or to ENDING when COOL\_MAX has passed. | All | SHR-09 | B | AI-02 at 170 F: STANDBY. AI-02 held at 185 F: ENDING at 20 min. |
| OTW-053 | In SPIN-UP, WORKING and JAM CLEAR, DO-06 shall turn on when oil is above FAN\_ON and off when oil is below FAN\_OFF. | All | SHR-08; HYD-2811 (fans needed above 150 F) | B | AI-02 swept up: on at 151 F. Swept down: off at 144 F. |
| OTW-054 | In STANDBY, DO-06 shall be on only when oil is above FAN\_ON and the work light output (DO-13) is off. | All | CR-17; SHR-08; ELEC-2806 design rule; HYD-2811; Calcs C | T | DO-13 on: fans off for a 10-min STANDBY entered at 175 F or more, and oil does not rise by more than 2 F. DO-13 off and oil above 150 F: fans on. |
| OTW-055 | DO-06 shall be off in every mode not named in OTW-053, OTW-054 or OTW-051. | All | CR-17; SHR-08; ELEC-2806 design rule | B | DO-06 off in OFF, STARTING, WARM-UP, STOPPED, ENDING, E-STOP, DEPOT REGEN with oil at 175 F. |
| OTW-056 | DO-07 (dust suppression) shall be on while the shredder runs forward or in reverse, and off at all other times. | All | SHR-11 | B | DO-07 follows DO-03 or DO-04 within 100 ms. |
| OTW-057 | WORKING shall change to STANDBY when no cart has been present (DI-07 off and DI-08 on) for STANDBY\_DELAY and P1 pressure has been below NO\_LOAD\_PSI for 2 s. | All | CR-05; AID-01; CAN logs B, C (about 840 psi empty, about 2,740 psi full feed) | T | Hopper empty: STANDBY at 45 s after the last cart is released and the lift stowed, within 1 s. Paper still feeding at 45 s: STANDBY 2 s after it clears. |

… (70 more rows in the original file)

**Sheet: Parameters**

| Parameters |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every named value. One column per chassis. n/a = the chassis does not use it. Rows marked DEALER SETTING (yellow) are set in the Tanabe ECU by the dealer. All others are software values. Change only inside the allowed range without going back to the Calcs tab. |   |   |   |   |   |   |   |
| Name | Meaning | Units | Corwin C650 | Halvorsen 4300 | Tanabe FX260 | Allowed range | Basis |
| READY\_TIME | K1 press to shredder ready | s | 15 | 15 | 15 | 15.0 max | CR-02. Calculated 10.5 / 8.6 / 10.4 s (Calcs D). |
| ENGAGE\_SPEED | Engine speed asked for while the clutch engages | rpm | 700 | 700 | 750 | 700 to 850. Tanabe fixed | Warm low idle on each chassis. Tanabe is low idle with both lines open, not a programmed value. |
| ENGAGE\_MAX | Highest measured engine speed at which DO-01 may turn on | rpm | 850 | 850 | 850 | 760 to 880 | Book limits 900 / 1,000 / 1,000 (BBR-27 7.1, VIG-4300 4.1, EMM C-4.3). 50 rpm below the lowest. One value on all trucks. |
| ENGAGE\_SETTLE | Time at or below ENGAGE\_MAX before DO-01 | s | 0.3 | 0.3 | 0.3 | 0.2 to 1.0 | 15 EEC1 messages at 20 ms. Rejects a single bad value. |
| ENGAGE\_WAIT | Longest wait for engine speed to fall | s | 8 | 8 | 8 | 5 to 10 | Corwin cold idle 1,050 to 850 takes 2.3 s at 100 rpm/s (BBR-27 6.4.1). Leaves room for a driver with a foot on the pedal. |
| ENGAGE\_ABORT | Speed that cancels an engagement in progress | rpm | 900 | 1000 | 1000 | Book limit, no higher | BBR-27 7.1, VIG-4300 4.1, EMM C-4.3. |
| PTO\_CONFIRM\_T | DO-01 on to DI-03 on | s | 3 | 3 | 3 | 2.5 to 3.5 | PTO-07. Book lock-up 1.5 / 1.2 / 2.0 s plus 0.1 s input delay. Logs show 1.6 / 1.2 / 2.0 s. |
| BYPASS\_DWELL | P1 and P2 bypass after PTO confirm | s | 1 | 1 | 1 | 1.0 to 1.5 | PTO-06. |
| PTO\_OFF\_MAX | Highest engine speed for a normal PTO release | rpm | 1000 | 1000 | 1000 | 900 to 1,000 | PTO-09. Above STANDBY\_SPEED on all chassis, so release from STANDBY is immediate. |
| END\_FORCE\_T | PTO released anyway after this time | s | 6 | 6 | 6 | 5 to 8 | WORK\_SPEED down to 1,000 rpm takes 2.5 / 2.2 / 4.2 s with response time. |
| END\_WAIT\_T | Wait in ENDING for lift and packer to park | s | 30 | 30 | 30 | 20 to 60 | Lift takes 4.9 s from empty to stowed (HYD-2811). Packer cycle time is not in the folder: assumption A-13. |
| WORK\_SPEED | Engine speed for shredding | rpm | 1425 | 1220 | 1580 | C 1,424 to 1,545. H 1,218 to 1,353. T 1,480 to 1,580 in steps of 10 | 60 gpm at 180 F and 2,750 psi needs 1,409 / 1,208 / 1,617 rpm. C and H = that plus speed tolerance. T = 78.0 dB(A) at 1,600 rpm, less tolerance, rounded down to a preset step. Calcs A and B. |
| SPEED\_TOL | Steady speed tolerance | rpm, +/- | 15 | 10 | 15 | Book value | BBR-27 6.2.2, VIG-4300 3.2 (stability-optimized), EMM C-4.1. |
| START\_BAND | Engine within this of WORK\_SPEED before P1 loads | rpm | 25 | 25 | 25 | 15 to 25 | SHR-02. Wider than SPEED\_TOL so it always passes. |
| RAMP | Engine speed change rate, PTO on | rpm/s | 190 | 115 | 150 | C 150 to 200. H 100 to 125. T fixed in the ECU | BBR-27 6.2.4 (200 max). VIG-4300 3.3 (125 max, 100 min through 880 to 980). EMM C-4.1 (150 fixed). |
| STANDBY\_SPEED | Engine speed in STANDBY and STOPPED | rpm | 860 | 865 | 900 | C 850 to 935. H 853 to 869. T 830 to 930 in steps of 10 | 950 max (CR-05). C: idle shutdown acts below 850 (BBR-27 6.5). H: 842 carries the load, 880 starts the resonance band. T: 830 is the slowest that still catches the next cart. Calcs C and D. |
| WARMUP\_SPEED | Engine speed in WARM-UP | rpm | 1100 | 1100 | 900 | C, H 1,000 to 1,100. T = PRESET\_1 | WU-02 for C and H. No regeneration on Corwin at or below 1,100 rpm. T uses PRESET\_1: the 5 min limit applies either way. |
| P1\_ENGINE\_MAX | Engine speed at which P1 overspeeds | rpm | 1590 | 1360 | 1820 | No higher | 2,100 rpm P1 limit / PTO ratio 1.32, 1.54, 1.15 = 1,591 / 1,364 / 1,826 (HYD-2811). |
| TSC1\_PERIOD | TSC1 send interval | ms | 10 | 10 | n/a | 10 | SAE J1939-71 rate for speed control. ESC-01. Both ECUs drop the request after 100 ms. |
| TSC1\_CTL | TSC1 byte 1 while a request is active | hex | C1 | CD | n/a | Fixed | Speed control mode (SPN 695 = 01), highest priority (SPN 897 = 00). SPN 696 = 00 on Corwin as now. SPN 696 = 11 on Halvorsen = stability-optimized for a PTO driveline (VIG-4300 3.2). |
| PRESET\_1 | Tanabe RP1 only: STANDBY, STOPPED, WARM-UP | rpm | n/a | n/a | 900 | 830 to 930, step 10 | Same as STANDBY\_SPEED. DEALER SETTING. |
| PRESET\_2 | Tanabe RP2 only: working speed | rpm | n/a | n/a | 1580 | 1,480 to 1,580, step 10 | Same as WORK\_SPEED. DEALER SETTING. |
| PRESET\_3 | Tanabe RP1 + RP2: spare, not used in this release | rpm | n/a | n/a | 1640 | 1,640 | DEALER SETTING. Gives 4,260 lb/h at 78.5 dB(A). Set now because presets cannot be changed in service. Only for use if Maxine Sanders asks for it: Decisions D-06. |
| EEC1\_TIMEOUT | Engine speed message lost | ms | 500 | 500 | 500 | 300 to 500 | ESC-08. |
| CAN\_TIMEOUT | CCVS1, ETC2 or keypad message lost | ms | 500 | 500 | 500 | 300 to 500 | 5 messages at 100 ms, as seen in the three logs. |
| OIL\_COLD | Warm-up needed below this oil temperature | F | 50 | 50 | 50 | 50 | WU-01 and CR-02. |
| WARMUP\_MAX | Longest warm-up | min | 5 | 5 | 5 | 3 to 5 | WU-04. Log A: oil rose 1 F in the first 35 s of circulation at 27 F ambient, so this limit and not 50 F will end most cold starts. |
| OIL\_HOT | Oil over-temperature | F | 190 | 190 | 190 | 185 to 190 | SHR-09. Design operating temperature is 180 F. |
| OIL\_COOLED | End of COOLING | F | 170 | 170 | 170 | 160 to 175 | 10 F below design operating temperature. |
| COOL\_MAX | Longest COOLING | min | 20 | 20 | 20 | 10 to 30 | If 20 min of fans does not cool it the cooler is blocked (FS-1212, 1219, 1383). |
| FAN\_ON | Fans on above | F | 150 | 150 | 150 | 150 | HYD-2811 row 17. |
| FAN\_OFF | Fans off below | F | 145 | 145 | 145 | 140 to 148 | 5 F band to stop the relay chattering. |
| P1\_LOAD\_T | P1 load ramp | s | 1 | 1 | 1 | 0.8 to 1.2 | SHR-03. Rotor is at speed 2.0 s after loading starts. |
| SPINUP\_MAX | Longest SPIN-UP | s | 12 | 12 | 12 | 10 to 15 | From idle it takes 6.1 / 6.8 / 7.8 s with rotor start (Calcs D), plus margin. |
| ROTOR\_READY | Rotor speed counted as ready | rpm | 105 | 105 | 105 | 100 to 110 | 118 rpm at 60 gpm. Lowest full-feed speed is about 114 rpm (Tanabe). Logs B and C show 116 to 117 at 2.0 s. |
| JAM\_PSI | Jam pressure | psi | 3000 | 3000 | 3000 | 2,950 to 3,100 | SHR-04. Full feed 2,750, relief 3,200. |
| JAM\_T | Jam time | s | 0.5 | 0.5 | 0.5 | 0.3 to 0.7 | SHR-04. |
| JAM\_REV\_T | Reverse time | s | 2 | 2 | 2 | 1.5 to 3.0 | SHR-05. |
| JAM\_COUNT | Jams before stopping | count | 3 | 3 | 3 | 3 | SHR-05. |
| JAM\_WINDOW | Window for JAM\_COUNT | s | 60 | 60 | 60 | 60 | SHR-05. |
| LOW\_ROTOR | Rotor too slow | rpm | 70 | 70 | 70 | 60 to 80 | SHR-10. |
| LOW\_ROTOR\_T | Time below LOW\_ROTOR | s | 3 | 3 | 3 | 3.0 to 4.0 | SHR-10. Rotor passes 70 rpm in 0.5 to 0.6 s at start in logs B and C. |
| RATE\_MIN | Least shredding rate at full feed | lb/h | 4200 | 4200 | 4060 | C, H 4,200. T 4,060 | CR-03. Tanabe: 1,580 rpm gives 4,104 and the bottom of the tolerance, 1,565 rpm, gives 4,065. Needs the deviation in D-06. |
| NOISE\_MAX | Sound level at 25 ft, highest side | dB(A) | 78 | 78 | 78 | 78.0 | CR-04. Applied at all hours. |
| STANDBY\_DELAY | No cart to STANDBY | s | 45 | 45 | 45 | 45 | CR-05 rev C. |
| NO\_LOAD\_PSI | P1 pressure that means the hopper is empty | psi | 1200 | 1200 | 1200 | 1,000 to 1,500 | Logs B and C: 760 to 910 psi running empty, 2,600 to 2,850 at full feed. |
| STANDBY\_MAX | Longest STANDBY | min | 10 | 10 | 10 | 10 | CR-07. Longest normal gap is 8 min. |
| STANDBY\_WARN | Countdown before STANDBY ends | s | 60 | 60 | 60 | 30 to 120 | Judgment. |
| CATCHUP\_T | Cart clamp to rotor ready | s | 7.4 | 7.4 | 7.4 | 7.4 max | CR-06. First paper enters the hopper 7.4 s after the clamp, shortest of 12 cycles (HYD-2811). |
| LIFT\_HOLD\_T | Lift raise blocked if P1 not loading by | s | 5.5 | 5.5 | 5.5 | 5.0 to 5.8 | P1 loads at 3.4 / 3.5 / 4.9 s in normal running. Lift reaches the top at 6.0 s at the earliest. |
| STOP\_RESP | STOP input to outputs off | ms | 100 | 100 | 100 | 100 max | SHR-06. BX-32 worst case is 100 ms with the 60 ms debounce (Brightwell item 1). |
| LOCK\_TIME | Rotor drive off to door lock release | s | 4.5 | 4.5 | 4.5 | 4.2 to 4.7 | Longest rundown 3.42 s (TR-2644, 178 F, empty). About 3.7 s when scaled to the fastest rotor (124 rpm) and 190 F. Upper end leaves time to open by 5.0 s. Calcs E. |
| ROTOR\_ZERO\_T | No DI-12 pulse for this long = 0 rpm | s | 0.5 | 0.5 | 0.5 | 0.4 to 0.7 | 8 pulses per rev: 0.5 s is below 15 rpm. 3.7 + 0.5 = 4.2 s, inside LOCK\_TIME. |
| DOOR\_TIME | STOP press to door free to open | s | 5 | 5 | 5 | 5.0 max | CR-11. |
| UNLOCK\_HOLD | Lock re-bolts if the door is not opened | s | 30 | 30 | 30 | 15 to 60 | Judgment. Press STOP again to release. |
| UNLOCK\_MAX | Longest time the lock coil is held | min | 10 | 10 | 10 | 5 to 10 | Same as STOPPED\_MAX. Coil duty rating is not in the folder: assumption A-05. |
| LOCK\_PROVE\_T | Door closed to bolt proved | s | 1 | 1 | 1 | 0.5 to 2.0 | Spring bolt plus 0.1 s input delay. |

… (18 more rows in the original file)

**Sheet: Modes**

| Modes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Active mode" means every mode except OFF, E-STOP, DEPOT REGEN and SERVICE. The engine speed column is the only source of a speed request (OTW-023). D6 is the mode code in body status message 18FF0021. Codes 1 to 5 keep their 4.6 meaning. "Corwin C-41 on" applies to Corwin only. Faults, start … |   |   |   |   |   |   |   |   |   |   |   |   |
| Mode | D6 code | Purpose | Entry | Engine speed | PTO | P1 and shredder | Lift and packer | Fans, lights | Hopper door | Regen inhibit (Corwin, Halvorsen) | Exits | On a fault |
| OFF | 1 | Work Mode not running | Power-up. End of ENDING. End of DEPOT REGEN. | No request. Normal idle. | Off. C-41 off. | Off, P1 bypass | Off, P2 bypass | Fans off. Lights by K4, off after LIGHTS\_OFF\_T. | Bolted. STOP press releases it (rotor already at rest). | By brake and speed rule: on when parked or below INH\_ON\_MPH, off above INH\_OFF\_MPH. | K1 with start conditions 1 to 8 true: STARTING.<br>Service page: SERVICE or DEPOT REGEN. | Shows the fault. Stays OFF. |
| STARTING | 6 | Slow the engine, engage the PTO | K1 from OFF with start conditions 1 to 8 true. | ENGAGE\_SPEED. Tanabe: both lines open. | Corwin: C-41 on at once. DO-01 on when OTW-015 is met. | Off, P1 bypass | Off, P2 bypass | Fans off. Lights as set. | Bolted | On | DI-03 on and oil at or above OIL\_COLD: SPIN-UP.<br>DI-03 on and oil below OIL\_COLD: WARM-UP.<br>K1 or STOP: ENDING. | F12, F40: DO-01 off, OFF.<br>F42, F43, F48, F49, F21, F47, F44: ENDING. |
| WARM-UP | 2 | Warm cold oil | From STARTING with oil below OIL\_COLD. | WARMUP\_SPEED | On. C-41 on. | Off, P1 bypass | Off. P2 in bypass until BYPASS\_DWELL, then lower only. | Fans off. Lights as set. | Bolted | On | Oil at OIL\_COLD or WARMUP\_MAX: SPIN-UP.<br>K1: ENDING. STOP: STOPPED. | F42: STOPPED. F43, F48, F49, F21, F47, F44: ENDING. |
| SPIN-UP | 3 | Bring engine and rotor to speed | From STARTING, WARM-UP, STANDBY (cart clamped) or STOPPED (resume). | Ramp to WORK\_SPEED. Tanabe: RP2 only. | On. C-41 on. | Off until within START\_BAND and BYPASS\_DWELL done, then forward with P1 loading over P1\_LOAD\_T. | Lift available. Packer off. | Fans by oil temperature. Dust pump with shredder. | Bolted | On | Rotor at ROTOR\_READY with P1 loaded: WORKING.<br>K1: ENDING. STOP: STOPPED. | F30, F31, F42, F50: STOPPED. F33: COOLING. F43, F48, F49, F21, F47, F44: ENDING. |
| WORKING | 4 | Shred. Display READY with no load, SHREDDING above NO\_LOAD\_PSI | From SPIN-UP or JAM CLEAR. | WORK\_SPEED | On. C-41 on. | Forward, P1 loaded | Lift available. Packer available with lift stowed. | Fans by oil temperature. Dust pump on. | Bolted | On | No cart for STANDBY\_DELAY and hopper empty: STANDBY.<br>Jam: JAM CLEAR. K1: ENDING. STOP: STOPPED. | As SPIN-UP. |
| JAM CLEAR | 8 | Reverse once, try again | P1 above JAM\_PSI for JAM\_T. | WORK\_SPEED | On. C-41 on. | Reverse for JAM\_REV\_T, then forward | Raise blocked. Lower available. Packer off. | Fans by oil temperature. Dust pump on. | Bolted | On | Forward again and no jam: WORKING.<br>JAM\_COUNT in JAM\_WINDOW: STOPPED.<br>K1: ENDING. STOP: STOPPED. | As SPIN-UP. |
| STANDBY | 5 | Wait for a cart, quiet and charging | From WORKING or COOLING. | STANDBY\_SPEED. Tanabe: RP1 only. | On. C-41 on. | Off, P1 bypass | Lift available. Packer off. | Fans only if oil above FAN\_ON and work lights off. Lights, cameras, scanner unchanged. | Bolted | On | Cart clamp DI-07 turns on: SPIN-UP.<br>STANDBY\_MAX: ENDING.<br>K1: ENDING. STOP: STOPPED. | F33: COOLING. F43, F48, F49, F21, F47, F44: ENDING. F42: STOPPED. |
| STOPPED | 7 | Driver pressed STOP, or a fault stopped the shredder. Clear jams here | STOP input, F30, F31, F42, F50 or keypad lost. | STANDBY\_SPEED. Tanabe: RP1 only. | On. C-41 on. | Off, P1 bypass. Both valve paths off. | Lower available with door closed. Raise and packer off. | Fans off. Lights as set. | Bolted until STOP has been pressed and LOCK\_TIME has passed with DI-12 at 0. Then released. | On | Door closed and bolted, then lower lever held RESUME\_HOLD or K2: SPIN-UP (WARM-UP first if it was not finished).<br>STOPPED\_MAX or K1: ENDING. | F41: PTO off at once, OFF. F43, F48, F49, F21, F47, F44: ENDING. |
| COOLING | 9 | Cool hot oil with fans powered | Oil above OIL\_HOT. | WORK\_SPEED | On. C-41 on. | Off, P1 bypass | Lower available. Raise and packer off. | Fans on. Lights as set. | Bolted | On | Oil at OIL\_COOLED: STANDBY.<br>COOL\_MAX or K1: ENDING. STOP: STOPPED. | F42: STOPPED. F43, F48, F49, F21, F47, F44: ENDING. |
| ENDING | 10 | Shut Work Mode down in order | K1, STANDBY\_MAX, STOPPED\_MAX, COOL\_MAX, or an ending fault. | Ramp to ENGAGE\_SPEED. Tanabe: both lines open. | On until P1 and P2 in bypass and speed below PTO\_OFF\_MAX, or END\_FORCE\_T. Then off, then C-41 off. | Off, P1 bypass | K1 only: lower and packer retract for up to END\_WAIT\_T. All other causes: off at once. | Fans off. Lights as set. | Bolted | On | DO-01 off and speed request released: OFF. | Carries on to OFF. Fault stays on the display. |
| E-STOP | 11 | Everything that moves is off | DI-01 off in any mode. | TSC1 released. RP1, RP2 open. | Off at once. C-41 off. | Off | Off | Fans off. Lights unchanged. | Bolted. No release by STOP until the loop is reset. | On. Halvorsen DO-15 stays on. Corwin CM1 keeps sending. | DI-01 on: OFF. New K1 needed. | Stays in E-STOP. |
| DEPOT REGEN | 12 | Clean the DPF at the depot only | Service page with PIN, all OTW-110 conditions true. | Corwin: DEPOT\_SPEED. Halvorsen: no request (engine goes to 1,500 rpm by itself). Tanabe: both lines open. | Corwin: on, engaged as in STARTING. Halvorsen and Tanabe: off. | Off, P1 bypass, locked out | Off, locked out | Fans off. Lights by K4. | Bolted | OFF (regeneration allowed). Tanabe: driver presses the dash regen switch. | DPF lamp off, STOP, K1, brake released or DEPOT\_MAX: inhibit on, then ENDING (Corwin) or OFF. | F46 at DEPOT\_MAX. Any other fault: inhibit on, then ENDING or OFF. |
| SERVICE | 13 | Run one function at a time | Service page with PIN, from OFF. | Speed of the mode the function belongs to. | By page. OTW-015 still applies. | By page. Door bolted. | By page | By page | By page. OTW-072 still applies. | On | Page closed, K1 or STOP: ENDING. | As in the mode the function belongs to. |
| Faults: trigger, action and words shown |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Fault |   | Trigger |   | Can occur in | Action |   | Next mode | Words shown, then the code |   |   | Clears by / requirement |
| F12 | PTO did not engage |   | DI-03 not on in PTO\_CONFIRM\_T, or lost after confirm |   | STARTING, or any mode with PTO on | DO-01 off |   | OFF | PTO DID NOT ENGAGE. PRESS WORK KEY TO TRY ONCE MORE. IF IT REPEATS, CALL SERVICE |   |   | Next K1 / OTW-018 |
| F21 | Engine speed data lost |   | No EEC1 for EEC1\_TIMEOUT |   | All with PTO on | P1, P2 bypass, TSC1 stopped, DO-01 off at once |   | ENDING | NO ENGINE DATA. TURN KEY OFF AND ON. IF IT REPEATS, CALL SERVICE |   |   | Data back and K1 / OTW-036 |
| F30 | Jam not cleared |   | JAM\_COUNT jams in JAM\_WINDOW |   | SPIN-UP, WORKING, JAM CLEAR | Shredder off |   | STOPPED | SHREDDER JAMMED. PRESS STOP, WAIT FOR OK TO OPEN, CLEAR THE CUTTERS, CLOSE THE DOOR |   |   | Resume / OTW-049 |
| F31 | Rotor slow or sensor lost |   | Below LOW\_ROTOR for LOW\_ROTOR\_T, P1 loaded, pressure under JAM\_PSI |   | SPIN-UP, WORKING | Shredder off |   | STOPPED | SHREDDER TURNING TOO SLOWLY. PRESS STOP AND CHECK FOR A JAM. IF CLEAR, CALL SERVICE |   |   | Resume / OTW-050 |
| F33 | Oil too hot |   | Oil above OIL\_HOT |   | SPIN-UP, WORKING, JAM CLEAR, STANDBY | Shredder off, fans on, WORK\_SPEED |   | COOLING | OIL TOO HOT. WAIT FOR IT TO COOL. CHECK COOLER FOR PAPER DUST |   |   | Oil at OIL\_COOLED / OTW-051 |
| F40 | Engine too fast to engage |   | Over ENGAGE\_MAX for ENGAGE\_WAIT, or over ENGAGE\_ABORT in lock-up |   | STARTING, DEPOT REGEN (Corwin) | DO-01 off |   | OFF | ENGINE TOO FAST FOR PTO. TAKE FOOT OFF THE PEDAL AND PRESS WORK KEY |   |   | Next K1 / OTW-016 |
| F41 | Shredder drive live with door open |   | P1 over UNSAFE\_PSI with DI-21 off |   | STOPPED, SERVICE, any | DO-01 off at once |   | OFF | STAND CLEAR. SHREDDER FAULT. DO NOT REACH IN. CALL SERVICE |   |   | Service page / OTW-081 |
| F42 | Door or bolt not proved |   | DI-05 or DI-21 off when needed |   | All active modes | Shredder off |   | STOPPED. From STARTING: ENDING | DOOR NOT LOCKED. OPEN IT AND CLOSE IT FIRMLY. IF IT REPEATS, CALL SERVICE |   |   | Both inputs on, then resume / OTW-077 |
| F43 | Parking brake not set |   | OTW-092 not true |   | All active modes | All work functions off |   | ENDING | PARKING BRAKE NOT SET. SET IT AND PRESS WORK KEY |   |   | Brake set and K1 / OTW-093 |
| F44 | Pump overspeed |   | Over P1\_ENGINE\_MAX for 0.5 s with PTO on |   | All with PTO on | P1, P2 bypass, DO-01 off at once |   | ENDING | ENGINE TOO FAST FOR PUMP. DO NOT PRESS THE PEDAL. CALL SERVICE IF IT REPEATS |   |   | Next K1 / OTW-021 |
| F45 | Battery low |   | AI-03 below LOWV for LOWV\_T |   | All, engine running | None. Engine speed unchanged |   | No change | BATTERY NOT CHARGING. FINISH THIS STOP AND CALL SERVICE |   |   | Above LOWV for LOWV\_T / OTW-116 |
| F46 | DPF not cleaned |   | DEPOT\_MAX passed, or lamp on after DPF\_ROAD\_T (Halvorsen) |   | DEPOT REGEN, OFF | Inhibit back to normal rule |   | OFF | DPF NOT CLEAN. (HALVORSEN: CHECK DASH REGEN INHIBIT SWITCH IS OFF.) CALL DEALER |   |   | Lamp off / OTW-112 |
| F47 | Truck data lost |   | No CCVS1 or ETC2 for CAN\_TIMEOUT |   | All active modes | All work functions off |   | ENDING | NO DATA FROM TRUCK. TURN KEY OFF AND ON. IF IT REPEATS, CALL SERVICE |   |   | Data back and K1 / OTW-096 |
| F48 | Not in neutral |   | SPN 523 not 0 |   | All active modes | All work functions off |   | ENDING | NOT IN NEUTRAL. SELECT NEUTRAL AND PRESS WORK KEY |   |   | Neutral and K1 / OTW-095 |
| F49 | Truck moved |   | SPN 84 over MOVE\_MPH for 0.2 s |   | All active modes | All work functions off |   | ENDING | TRUCK MOVED. CHECK PARKING BRAKE AND PRESS WORK KEY |   |   | Stopped and K1 / OTW-094 |
| F50 | Shredder did not reach speed |   | WORKING not reached in SPINUP\_MAX |   | SPIN-UP | Shredder off |   | STOPPED | SHREDDER DID NOT REACH SPEED. HOLD LIFT LEVER DOWN 1 S TO TRY AGAIN. IF IT REPEATS, CALL SERVICE |   |   | Resume / OTW-045 |
| Start conditions (OTW-012) |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Must be true |   |   |   | Words shown when it is not |   |   |   |   |   |   |   |
| 1 | Engine running (SPN 190 above 500 rpm) |   |   |   | START THE ENGINE |   |   |   |   |   |   |   |
| 2 | Parking brake counts as set (OTW-092) |   |   |   | WAIT: SET THE PARKING BRAKE |   |   |   |   |   |   |   |
| 3 | Current gear SPN 523 = 0 |   |   |   | WAIT: PUT TRANSMISSION IN NEUTRAL |   |   |   |   |   |   |   |
| 4 | Vehicle speed SPN 84 at or below MOVE\_MPH |   |   |   | WAIT: TRUCK IS MOVING |   |   |   |   |   |   |   |
| 5 | E-stop loop healthy (DI-01 on) |   |   |   | WAIT: RESET THE E-STOP |   |   |   |   |   |   |   |
| 6 | No STOP button held or open (DI-17, DI-18 on, K3 not pressed) |   |   |   | WAIT: RELEASE THE STOP BUTTON |   |   |   |   |   |   |   |
| 7 | Hopper door closed and bolted (DI-05 and DI-21 on) |   |   |   | WAIT: CLOSE THE HOPPER DOOR |   |   |   |   |   |   |   |
| 8 | EEC1, CCVS1 and ETC2 being received |   |   |   | CALL SERVICE: NO DATA FROM TRUCK (F21 or F47) |   |   |   |   |   |   |   |
| 9 | Checked in STARTING, just before DO-01: engine speed at or below ENGAGE\_MAX for ENGAGE\_SETTLE |   |   |   | WAIT: ENGINE SLOWING DOWN. FOOT OFF THE PEDAL |   |   |   |   |   |   |   |
| Waiting messages (OTW-118) |   |   |   |   |   |   |   |   |   |   |   |   |
| When |   |   |   |   | Words shown |   |   |   |   |   |   |   |
| STARTING, before DO-01 |   |   |   |   | WAIT: ENGINE SLOWING DOWN |   |   |   |   |   |   |   |
| STARTING, DO-01 on to confirm |   |   |   |   | WAIT: PTO ENGAGING |   |   |   |   |   |   |   |
| WARM-UP |   |   |   |   | WARMING UP. OIL xx F, yy S LEFT |   |   |   |   |   |   |   |
| SPIN-UP |   |   |   |   | WAIT: SHREDDER SPEEDING UP |   |   |   |   |   |   |   |
| JAM CLEAR |   |   |   |   | CLEARING A JAM. WAIT |   |   |   |   |   |   |   |
| STANDBY |   |   |   |   | STANDBY. LOAD A CART TO START |   |   |   |   |   |   |   |
| STOPPED, rotor not yet proved stopped |   |   |   |   | WAIT: ROTOR STOPPING |   |   |   |   |   |   |   |
| STOPPED, door released |   |   |   |   | ROTOR STOPPED, OK TO OPEN |   |   |   |   |   |   |   |
| STOPPED, door closed and bolted |   |   |   |   | HOLD LIFT LEVER DOWN 1 S TO START |   |   |   |   |   |   |   |
| COOLING |   |   |   |   | COOLING THE OIL. xxx F |   |   |   |   |   |   |   |
| ENDING, lift up |   |   |   |   | LOWER THE LIFT |   |   |   |   |   |   |   |
| ENDING, packer out |   |   |   |   | WAIT: PACKER PARKING |   |   |   |   |   |   |   |
| Lift lever pulled in a packer cycle |   |   |   |   | WAIT: PACKING |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Interface**

| Interface |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every signal and pin the feature uses. Scaling follows SAE J1939-71 and was checked against the three demo-truck logs where the signal appears there. BX-32 outputs are all off at power-up, on an internal fault and on loss of supply. This uses all four spare pins: DI-21, DI-22, DO-14, DO-15. E-stop … |   |   |   |   |   |   |
| Signal | Direction and BX-32 pin | Corwin C650 | Halvorsen 4300 | Tanabe FX260 | States and scaling | When missing or not valid, and E-stop state for outputs |
| Engine speed | CAN in | EEC1 / 61444, SPN 190 | EEC1 / 61444, SPN 190 | EEC1 / 61444, SPN 190 | Bytes 4-5, 0.125 rpm/bit, 20 ms. FB00h and above = not valid | F21 after EEC1\_TIMEOUT. Not valid counts as missing. |
| Parking brake on CAN | CAN in | CCVS1 / 65265, SPN 70 | CCVS1 / 65265, SPN 70 | Not available. SPN 70 reads 11 (option 43K not fitted) | Byte 1 bits 3-4. 00 released, 01 set, 10 error, 11 not available | Corwin, Halvorsen: anything but 01, or missing, = not set. Tanabe: 11 ignored, 00 = not set. |
| Parking brake by wire | Pin in, DI-22 | C-22, ground when set | J3-3, ground when set | B-12, closed to ground when set | DI-22 set to switch to ground. On = set | Open wire = not set. F43. |
| Vehicle speed | CAN in | CCVS1 / 65265, SPN 84 | CCVS1 / 65265, SPN 84 | CCVS1 / 65265, SPN 84 | Bytes 2-3, 1/256 km/h per bit, 100 ms | Missing = moving for work functions (F47), and = parked for the regeneration inhibit. |
| Current gear | CAN in | ETC2 / 61445, SPN 523 | ETC2 / 61445, SPN 523 | ETC2 / 61445, SPN 523 | Byte 4, offset -125. 7Dh = neutral | Anything but 0, or missing = not neutral. F48 or F47. Halvorsen J3-19 and Tanabe B-16 are not used: no input left. |
| DPF lamp | CAN in | DPFC1 / 64892, SPN 3697 | DPFC1 / 64892, SPN 3697 | DPFC1 / 64892, SPN 3697 | Byte 1 bits 1-3. 000 off, 001 solid, 100 fast blink, 111 not available | Missing 10 s: show "NO DPF DATA". No change of mode. |
| Regeneration status | Not used | SPN 3700, 3702 read not available in log A | SPN 3700, 3702 read not available in log B | Not broadcast | Books list these SPNs but the demo trucks send FFh | Do not use. Halvorsen regeneration is caught by engine speed (F44). |
| Coolant and ambient temperature | CAN in, display only | ET1 / 65262 SPN 110, AMB / 65269 SPN 171 | ET1 / 65262 SPN 110 | ET1 / 65262 SPN 110 | C-41 is used at every Corwin start, hot or cold, so no logic depends on these | Blank on the service page. |
| Engine speed request | CAN out | TSC1 / 0, ID 0C000021 | TSC1 / 0, ID 0C000021 | Not accepted. Do not send | Byte 1 TSC1\_CTL. Bytes 2-3 speed, 0.125 rpm/bit. Bytes 4-8 FFh | Bus-off: ECU drops the request in 100 ms. Treat as F21. E-stop: released. |
| Engine speed lines | Pin out, DO-09, DO-10 | Not brought out | Not brought out | B-4 (RP1), B-5 (RP2) | Battery voltage = on | Line open: engine goes to the other preset or low idle. SPIN-UP then ends in F50. E-stop: both off. |
| PTO clutch | Pin out, DO-01 | PTO solenoid | PTO solenoid | PTO solenoid | 2.0 A. On = engaged | No DI-03 in time = F12. E-stop: off. |
| Low-idle override (remote PTO request) | Pin out, DO-15 | C-41, battery voltage = request | Not used | Not used | On from K1 to PTO off | Open: engine stays at 1,050 rpm in the cold and OTW-015 blocks the PTO (F40). E-stop: off. |
| Regeneration inhibit | CAN or pin out | CM1 / 57344, ID 18E00021, SPN 3695. Must be mapped in the BX-32 | DO-15 to J3-14, battery voltage = inhibit | No input exists. RP1 or RP2 on stops regeneration | CM1 byte 6 bits 1-2: 01 inhibit, 00 release. C-38 is not used: no output left | BX-32 without power: Halvorsen inhibit is lost and a regeneration can start after 60 s. E-stop: inhibit STAYS ON. |
| Hopper door lock | Pin out, DO-14 | SL-2 solenoid | SL-2 solenoid | SL-2 solenoid | 2.0 A. On = bolt pulled back. Off = spring bolts it | No power = bolted. Outside key release for service. E-stop: off (bolted). |
| Hopper door closed | Pin in, DI-05 | Door switch | Door switch | Door switch | On = closed | Open = door open. F42. |
| Hopper door bolted | Pin in, DI-21 | SL-2 contact | SL-2 contact | SL-2 contact | DI-21 set to switch to battery. On = door shut and bolt home | Open = not bolted. F42. |
| PTO confirm | Pin in, DI-03 | Aux pressure 150 psi | Aux pressure 150 psi | Aux pressure 150 psi | On = engaged | Off in an active mode after confirm: F12, DO-01 off, OFF. |
| E-stop loop | Pin in, DI-01 | Loop | Loop | Loop | On = healthy | Open = E-stop. |
| Ignition / engine running | Pin in, DI-02 | As wired today (C-12) | As wired today (J3-6) | As wired today (B-15) | On = ignition | Off in any mode: all outputs off, OFF. |
| STOP buttons | Pin in, DI-17 rear, DI-18 curb | Normally closed | Normally closed | Normally closed | On = not pressed | Open = STOP. |
| Keypad K1 to K8 | CAN in | K1 WORK, K2 resume, K3 STOP, K4 lights, K5 pack now, K6 and K7 none, K8 horn silence | Same | Same | Message as in the 4.6 build | Missing for CAN\_TIMEOUT: STOPPED. |
| Cart clamp, lift stowed, lift top | Pin in, DI-07, DI-08, DI-09 | Same on all | Same on all | Same on all | On = clamped / stowed / at top | DI-07 off blocks raise. DI-08 off blocks STANDBY and packer. DI-09 stuck on blocks raise. |
| Lift levers | Pin in, DI-10 raise, DI-11 lower | Same on all | Same on all | Same on all | On = held. DI-11 held RESUME\_HOLD also resumes from STOPPED | Both on: no motion, no resume. |
| Rotor speed | Pin in, DI-12 | Same on all | Same on all | Same on all | 8 pulses per rev | No pulses: F31 when running. Never used alone to release the door. |
| Packer sensors | Pin in, DI-13, DI-14, DI-15 | Same on all | Same on all | Same on all | Pack level, retracted, extended | DI-14 not on at end of cycle: "PACKER NOT PARKED. CALL SERVICE", lift stays blocked. |
| Rear discharge door | Pin in, DI-06 | Same on all | Same on all | Same on all | On = closed | Off: packer off. |
| Warnings | Pin in, DI-04, DI-16, DI-20 | P1 filter, oil level, dust water | Same | Same | See OTW-122 | Words only. No change of mode. |
| Scanner ready | Pin in, DI-19 | Same on all | Same on all | Same on all | On = ready | Words only: "SCANNER NOT READY". |
| P1 pressure | Analog in, AI-01 | Same on all | Same on all | Same on all | 0.5 to 4.5 V = 0 to 5,000 psi | Below 0.3 V or above 4.7 V: treat as jam pressure unknown, STOPPED, "PRESSURE SENSOR FAULT. CALL SERVICE". |
| Oil temperature | Analog in, AI-02 | Same on all | Same on all | Same on all | Thermistor | Open or short: run WARM-UP for WARMUP\_MAX, then fans as if above FAN\_ON. "OIL SENSOR FAULT. CALL SERVICE". |
| Battery voltage | Analog in, AI-03 | Same on all | Same on all | Same on all | Volts | Below 8 V or above 18 V: show fault, no action. |
| Shredder valves | Pin out, DO-02 load, DO-03 forward, DO-04 reverse | Same on all | Same on all | Same on all | 2.5 / 1.5 / 1.5 A | E-stop: off. All three off in STOPPED, so one stuck valve alone does not turn the rotor. |
| Lift, packer valves | Pin out, DO-05, DO-11, DO-12 | Same on all | Same on all | Same on all | 2.0 / 1.5 / 1.5 A | E-stop: off. |
| Fans, dust pump | Pin out, DO-06, DO-07 | Same on all | Same on all | Same on all | 0.3 A relays. DO-06 runs both fans | E-stop: off. |
| Work lights | Pin out, DO-13 | Same on all | Same on all | Same on all | 0.3 A relay. Taken to include the hopper light (A-04) | E-stop: UNCHANGED. |
| Drive-away alarm | Pin out, DO-08 | Same on all | Same on all | Same on all | 2.0 A | E-stop: stays available. |
| Body status message | CAN out | 65280, ID 18FF0021, 100 ms | Same | Same | D6 = mode codes in the Modes tab (1 to 13). D0 to D5 and D7 as ELEC-2806 | Information only. |
| Green rows are new in this release. |   |   |   |   |   |   |

**Sheet: Legacy disposition**

| Disposition of the 4.6 requirements |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All 78 requirements released in software 4.6. Kept 23, changed 34, merged 10, retired 11. For a retired row the new number is the requirement that now covers the subject or forbids the old behaviour. |   |   |   |   |   |   |
| 4.6 ID | Feature | 4.6 requirement | Chassis | Disposition | New number | Reason |
| PTO-01 | PTO | Keypad key K1 shall request PTO engagement. A second press shall request disengagement. | All | Changed | OTW-001, OTW-003 | K1 now starts and ends the whole of Work Mode, not the PTO alone. CR-01. |
| PTO-02 | PTO | The PTO shall engage only when the interlocks in IL-01 and IL-02 are satisfied. | All | Changed | OTW-012 | Same idea, longer list: parking brake by wire, door bolted, engine speed and no STOP held are added. |
| PTO-03 | PTO | On a PTO request the controller shall request 700 rpm by TSC1 (Corwin, Halvorsen) or release both preset lines (Tanabe). | All | Changed | OTW-013, OTW-014 | A 700 rpm request has no effect on a cold Corwin. Log A: 700 requested, engine held at 1,050. The C-41 output is added. |
| PTO-04 | PTO | The PTO solenoid (DO-01) shall energize 1.0 s after the PTO-03 request. | All | Changed | OTW-015 | A fixed 1.0 s wait engages at whatever speed the engine is at. Replaced by a check of measured speed. |
| PTO-05 | PTO | PTO engagement shall be blocked when engine speed is above 1,200 rpm. | All | Changed | OTW-015, OTW-016, OTW-017 | 1,200 rpm came from the MRS-24. Limits are 900 (Corwin), 1,000 (Halvorsen), 1,000 (Tanabe). Now 850 on all. |
| PTO-06 | PTO | P1 and P2 shall be in bypass during engagement and for 1.0 s after lock-up. | All | Kept | OTW-020 | No change. The engine may ramp during the 1.0 s. |
| PTO-07 | PTO | Aux pressure above 150 psi within 3.0 s of DO-01 shall confirm engagement. If not confirmed, DO-01 shall turn off and fault F12 shall be set. | All | Kept | OTW-018 | 3.0 s covers the slowest lock-up (Tanabe, 2.0 s). No automatic retry is added in a separate row. |
| PTO-08 | PTO | The PTO shall disengage on K1, on ignition off and on E-stop. | All | Merged | OTW-003, OTW-010, OTW-099 | Each way of turning the PTO off now sits in its own mode exit. |
| PTO-09 | PTO | Except on E-stop, the PTO shall disengage only after P1 is in bypass and engine speed is below 1,000 rpm. | All | Changed | OTW-004, OTW-021 | Order and 1,000 rpm kept. A 6 s limit is added so the PTO always comes off, and pump overspeed does not wait. |
| ESC-01 | Engine speed | Engine speed requests shall be sent as TSC1 from source address 0x21 to the engine every 10 ms while a request is active. | Corwin, Halvorsen | Kept | OTW-024 | Meets both books. Both drop the request after 100 ms. |
| ESC-02 | Engine speed | TSC1 override control mode shall be speed control while a request is active and override disabled on release. | Corwin, Halvorsen | Kept | OTW-025, OTW-026 | No change in meaning. Number of release frames given. |
| ESC-03 | Engine speed | TSC1 override priority shall be highest. Speed control conditions shall be left at their default. | Corwin, Halvorsen | Changed | OTW-025 | Priority kept. Default speed control conditions leave Halvorsen in droop: log B shows 1,132 rpm at full feed against 1,285 requested. Halvorsen now sends SPN 696 = 11. |
| ESC-04 | Engine speed | Engine speed on Tanabe shall be selected with DO-09 (RP1) and DO-10 (RP2). Preset 1 = 700, Preset 2 = 1,650, Preset 3 not used. | Tanabe | Changed | OTW-027, OTW-028 | 1,650 rpm is over 78.0 dB(A) and 750 rpm cannot carry the standby load or catch the next cart. New presets 900 / 1,580 / 1,640. |
| ESC-05 | Engine speed | Working speed shall be 1,450 rpm (Corwin), 1,285 rpm (Halvorsen), 1,650 rpm (Tanabe). | All | Changed | OTW-031, OTW-032, OTW-033, OTW-034 | Speeds reset from pump flow and sound data: 1,425 / 1,220 / 1,580. |
| ESC-06 | Engine speed | Rising engine speed requests shall ramp at 250 rpm/s. | Corwin, Halvorsen | Changed | OTW-029 | 250 rpm/s is faster than both books allow (200 Corwin, 125 Halvorsen). Halvorsen also needs at least 100 through 880 to 980 rpm. |
| ESC-07 | Engine speed | The most recent engine speed request from any feature shall be the one sent. | All | Retired | OTW-023 | "Most recent request wins" is why features fight each other. One table, one request. Replaced by the mode table. |
| ESC-08 | Engine speed | If EEC1 is not received for 500 ms the controller shall stop sending TSC1, put P1 and P2 in bypass and set fault F21. | All | Changed | OTW-036 | Kept, and the PTO now comes off too. Without speed data the clutch and pump limits cannot be checked. |
| ESC-09 | Engine speed | Accelerator pedal above 10% shall release the engine speed request. | Corwin, Halvorsen | Retired | OTW-035 | Releasing control on a pedal touch lets the engine run up with the clutch filling. The pedal is now ignored in Work Mode. Brake, gear and speed interlocks end Work Mode instead. |
| AID-01 | Auto idle-down | Idle-down shall start after 90 s with no lift cycle and no shredder load. | All | Changed | OTW-057 | 90 s becomes 45 s, CR-05 rev C. |
| AID-02 | Auto idle-down | Engine speed in idle-down shall be 700 rpm. | All | Changed | OTW-059 | 700 rpm cannot carry the standby load on any chassis, and lets a Corwin shut itself down at 5 min. Now 860 / 865 / 900. |
| AID-03 | Auto idle-down | P1 shall be in bypass and the shredder stopped in idle-down. | All | Merged | OTW-060 | Merged with AID-05 as the STANDBY state. |
| AID-04 | Auto idle-down | Working speed shall be requested when the lift reaches the top limit (DI-09). | All | Changed | OTW-063, OTW-064 | The top limit leaves 1.4 s before paper arrives, and catch-up takes 5.4 to 6.9 s. Trigger moved to the cart clamp. |
| AID-05 | Auto idle-down | The PTO shall stay engaged in idle-down. | All | Merged | OTW-060 | Merged with AID-03. |
| AID-06 | Auto idle-down | Idle-down shall not start while a jam-clear cycle is running. | All | Changed | OTW-058 | Kept, and a packer cycle now also holds off STANDBY. |
| AID-07 | Auto idle-down | There is no limit on time in idle-down. | All | Retired | OTW-066 | CR-07 sets a 10 min limit. |
| LVB-01 | Low-voltage boost | Battery voltage below 12.6 V for 30 s shall request 1,100 rpm. | All | Retired | OTW-023, OTW-059, OTW-061 | The boost repaired a problem made by the 700 rpm idle-down. STANDBY now carries the load by design. No speed request from voltage. |
| LVB-02 | Low-voltage boost | The boost shall end after voltage has been above 13.6 V for 5 min, or after 10 min. | All | Retired | OTW-061 | No boost, so no end to it. |
| LVB-03 | Low-voltage boost | The boost request shall override all other engine speed requests. | All | Retired | OTW-023 | This is the override behind the surging. Seven field tickets. |
| LVB-04 | Low-voltage boost | The boost shall be available whenever the engine runs with the park brake set. | All | Retired | OTW-115 | With the PTO off the load is within idle output once the work lights are off. |
| LVB-05 | Low-voltage boost | On Tanabe the boost shall use Preset 2. | Tanabe | Retired | OTW-023 | Sent Tanabe to 1,650 rpm with nothing running (FS-1338). |
| LVB-06 | Low-voltage boost | The display shall show CHARGING while the boost is active. | All | Changed | OTW-116 | CHARGING goes. A real low-voltage warning takes its place, with what to do next. |
| WU-01 | Warm-up | Hydraulic oil below 50 F shall start warm-up. | All | Changed | OTW-037 | Same 50 F. Now checked after the PTO is confirmed. |
| WU-02 | Warm-up | Engine speed in warm-up shall be 1,100 rpm. | All | Changed | OTW-039 | 1,100 rpm kept on Corwin and Halvorsen, after engagement. Tanabe has no preset to spare and uses 900. |
| WU-03 | Warm-up | Warm-up engine speed shall be requested as soon as the engine is running with the park brake set, before any PTO request. | Corwin, Halvorsen | Retired | OTW-038 | It raised the engine to 1,100 rpm before the clutch engaged. Limit is 900 on Corwin and 1,000 on Halvorsen. The new row forbids it. |
| WU-04 | Warm-up | With the PTO engaged, P1 shall stay in bypass and oil shall circulate until oil reaches 50 F or 5 min has passed. | All | Merged | OTW-040 | Merged with WU-05. 50 F or 5 min unchanged. |
| WU-05 | Warm-up | The shredder shall not start during warm-up. | All | Merged | OTW-040 | Merged with WU-04. |
| WU-06 | Warm-up | The display shall show WARMING UP with the oil temperature. | All | Merged | OTW-118 | Now one of the waiting messages. Words and temperature kept. |
| SHR-01 | Shredder | Key K2 shall start the shredder forward. Key K3 shall stop it. | All | Changed | OTW-041, OTW-069, OTW-080 | The shredder starts by itself after K1. K3 stays as STOP. K2 becomes the keypad way to resume. |
| SHR-02 | Shredder | The shredder shall start only when engine speed is within 25 rpm of the working speed. | All | Kept | OTW-041 | 25 rpm band kept. |
| SHR-03 | Shredder | P1 shall load over 1.0 s at shredder start. | All | Kept | OTW-042 | 1.0 s kept. |
| SHR-04 | Shredder | P1 pressure above 3,000 psi for 0.5 s shall be a jam. | All | Kept | OTW-047 | 3,000 psi for 0.5 s kept. Relief is 3,200. |
| SHR-05 | Shredder | On a jam the shredder shall reverse for 2.0 s and then run forward. After three jams in 60 s it shall stop and set fault F30. | All | Kept | OTW-048, OTW-049 | Split into two rows. |
| SHR-06 | Shredder | P1 shall go to bypass within 100 ms of a STOP key press. | All | Changed | OTW-069, OTW-070 | 100 ms kept. Rear and curb STOP buttons were never in the 4.6 set. CR-14. |
| SHR-07 | Shredder | Rotor speed shall be measured by the proximity sensor on DI-12, 8 pulses per revolution. | All | Kept | OTW-044 | Kept, with a stated time to zero. No longer trusted alone to say the rotor has stopped. |
| SHR-08 | Shredder | The oil cooler fans (DO-06) shall run whenever the PTO is engaged. | All | Changed | OTW-053, OTW-054, OTW-055 | Two fans are 24 A. Running them in STANDBY needs 976 to 1,036 rpm, and the limit is 950. |
| SHR-09 | Shredder | Oil above 190 F shall stop the shredder and set fault F33. | All | Changed | OTW-051, OTW-052 | 190 F kept. A COOLING mode is added so the fans get power and the truck recovers by itself. |
| SHR-10 | Shredder | Rotor speed below 70 rpm for 3 s with P1 loaded and pressure under 3,000 psi shall set fault F31 (low speed). | All | Kept | OTW-050 | No change. |
| SHR-11 | Shredder | Dust suppression (DO-07) shall run while the shredder runs. | All | Kept | OTW-056 | No change. |
| GD-01 | Access door | The shredder shall start only with the hopper access door closed (DI-05). | All | Changed | OTW-043 | Needs the bolt home as well as the door closed. |
| GD-02 | Access door | Opening the hopper access door shall put P1 in bypass. | All | Changed | OTW-071, OTW-072, OTW-077 | Bypass on opening is too late: the door opens in under 0.5 s and the rotor can turn for 3.42 s. The bolt now holds the door until the rotor is at rest. |
| GD-03 | Access door | The display shall show ROTOR STOPPED, OK TO OPEN when DI-12 reads 0 rpm. | All | Changed | OTW-073, OTW-078 | The sensor has read 0 with the rotor turning (TR-2644 run 9, FS-1206, FS-1356). Words now need the timer and the lock. |
| GD-04 | Access door | If the shredder was running when the door opened, it shall restart 2 s after the door closes. | All | Retired | OTW-079, OTW-080 | Starting cutters because a door closed is not acceptable (FS-1307). Conflicts with CR-10. Deviation asked on CR-12. |
| GD-05 | Access door | The rear discharge door shall be closed (DI-06) for the packer to run. | All | Kept | OTW-091 | No change. |
| LFT-01 | Cart lift | The lift shall raise only with the cart clamp closed (DI-07). | All | Kept | OTW-083 | No change. |
| LFT-02 | Cart lift | The lift shall raise only with the PTO engaged and P2 off bypass. | All | Merged | OTW-084 | Merged with LFT-03. |
| LFT-03 | Cart lift | The lift may raise in working mode or idle-down. | All | Merged | OTW-084, OTW-085 | Merged with LFT-02. Raise is also open in SPIN-UP, and lower in STOPPED so a cart can come down. |
| LFT-04 | Cart lift | The lift shall stop at the top limit (DI-09) and at the stowed limit (DI-08). | All | Kept | OTW-086 | No change. |

… (21 more rows in the original file)

**Sheet: Decisions**

| Decisions: conflicts found, choice made, what was rejected, who has to agree |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Four are open with Olentangy (orange): D-06, D-12, D-13, D-14. The rest are ours. Values are Corwin / Halvorsen / Tanabe. |   |   |   |   |   |   |   |
| No. | Conflict | Evidence | Choice | Rejected, and why | Who has to agree | Status | Requirements |
| D-01 | PTO engages too fast on cold Corwins. The engine holds 1,050 rpm below 40 F and the clutch limit is 900. | CAN log A: 700 requested, 1,050 held, DO-01 on at 1,050. BBR-27 6.4, 7.1. Seven clutch tickets: all Corwin, all December to February, all before 07:15. Three blame the driver's foot. | DO-15 drives pin C-41 from K1 to PTO off, which drops low idle to 700. DO-01 then waits for measured speed at or below 850. | (a) Ask for 700 by TSC1 alone: no effect below the active idle target. (b) Hold C-41 on all the time: defeats an emissions calibration when not working. (c) A dealer setting: there is none. | Austin Vega, Zachary Estrada | Internal. Decided. | OTW-014, OTW-015, OTW-016, OTW-017 |
| D-02 | Warm-up speeds the engine up to 1,100 rpm before the clutch engages. | WU-03 against BBR-27 7.1 and VIG-4300 4.1. Log A: the 1,100 request comes back 0.1 s before lock-up is confirmed. | Engage first at or below 850, then warm the oil. | Warm first, then slow down, engage and speed up again: longer, and gains nothing, as the pump only heats oil when it turns. | Kai Martinez | Internal. Decided. | OTW-037, OTW-038, OTW-039 |
| D-03 | Four features each request engine speed and the latest one wins. Boost overrides all. | ESC-07, LVB-03, WU-03, AID-02. Seven surging tickets on all three chassis. | One table sets engine speed by mode. Nothing else may ask. | A priority ranking between features: still lets speed change for reasons the driver cannot see. | Austin Vega | Internal. Decided. | OTW-023 |
| D-04 | Working speeds in 4.6 do not match the pump data. | Calcs A. 60 gpm at 180 F needs 1,409 / 1,208 / 1,617 rpm. | 1,425 Corwin and 1,220 Halvorsen: the least that still gives 4,200 lb/h at the bottom of the speed tolerance. Tanabe: see D-06. | Keep 1,450 / 1,285: more fuel and noise for nothing (CR-08). | Kai Martinez | Internal. Decided. | OTW-031, OTW-033 |
| D-05 | Halvorsen loses 12% of its speed under load, so shreds about 3,930 lb/h, not 4,200. | Log B: 1,285 requested, 1,132 at full feed, rotor 110 rpm. VIG-4300 3.2. Five "slow when full" tickets, relief valves changed for nothing. | Send SPN 696 = 11 in TSC1 (byte 1 = CD). The ECU then holds speed within 10 rpm. | Ask for a higher speed to allow for droop: 1,372 rpm empty is above the 2,100 rpm pump limit. | Austin Vega. Svetlana King to confirm on D-043: no log exists with this setting. | Internal. Decided. Needs a truck test. | OTW-025, OTW-032 |
| D-06 | Tanabe cannot give 4,200 lb/h and stay within 78.0 dB(A). | 4,200 lb/h needs 1,617 rpm. 78.0 dB(A) is reached at 1,600 rpm (TR-2639). CR-04 is M, CR-03 is C. | Work at 1,580 rpm at all hours and all sites. 4,104 lb/h and 77.8 dB(A). Short by 96 lb/h (2.3%) on 5 trucks. That is about 1 min per ton against the faster setting. | (a) 1,600 rpm: no room for the 15 rpm tolerance. (b) 1,640 rpm by day, 1,580 at night by the clock: the truck cannot tell a Quiet site, and one stop in five is one. (c) A driver key for Quiet sites: a permit breach if forgotten, and against CR-20.<br>FALLBACK if Olentangy will not accept all hours: … | Maxine Sanders, in writing, before software release | OPEN: customer deviation on CR-03 | OTW-028, OTW-031, OTW-033, OTW-034 |
| D-07 | Standby speed is squeezed from four sides. | CR-05: 950 max. ELEC-2806: alternator at least 110% of load. BBR-27 6.5: Corwin shuts down if the target is below 850. VIG-4300 3.3: no steady running 880 to 980. CR-06: ready in 7.4 s. | 860 Corwin, 865 Halvorsen, 900 Tanabe. | One speed for all three: 850 to 869 suits Corwin and Halvorsen, but Tanabe at 865 leaves only 0.2 s in hand before paper arrives. | Zachary Estrada, Kai Martinez | Internal. Decided. | OTW-059, OTW-061, OTW-064, OTW-068 |
| D-08 | Cooler fans and alternator in STANDBY. Fans (24 A) are needed above 150 F oil, but with them and the night lights no truck makes 110% below 950 rpm. | Calcs C: fans on needs 976 / 1,036 / 978 rpm. | In STANDBY the fans run only when the work lights are off (21 A saved). With lights on they stay off, for 10 min at most. HYD-2811 says the tank sheds the standby heat by itself up to 150 F, and hotter oil sheds more. Fans come back as soon as shredding starts. COOLING mode is the backstop at 190 F. | (a) Fans always on with PTO (4.6): discharges the battery. (b) Switch off lights: CR-15. (c) Run over 950 rpm: CR-05. (d) Short fan bursts: battery falls in each one, CR-17. | Kai Martinez to confirm the heat reading. Svetlana King to test. | Internal. Decided, needs Kai's agreement. | OTW-051, OTW-054, OTW-055, OTW-061 |
| D-09 | Low-voltage boost makes the surging, and on Tanabe jumps to shredding speed. | 700 rpm idle-down gives 98 / 84.5 / 115 A (hot) against a 126 / 128 / 133 A load, so voltage falls, boost starts, voltage recovers, boost ends. | Boost removed. STANDBY carries the load. A plain warning replaces it. | Keep the boost as a back-up: it would hide an alternator fault and break D-03. | Roger Sullivan | Internal. Decided. | OTW-023, OTW-115, OTW-116 |
| D-10 | 4.6 starts catch-up when the lift is at the top, 1.0 to 1.4 s before paper arrives. | HYD-2811 Lift timing. Catch-up takes 5.4 / 5.5 / 6.9 s (Calcs D). | Start on the cart clamp (DI-07), 7.4 s before paper. | (a) Lift leaving stowed: loses 0.5 s, which Tanabe cannot spare. (b) Keep the rotor turning: more noise, fuel and battery load. | Kai Martinez | Internal. Decided. | OTW-063, OTW-064, OTW-065 |
| D-11 | The door opens in under 0.5 s and the rotor can turn for 3.42 s. | TR-2644. The proximity sensor read 0 with the rotor turning in run 9, FS-1206 and FS-1356 (driver opened on OK TO OPEN). | SL-2 bolt holds the door. Released by a 4.5 s timer, and by the sensor as well. Either alone is not enough. | (a) Release on sensor 0 rpm: already failed three times. (b) Longer timer: misses CR-11. (c) Door switch only: no protection for 3 s. | Kai Martinez, Svetlana King. TR-2644 was one Corwin only, so repeat on D-043 and D-044. | Internal. Decided. | OTW-071, OTW-072, OTW-073, OTW-074, OTW-078 |
| D-12 | Olentangy wants the shredder to restart by itself when the door closes (CR-12). That can start cutters on a person (CR-10). | FS-1307: shredder started when a helper leaned on the door. CR-10 is M, CR-12 is C. | No motion from the door. After the door is closed and bolted the driver holds the lift lower lever for 1 s at the lift. K2 does the same at the keypad. | (a) Timed restart with a warning: still starts without anyone deciding to. (b) Restart on the next cart clamp: same objection after a jam. (c) Added button: no input left, hardware locked. | Maxine Sanders, in writing, before software release | OPEN: customer deviation on CR-12 | OTW-079, OTW-080 |
| D-13 | No regeneration on customer property (CR-13), but no blocked DPFs (CR-16). | SB-25-07 told drivers to leave the Halvorsen switch ON. P1 failures stopped (four before, none after). Eight blocked-DPF tickets followed. On Corwin, regeneration can start while shredding above 1,100 rpm. | Controller blocks regeneration when parked or below 20 mph and frees it on the road. DEPOT REGEN covers trucks that do not see the interstate. | (a) Block only in Work Mode: Halvorsen starts one 60 s after the brake is set, before K1 or after the end. (b) Leave it to the switch: that is today's problem. (c) Never block: breaks CR-13 and overspeeds P1 (1,500 rpm x 1.54 = 2,310). | Maxine Sanders: depot regen routine and staff. Roger Sullivan: withdraw SB-25-07 for these trucks. | OPEN: customer agreement needed | OTW-009, OTW-102, OTW-103, OTW-110, OTW-111, OTW-112, OTW-113 |
| D-14 | Tanabe has no regeneration inhibit input. | EMM C-5.2. Automatic regeneration in travel only. The driver can start one by dash switch with the PTO off. Lamp on means about 3 engine hours. | RP1 or RP2 on blocks it through Work Mode. Outside Work Mode: a written driver rule. Display counts down the 3 h. | Hold RP1 on whenever parked: idles at 900, stops the 5 min idle stop working, and breaks CR-07 "normal idle". Offered to Olentangy if a rule is not enough. | Maxine Sanders: CR-13 is mandatory, so she must say whether a rule satisfies it. | OPEN: customer agreement needed | OTW-107, OTW-108, OTW-109 |
| D-15 | Tanabe parking brake is not on CAN, and 4.6 treats "not available" as fine. | Log C: SPN 70 = 11 throughout, shredder ran. FS-1314, FS-1389. | Wire the brake switch to DI-22 on all three chassis. Corwin and Halvorsen also need CAN to agree. | (a) Order option 43K: chassis orders are locked. (b) Use the wire on Tanabe only: CR-19, and Corwin and Halvorsen gain a cross-check. | Zachary Estrada | Internal. Decided. | OTW-092, OTW-093, OTW-100 |
| D-16 | Two spare inputs and two spare outputs, and more uses than pins. | ELEC-2806 I-O. No expansion module fits (Brightwell item 3). | DI-21 bolt contact, DI-22 parking brake, DO-14 bolt, on all. DO-15: C-41 on Corwin, J3-14 on Halvorsen, unused on Tanabe. Corwin regeneration inhibit goes by CM1 instead of C-38. | (a) C-38 by wire on Corwin: leaves no output for C-41, which has no CAN equivalent. (b) CM1 on Halvorsen: not supported. (c) Neutral by wire: CAN already gives it on all three. | Austin Vega (CM1 must be mapped), Zachary Estrada (links in the chassis interface box) | Internal. Decided. All spares used. | OTW-014, OTW-043, OTW-072, OTW-092, OTW-104, OTW-105 |
| D-17 | "E-stop turns off all outputs" would also drop the lights and the Halvorsen regeneration inhibit. | IL-04. VIG-4300 5.1: regeneration 60 s after inhibit is lost with brake set. CR-13 and CR-15. | Motion, PTO and lock coil off. Lights, alarm and DO-15 on Halvorsen stay. | All off: starts a hot exhaust at a customer site after an emergency. | Zachary Estrada to check drawing E-1107. If the hard-wired loop cuts DO-13 or DO-15, the wiring needs a change. | Internal. Check before coding. | OTW-099 |
| D-18 | Ramp rates are over the book limits. | ESC-06: 250. BBR-27: 200. VIG-4300: 125, and 100 or more through 880 to 980. | 190 Corwin, 115 Halvorsen. Tanabe fixed at 150. | One rate for both: 100 to 125 suits both books but slows the Corwin start by 2.5 s for no gain. | Austin Vega | Internal. Decided. | OTW-029, OTW-030 |
| D-19 | The pedal releases the speed request in 4.6. | ESC-09, against BBR-27 6.2.5. | Pedal ignored in Work Mode. Parking brake, gear and movement end it. | Keep it: lets the engine run up on a filling clutch, and on Halvorsen past the pump limit. | Austin Vega | Internal. Decided. | OTW-021, OTW-035 |
| D-20 | "Moves" in CR-09 against 2 mph in 4.6. | IL-03. FS-1314: truck crept 3 ft. | 0.5 mph for 0.2 s. | Any reading above 0: one bad message would end Work Mode. | Svetlana King | Internal. Decided. | OTW-094 |
| D-21 | The books list regeneration status signals that the trucks do not send. | DPFC1 bytes 2 to 8 are FFh on all three logs. Zach confirms the order is built the same. | Use only the lamp (SPN 3697) and engine speed. | Use SPN 3702 to find a dash switch left on: would never report. | Austin Vega | Internal. Decided. | OTW-021, OTW-108, OTW-113 |
| D-22 | Work lights with the PTO off drain a Halvorsen at idle. | Calcs C: 84.5 A against 99 A. | Lights go off 110 s after the PTO goes off, or after the last K4 press. | Leave on: flat battery. Off at once: driver in the dark. | Zachary Estrada | Internal. Decided. Tell Maxine as information. | OTW-114, OTW-115 |
| D-23 | Packer and lift share P2, so a pack cycle could delay a cart and break CR-06. | PKR-01, PKR-02. | A pack cycle starts only with no cart clamped and the lift stowed. | Give the lift priority part way through a pack: leaves the packer out. | Kai Martinez | Internal. Decided. | OTW-089, OTW-090 |

**Sheet: Customer trace**

| Olentangy requirements OSS-FR-26-04 rev C: where each one landed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Added to the six ENG-STD-012 tabs. Requirement wording is shortened, the customer document governs. M mandatory, C contract, D desired. Orange rows need something from Olentangy. |   |   |   |   |   |   |
| No. | Class | Requirement (short) | Result | How, and the numbers | Needed from Olentangy | OTW numbers |
| CR-01 | C | One key starts and stops Work Mode. The truck does the rest. | Met | K1 starts and ends Work Mode. Shredder starts by itself. | - | OTW-001, OTW-003, OTW-023, OTW-041 |
| CR-02 | C | Key press to shredder ready in 15 s or less, oil at 50 F or above, any time of year. | Met | Calculated 10.5 s Corwin (cold day), 8.6 s Halvorsen, 10.4 s Tanabe. Below 50 F oil, warm-up of up to 5 min comes first. | - | OTW-002, OTW-014 |
| CR-03 | C | At least 4,200 lb/h at full feed, oil at operating temperature. | Met on 19 trucks. Deviation on 5 Tanabe | Corwin 4,249 lb/h, Halvorsen 4,244 lb/h. Tanabe 4,104 lb/h: 96 lb/h (2.3%) short at all hours, because the pump speed that gives 4,200 lb/h is louder than CR-04 allows. | Approve in writing before software release. | OTW-028, OTW-031, OTW-032, OTW-033 |
| CR-04 | M | No more than 78.0 dB(A) at 25 ft, 7 p.m. to 7 a.m. anywhere and at all hours at Quiet sites. | Met | At the top of the speed tolerance: Corwin 76.9, Halvorsen 75.6, Tanabe 77.9 dB(A). Met at all hours and all sites, so the driver sets nothing. | - | OTW-031, OTW-034 |
| CR-05 | C | Standby after 45 s with no cart. Engine no more than 950 rpm. | Met | 45 s. Corwin 860, Halvorsen 865, Tanabe 900 rpm. If paper is still feeding at 45 s, the truck finishes it first. | - | OTW-057, OTW-058, OTW-059 |
| CR-06 | C | Shredder at working speed when the first paper reaches the hopper. No waiting, no extra press. | Met | Starts on the cart clamp. Ready in 5.4 to 6.9 s. First paper at 7.4 s at the earliest. | - | OTW-063, OTW-064, OTW-065, OTW-089 |
| CR-07 | C | After 10 min in Standby: PTO off, normal idle. No engine shutdown before then. | Met | Ends at 10 min. Engine does not shut down before then. After Work Mode ends, the manufacturers' own 5-min idle shutdown is active again. | - | OTW-006, OTW-066, OTW-067, OTW-068 |
| CR-08 | D | Engine speed no higher than it needs to be. | Met as far as other items allow | Working speeds are the lowest that give the rate. Below 4.6 on all three. | - | OTW-031, OTW-059 |
| CR-09 | M | No work unless the parking brake is confirmed set. Stops if it is released or the truck moves. | Met | Brake proved by wire on all trucks, and by CAN as well on Corwin and Halvorsen. Work stops on brake release or 0.5 mph. | - | OTW-012, OTW-092, OTW-093, OTW-094, OTW-096, OTW-098, OTW-100 |
| CR-10 | M | Nobody can reach the cutters while they are turning. | Met, with key control | Hopper door is bolted until 4.5 s after STOP. Longest measured rundown is 3.42 s. | Keep the key for the outside lock release with service staff, not in the cab. | OTW-043, OTW-044, OTW-071, OTW-072, OTW-073, OTW-077, OTW-078, OTW-079, OTW-081 |
| CR-11 | C | Hopper door can be opened within 5.0 s of STOP. | Met | Door free at 4.5 s. | - | OTW-070, OTW-072, OTW-074, OTW-075 |
| CR-12 | C | After a jam is cleared and the door closed, the shredder restarts by itself. No walk to the keypad. | Deviation on all 24 | The shredder does not start because the door closed. The driver holds the lift lower lever for 1 s at the lift. No walk to the keypad. | Approve in writing before software release. | OTW-079, OTW-080 |
| CR-13 | M | No DPF regeneration on customer property. | Met on Corwin and Halvorsen. Tanabe needs a driver rule | Corwin and Halvorsen: blocked whenever parked or below 20 mph. Tanabe: cannot run in Work Mode, and never starts by itself when parked, but has no input to block the dash switch or a regeneration already running as the truck drives in. | Issue a written rule: Tanabe dash regen switch is used at the depot only. Confirm this satisfies the safety policy. | OTW-099, OTW-102, OTW-104, OTW-105, OTW-106, OTW-107, OTW-110 |
| CR-14 | M | E-stop and both STOP buttons work in every mode. | Met | K3, rear and curb STOP and E-stop act in all 13 modes. A cut wire acts as a press. | - | OTW-011, OTW-069, OTW-070, OTW-099 |
| CR-15 | M | Work lights, hopper light, cameras and scanner stay on in Standby. | Met | Nothing is switched off in STANDBY but the cooler fans and the shredder. | - | OTW-062, OTW-099, OTW-114 |
| CR-16 | C | No truck derated or towed for a blocked DPF. | Met only with depot regen | Regeneration is free on the road above 25 mph. City routes average 22 mph and it needs about 20 min at 40 mph, so the Columbus to Dayton runs and a depot regen do the rest. | Agree to run a depot regen (20 to 45 min) the night the DPF message shows. Tanabe: within about 3 engine hours of the message. | OTW-103, OTW-108, OTW-109, OTW-110, OTW-111, OTW-112, OTW-113 |
| CR-17 | C | No dead batteries. Voltage does not fall in Standby. | Met | Hot alternator output in STANDBY with night loads is 120% (Corwin), 114% (Halvorsen), 126% (Tanabe) of the load. | - | OTW-054, OTW-055, OTW-059, OTW-061, OTW-115, OTW-116 |
| CR-18 | C | PTO clutch lasts 8,000 hours. | Met by analysis | All seven clutches were Corwins, December to February, before 07:15. The engine was above the 900 rpm engagement limit. It now engages at 850 or less, always. 8,000 h cannot be tested before delivery. | - | OTW-014, OTW-015, OTW-017, OTW-022, OTW-029, OTW-035, OTW-038 |
| CR-19 | C | Same keys, words and sequence on all three chassis. | Met | One sequence. Only the numbers behind it differ. | - | OTW-007, OTW-008 |
| CR-20 | C | No added dash switches, nothing that depends on remembering one. | Met | No switch added. The Halvorsen dash inhibit switch is no longer used. | Withdraw the "leave the switch ON" instruction when the new trucks arrive. | OTW-009, OTW-102, OTW-113 |
| CR-21 | C | Faults in plain words with what to do next. | Met | Words first, then what to do, then the code. | - | OTW-117, OTW-122 |
| CR-22 | C | Each session logged: start, end, carts, Standby time, faults. | Met | All five items stored per session. | - | OTW-088, OTW-123, OTW-124 |
| CR-23 | D | Display says why the truck is waiting. | Met | See Waiting messages in the Modes tab. | - | OTW-067, OTW-118 |
| CR-24 | D | Service can run each function singly from a protected page. | Met | PIN page. Interlocks stay active. | - | OTW-120, OTW-121 |

**Sheet: Dealer and assumptions**

| Dealer settings and assumptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Added to the six ENG-STD-012 tabs. Dealers set programmable items free of charge until the trucks leave them in mid-February 2027. |   |   |   |   |   |   |
| Dealer settings |   |   |   |   |   |   |
| Chassis | Trucks | Item | Set to | Note | Today | Proof |
| Tanabe FX260 | 5 | Preset 1 (RP1) | 900 rpm | Dealer programs. Books say no charge before delivery (EMM C-4.1). | D-044 is at 750 | Dealer print-out per truck |
| Tanabe FX260 | 5 | Preset 2 (RP2) | 1,580 rpm | As above | D-044 is at 1,650 | Dealer print-out per truck |
| Tanabe FX260 | 5 | Preset 3 (RP1 + RP2) | 1,640 rpm | As above. Not used by the software. Set now because it cannot be changed in service. | Not used | Dealer print-out per truck |
| Halvorsen 4300 | 8 | None to program | - | Governor choice is in our TSC1 message (VIG-4300 3.2). | - | - |
| Halvorsen 4300 | 8 | Dash regen inhibit switch | OFF at handover | Not a setting. Check at delivery inspection and leave OFF. Remove any SB-25-07 label. | ON under SB-25-07 | Delivery inspection sheet |
| Corwin C650 | 11 | None to program | - | Cold idle and idle shutdown have no dealer setting (BBR-27 6.4.1, 6.5.1). Handled by C-41 and by standby speed. | - | - |
| Assumptions made to keep going |   |   |   |   |   |   |
| No. | Assumption | If it is wrong | Who can confirm |   |   |   |
| A-01 | "Ready" means rotor at 105 rpm or more, not just engine at speed. | CR-02 and CR-06 become harder, not easier, to pass. | None |   |   |   |
| A-02 | First paper reaches the hopper 7.4 s after the cart clamp closes: the shortest of 12 cycles on D-041, used for all chassis. | A faster lift would cut the margin, smallest on Tanabe (0.5 s). | Svetlana King: time the lift on D-043 and D-044 |   |   |   |
| A-03 | Rotor rundown on Halvorsen and Tanabe matches TR-2644 (Corwin only). Same pump, motor and rotor. | LOCK\_TIME would have to rise, toward the 5.0 s limit. | Svetlana King: repeat TR-2644 on D-043 and D-044 |   |   |   |
| A-04 | DO-13 feeds the hopper light as well as the seven work lights. ELEC-2806 gives the hopper light no output. | If it is fed from ignition, it stays on and the Halvorsen margin with fans on is 110.4%, still enough. | Zachary Estrada |   |   |   |
| A-05 | The SL-2 coil can be held on for 10 min. ELEC-2806 has no line for its 2.0 A. It is added in Calcs C. | UNLOCK\_MAX would be shortened. | Austin Vega to ask Brightwell |   |   |   |

… (the rest is in the original file)
