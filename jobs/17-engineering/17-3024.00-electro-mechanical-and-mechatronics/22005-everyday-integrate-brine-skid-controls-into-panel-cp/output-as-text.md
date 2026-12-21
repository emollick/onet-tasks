# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BMS-20\_CP-2\_Integration.xlsx

[Open the file](output/BMS-20_CP-2_Integration.xlsx) · Excel workbook, 45 KB

**Sheet: 1 IO Assignment**

| BMS-20 into CP-2: I/O assignment |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Panel basis: CP-2 as found 24 Feb 2026. Design basis: BMS-20 Rev B with every change on tab 6 already made. Standard: CS-04 Rev 5. No card is added and no group common is changed. |   |   |   |   |   |   |   |   |   |
| Field power: digital inputs from FU-1, 24 VDC outputs from FU-3, instruments and loops from FU-4. "0 V" is the PS-2 common. Land on the points shown even where an old cable or label is found there. |   |   |   |   |   |   |   |   |   |
| Device tag | Service | Signal | Slot | Point | Module tag | PLC tag | Wire no. | Wiring note (power, common, contact) | What ON means |
| Digital inputs, PNP and dry contact. 1769-IQ16, slots 1 and 2 |   |   |   |   |   |   |   |   |   |
| LSLL-20 | T-20 low-low level, P-21 dry-run | DI, 3-wire PNP | 1 | 6 | Local:1:I.Data.6 | BMS\_LSLL20\_DI | I1-06 | Fork + to +24 V (FU-1), fork - to 0 V, PNP output to IN 6. DC COM 1 stays at 0 V. Set the DIP switch to ON WHEN WET. | Fork wet: level above 4 in. Healthy. (Comment 7) |
| LSHH-20 | T-20 high-high level | DI, 3-wire PNP | 1 | 7 | Local:1:I.Data.7 | BMS\_LSHH20\_DI | I1-07 | Fork + to +24 V (FU-1), fork - to 0 V, PNP output to IN 7. DC COM 1 stays at 0 V. Set the DIP switch to ON WHEN DRY. This is the opposite setting to LSLL-20. | Fork dry: level below 60 in. Healthy. |
| PSL-20 | Skid instrument air | DI, dry contact | 1 | 13 | Local:1:I.Data.13 | BMS\_PSL20\_DI | I1-13 | +24 V (FU-1) to switch common. Contact that is closed at 70 psig and above to IN 13. DC COM 2 stays at 0 V. | Air at 70 psig or above. Healthy. |
| ZS-20 | T-20 lid closed | DI, dry contact, pole 2 | 1 | 14 | Local:1:I.Data.14 | BMS\_ZS20\_DI | I1-14 | +24 V (FU-1) through ZS-20 pole 2 to IN 14. DC COM 2 stays at 0 V. Pole 1 is 120 VAC in the M-21 coil circuit; keep the two poles apart. | Lid shut. Healthy. |
| FQ-21 | Fill header flow, batch pulse | DI, passive opto pulse | 1 | 15 | Local:1:I.Data.15 | BMS\_FQ21\_DI | I1-15 | +24 V (FU-1) to FIT-21 pulse +, pulse - to IN 15 (wired as PNP). DC COM 2 stays at 0 V. Shielded pair, shield grounded at CP-2 only. Set the meter to 10 pulses/gal, 50% duty. | One pulse = 0.1 gal. Count OFF-to-ON edges. (Comment 8) |
| M-21-RUN | Mixer running | DI, dry contact, N.O. | 2 | 3 | Local:2:I.Data.3 | BMS\_M21RUN\_DI | I2-03 | +24 V (FU-1) through M-21 contactor aux 13-14 to IN 3. DC COM 1 stays at 0 V. Use new cable, not the old PE-08 cable capped in the duct. | Contactor is in. |
| M-21-OL | Mixer overload healthy | DI, dry contact, N.C. | 2 | 4 | Local:2:I.Data.4 | BMS\_M21OL\_DI | I2-04 | +24 V (FU-1) through the N.C. overload aux block to IN 4. DC COM 1 stays at 0 V. Contact 95-96 is separate, in the 120 VAC coil circuit. | Overload not tripped. Healthy. |
| HS-20A | Start / reset, green | DI, pushbutton, N.O. | 2 | 5 | Local:2:I.Data.5 | BMS\_HS20A\_DI | I2-05 | +24 V (FU-1) through the N.O. contact to IN 5. DC COM 1 stays at 0 V. | Button pressed. |
| HS-20B | Stop, red | DI, pushbutton, N.C. | 2 | 6 | Local:2:I.Data.6 | BMS\_HS20B\_DI | I2-06 | +24 V (FU-1) through the N.C. contact to IN 6. DC COM 1 stays at 0 V. | Button not pressed. Healthy. |
| Digital inputs, NPN. 1769-IQ16, slot 2, DC COM 2 group only (common at +24 V) |   |   |   |   |   |   |   |   |   |
| ZSO-24 | XV-24 outlet valve open | DI, 3-wire NPN | 2 | 12 | Local:2:I.Data.12 | BMS\_ZSO24\_DI | I2-12 | Feedback head + to +24 V (FU-1), head - to 0 V, NPN output to IN 12. DC COM 2 stays at +24 V. The output pulls the input to 0 V. | Valve fully open. (Comment 9) |
| ZSC-24 | XV-24 outlet valve closed | DI, 3-wire NPN | 2 | 13 | Local:2:I.Data.13 | BMS\_ZSC24\_DI | I2-13 | Feedback head + to +24 V (FU-1), head - to 0 V, NPN output to IN 13. DC COM 2 stays at +24 V. The output pulls the input to 0 V. | Valve fully closed. (Comment 9) |
| 24 VDC outputs. 1769-OB16, slot 3 (source output, fed from FU-3) |   |   |   |   |   |   |   |   |   |
| SV-21 | XV-21 city water | DO, 24 VDC coil, 6.0 W | 3 | 6 | Local:3:O.Data.6 | BMS\_SV21\_DO | O3-06 | OUT 6 to solenoid +, solenoid - to 0 V. Output switches +24 V from FU-3. | Open. |
| SV-22 | XV-22 saturated brine | DO, 24 VDC coil, 6.0 W | 3 | 7 | Local:3:O.Data.7 | BMS\_SV22\_DO | O3-07 | OUT 7 to solenoid +, solenoid - to 0 V. Output switches +24 V from FU-3. | Open. Runs with BR-20. |
| SV-23 | XV-23 vinegar | DO, 24 VDC coil, 6.0 W | 3 | 9 | Local:3:O.Data.9 | BMS\_SV23\_DO | O3-09 | OUT 9 to solenoid +, solenoid - to 0 V. Output switches +24 V from FU-3. | Open. Runs with SV-25. |
| SV-24 | XV-24 T-20 outlet | DO, 24 VDC coil, 6.0 W | 3 | 10 | Local:3:O.Data.10 | BMS\_SV24\_DO | O3-10 | OUT 10 to solenoid +, solenoid - to 0 V. Output switches +24 V from FU-3. Skip OUT 11: that output is dead. | Open. |
| SV-25 | Air to vinegar pump P-23 | DO, 24 VDC coil, 6.0 W | 3 | 12 | Local:3:O.Data.12 | BMS\_SV25\_DO | O3-12 | OUT 12 to solenoid +, solenoid - to 0 V. Output switches +24 V from FU-3. | P-23 runs. Runs with SV-23. |
| PL-20 | Batch released light, green | DO, 24 VDC LED, 20 mA | 3 | 13 | Local:3:O.Data.13 | BMS\_PL20\_DO | O3-13 | OUT 13 to light +, light - to 0 V. Output switches +24 V from FU-3. | Batch is released. |
| YA-20 | Skid alarm beacon, amber | DO, 24 VDC LED, 120 mA | 3 | 14 | Local:3:O.Data.14 | BMS\_YA20\_DO | O3-14 | OUT 14 to beacon +, beacon - to 0 V. Output switches +24 V from FU-3. | Alarm. Off at HS-20A once the cause has cleared. |
| Relay outputs. 1769-OW8I, slot 4 (each point has its own common) |   |   |   |   |   |   |   |   |   |
| M-21 | Mixer contactor coil | DO, relay, 120 VAC, 60 VA | 4 | 2 | Local:4:O.Data.2 | BMS\_M21\_DO | O4-02 | 120 VAC side of the card. ZS-20 pole 1 returns to the point 2 common; point 2 N.O. goes to overload 95. Do not jumper this common to points 0, 1 or 3. Full circuit is in the hardwired table below. | Contactor called. |
| BR-20 | Saturated brine request to SB-1 | DO, relay, dry contact | 4 | 6 | Local:4:O.Data.6 | BMS\_BR20\_DO | O4-06 | Low-voltage side of the card. Two wires to panel SB-1: SB-1 24 VDC to the point 6 common, point 6 N.O. back to the SB-1 request input. Add no CP-2 supply to this pair. It stays live with CP-2 off. (Comment 17) | Brine wanted. |
| Analog inputs, 4-20 mA. 1769-IF8, slot 5 (card stays as set: 4-20 mA, engineering units) |   |   |   |   |   |   |   |   |   |
| LIT-20 | T-20 level | AI, 4-20 mA, 2-wire | 5 | 3 | Local:5:I.Ch3Data | BMS\_LIT20\_Raw | A5-03 | 2-wire loop: +24 V (FU-4) to transmitter +, transmitter - to channel 3 current input +. Channel 3 input - to 0 V. Shielded pair, shield grounded at CP-2 only. | Scaled tag BMS\_LIT20\_EU, gal |
| TIT-20 | T-20 temperature | AI, 4-20 mA, 2-wire | 5 | 5 | Local:5:I.Ch5Data | BMS\_TIT20\_Raw | A5-05 | 2-wire loop: +24 V (FU-4) to transmitter +, transmitter - to channel 5 current input +. Channel 5 input - to 0 V. Shielded pair, shield grounded at CP-2 only. | Scaled tag BMS\_TIT20\_EU, degF |
| AIT-20 | T-20 conductivity | AI, 4-20 mA, 4-wire active | 5 | 6 | Local:5:I.Ch6Data | BMS\_AIT20\_Raw | A5-06 | Transmitter output + and - straight to channel 6 current input + and -. No loop supply in series. Transmitter power is separate: +24 V (FU-4) and 0 V, 5.0 W. Shield grounded at CP-2 only. | Scaled tag BMS\_AIT20\_EU, mS/cm |
| FIT-21 | Fill header flow | AI, 4-20 mA, 4-wire active | 5 | 7 | Local:5:I.Ch7Data | BMS\_FIT21\_Raw | A5-07 | Transmitter output + and - straight to channel 7 current input + and -. No loop supply in series. Transmitter power is separate: 120 VAC from CP-2. Shield grounded at CP-2 only. | Scaled tag BMS\_FIT21\_EU, gpm |
| P-21 drive signals over EtherNet/IP. These take no card point (comments 1 to 4) |   |   |   |   |   |   |   |   |   |
| Device tag | Service | Signal | Slot | Word / bit | Module tag | PLC tag | Cable | Connection note | What ON means |
| P-21-CMD | Transfer pump run command | Network output | Net | Cmd 0, 1, 4 | P21:O.LogicCommand | BMS\_P21CMD | P21-EN | Network cable P21-EN from the CP-2 switch to the drive port in JB-20. Address 192.168.2.24. Run: bit 1 (start) on, bit 4 (forward) on, bit 0 (stop) off. Stop: bit 0 on, bit 1 off. | Run. |
| SC-21 | Transfer pump speed | Network output | Net | Speed word | P21:O.FreqCommand | BMS\_SC21\_EU | P21-EN | Tag is in Hz. Multiply by 100 for the drive: 40.00 Hz = 4000, 50.00 Hz = 5000. | Speed, Hz |
| P-21-RUN | Transfer pump running | Network input | Net | Status 1 | P21:I.DriveStatus | BMS\_P21RUN | P21-EN | Bit 1 = active. | Drive is running. |
| P-21-FLT | Transfer pump drive healthy | Network input | Net | Status 7 | P21:I.DriveStatus | BMS\_P21FLT | P21-EN | Bit 7 = faulted. Tag is ON only when bit 7 is off AND the module connection is up, so a dead network is a trip. | Not faulted and on line. Healthy. |
| P-21 reset | Clear drive fault | Network output | Net | Cmd 3 | P21:O.LogicCommand | BMS\_P21CLR | P21-EN | Pulse bit 3 from HS-20A. Opening safe torque off leaves fault F059 in the drive until it is cleared. | Clear fault. |
| Drive module name in the project is P21. Member names are those of the standard PowerFlex 525 profile; the bit numbers govern. These tags carry no \_DI or \_DO suffix because they are not card points. |   |   |   |   |   |   |   |   |   |
| Hardwired circuits with no PLC point |   |   |   |   |   |   |   |   |   |
| Circuit | Service | Signal | Where | Terminals | From | To | Wire no. | Wiring note | What it does |
| P-21 STO | Drive safety +24 V | 24 VDC from the drive | JB-20 to CP-2 | S+ | Drive S+ | SR-2X 13 and 23 | P21-S+ | Supply is the drive, not PS-2. Remove the factory jumpers between S+, S1 and S2. Jumper 13 to 23 at the relay. | Feeds both channels. |
| P-21 STO | Safe torque off, channel 1 | Safety contact | CP-2 to JB-20 | 13-14 | SR-2X 14 | Drive S1 | P21-S1 | SR-2X contact 13-14. | Opens with SR-2. P-21 coasts. |
| P-21 STO | Safe torque off, channel 2 | Safety contact | CP-2 to JB-20 | 23-24 | SR-2X 24 | Drive S2 | P21-S2 | SR-2X contact 23-24. | Opens with SR-2. P-21 coasts. |
| M-21 coil | Feed through safety relay | 120 VAC | CP-2 | 33-34 | 1L | SR-2X 33 | 1L | 120 VAC circuit in CP-2, ahead of SR-2X. Not from SR-2 33-34. (Comment 16) | Opens with SR-2. Mixer stops. |
| M-21 coil | Through lid switch | 120 VAC | CP-2 to JB-20 | pole 1 | SR-2X 34 | ZS-20 pole 1 in | M21-1 | Pole 1 is closed with the lid shut. | Lid open drops the mixer. |
| M-21 coil | Back to PLC relay | 120 VAC | JB-20 to CP-2 | 4/2 common | ZS-20 pole 1 out | Slot 4 point 2 common | M21-2 | See M-21 row above. | - |
| M-21 coil | PLC relay to overload | 120 VAC | CP-2 to JB-20 | 95-96 | Slot 4 point 2 N.O. | Overload 95 | O4-02 | Same wire as the M-21 row above. | - |
| M-21 coil | Overload to coil | 120 VAC | JB-20 | A1, A2 | Overload 96 | M-21 coil A1 | M21-3 | Coil A2 to 1N. Overload set to 3.0 A. | Overload trip drops the mixer. |
| FIT-21 | Meter power | 120 VAC | CP-2 to skid | L, N | 1L, 1N | FIT-21 L, N | 1L, 1N | Tap 1L ahead of SR-2X 33, so the meter and its pulse stay live when the safety relay drops. | - |
| CS-04 7.2 numbers card points only. The numbers above for conductors with no card point are made from the device and terminal. The 120 VAC, 24 VDC and SB-1 wires stay live in JB-20 and CP-2 with DS-20 open: label them at both ends. |   |   |   |   |   |   |   |   |   |
| Existing signals the skid program reads. No new wiring |   |   |   |   |   |   |   |   |   |
| Device tag | Service | Signal | Slot | Point | Module tag | PLC tag | Wire no. | Wiring note (power, common, contact) | What ON means |
| SR-2 | Safety relay healthy, covers SR-2X | DI, dry contact | 1 | 0 | Local:1:I.Data.0 | FL2\_SR2\_DI | I1-00 | Existing. SR-2 contact 43-44. | Safety relay healthy. |
| Filler call | Filler bowl wants brine | PLC-2 internal | - | - | Internal | FL2\_BrineCall | - | Existing tag. | Bowl is calling. |
| CIP mode | CIP picked on HMI-2 | PLC-2 internal | - | - | Internal | BMS\_CIPMode | - | New tag. Set by the supervisor on HMI-2. | CIP mode is on. |
| Fitted spares left on each card after BMS-20 |   |   |   |   |   |   |   |   |   |
| Card | Points used by BMS-20 | Type | Spares left | Spare points |   | Good for | Remarks |   |   |

… (9 more rows in the original file)

**Sheet: 2 Analog Scaling**

| BMS-20 into CP-2: analog scaling, level working and pulse input |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Card: 1769-IF8, slot 5, engineering units format. 4.000 mA = 4000 counts, 20.000 mA = 20000 counts. Units = slope x raw counts + offset. mA = counts / 1000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are inputs from Rev B, CS-04 or the panel survey. Everything else on this tab is a live formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Loop scaling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Service | Channel | Raw low, counts | Raw high, counts | Units low | Units high | Units | Slope, units per count | Offset, units | Fault low, below counts | Fault high, above counts | Fault delay, s | Raw tag | Scaled tag |
| LIT-20 | T-20 level, finished brine | 5/3 | 4000 | 20000 | 0 | 566.536 | gal | 0.0354 | -141.634 | 3600 | 20800 | 2 | BMS\_LIT20\_Raw | BMS\_LIT20\_EU |
| TIT-20 | T-20 temperature | 5/5 | 4000 | 20000 | 32 | 212 | degF | 0.0112 | -13 | 3600 | 20800 | 2 | BMS\_TIT20\_Raw | BMS\_TIT20\_EU |
| AIT-20 | T-20 conductivity, at 25 degC | 5/6 | 4000 | 20000 | 0 | 200 | mS/cm | 0.0125 | -50 | 3600 | 20800 | 2 | BMS\_AIT20\_Raw | BMS\_AIT20\_EU |
| FIT-21 | Fill header flow | 5/7 | 4000 | 20000 | 0 | 60 | gpm | 0.0037 | -15 | 3600 | 20800 | 2 | BMS\_FIT21\_Raw | BMS\_FIT21\_EU |
| Fault limits are CS-04 4.3: below 3.60 mA or above 20.80 mA for 2 s. LIT-20 high end comes from section C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Alarm and interlock setpoints |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Setpoint |   |   | Acts when |   | Value | Units | mA | Counts | What it does |   |   |   |   |
| LIT-20 | High level |   |   | at or above |   | 540 | gal | 19.251 | 19251 | Stops filling, permissive. Alarm. |   |   |   |   |
| LIT-20 | Full batch |   |   | reference |   | 500 | gal | 18.121 | 18121 | Where a normal batch ends. Filling is stopped by FQ-21 counts, not by this level. |   |   |   |   |
| LIT-20 | Mixer cover |   |   | at or above |   | 150 | gal | 8.236 | 8236 | Mixer allowed and requested, permissive. |   |   |   |   |
| LIT-20 | Transfer stop |   |   | at or below, 3 s |   | 60 | gal | 5.695 | 5695 | Ends the transfer and clears the release. Normal stop. The 3 s is comment 12. |   |   |   |   |
| LIT-20 | Loop fault low |   |   | below, 2 s |   | -14.1634 | gal | 3.6 | 3600 | Trips filling and the mixer. The 60 gal stop is ignored. Alarm. |   |   |   |   |
| LIT-20 | Loop fault high |   |   | above, 2 s |   | 594.863 | gal | 20.8 | 20800 | Trips filling and the mixer. The 60 gal stop is ignored. Alarm. |   |   |   |   |
| TIT-20 | Release low |   |   | below |   | 50 | degF | 5.6 | 5600 | No release at the release check. Alarm. |   |   |   |   |
| TIT-20 | Release high |   |   | above |   | 80 | degF | 8.267 | 8267 | No release at the release check. Alarm. |   |   |   |   |
| TIT-20 | Loop fault low |   |   | below, 2 s |   | 27.5 | degF | 3.6 | 3600 | No release at the release check. Alarm. |   |   |   |   |
| TIT-20 | Loop fault high |   |   | above, 2 s |   | 221 | degF | 20.8 | 20800 | No release at the release check. Alarm. |   |   |   |   |
| AIT-20 | Release low |   |   | below |   | 92 | mS/cm | 11.36 | 11360 | No release at the release check. Alarm. |   |   |   |   |
| AIT-20 | Release high |   |   | above |   | 108 | mS/cm | 12.64 | 12640 | No release at the release check. Alarm. |   |   |   |   |
| AIT-20 | Loop fault low |   |   | below, 2 s |   | -5 | mS/cm | 3.6 | 3600 | No release at the release check. Alarm. |   |   |   |   |
| AIT-20 | Loop fault high |   |   | above, 2 s |   | 210 | mS/cm | 20.8 | 20800 | No release at the release check. Alarm. |   |   |   |   |
| FIT-21 | No flow |   |   | below, 15 s |   | 3 | gpm | 4.8 | 4800 | Trips filling when a fill valve is open. Alarm. |   |   |   |   |
| FIT-21 | Loop fault low |   |   | below, 2 s |   | -1.5 | gpm | 3.6 | 3600 | Trips filling. Alarm. |   |   |   |   |
| FIT-21 | Loop fault high |   |   | above, 2 s |   | 63 | gpm | 20.8 | 20800 | Trips filling. Alarm. |   |   |   |   |
| Compare in the program on the scaled tag. Counts are rounded to the nearest whole count and are for checking with a loop calibrator. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Level-to-gallons working, LIT-20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Quantity |   |   |   | Value |   | Units | Working |   |   |   |   |   |   |
| 1 | Tank inside diameter |   |   |   | 54 |   | in | Narrative section 2. Flat bottom, so no dish volume. |   |   |   |   |   |   |
| 2 | Finished brine specific gravity |   |   |   | 1.05 |   | - | Narrative section 2, at 70 degF. |   |   |   |   |   |   |
| 3 | Transmitter span, 4 to 20 mA |   |   |   | 60 |   | inH2O | Device list item 24. Diaphragm is level with the tank floor, so 4 mA = 0 gal. |   |   |   |   |   |   |
| 4 | Tank area |   |   |   | 2290.22 |   | sq in | pi x 54^2 / 4 |   |   |   |   |   |   |
| 5 | Gallons per inch of depth |   |   |   | 9.9144 |   | gal/in | Area / 231 cu in per gal |   |   |   |   |   |   |
| 6 | Brine depth at 20 mA |   |   |   | 57.1429 |   | in | 60 inH2O / 1.05. Brine is heavier than water, so less depth gives the same pressure. |   |   |   |   |   |   |
| 7 | Gallons at 20 mA |   |   |   | 566.536 |   | gal | Step 6 x step 5. This is the high end of the LIT-20 scale. |   |   |   |   |   |   |
| 8 | Slope |   |   |   | 0.0354 |   | gal/count | Step 7 / 16000 counts |   |   |   |   |   |   |
| 9 | Offset |   |   |   | -141.634 |   | gal | 0 - 4000 x step 8 |   |   |   |   |   |   |
| 10 | Scale high end with the 1.05 left out |   |   |   | 594.863 |   | gal | For checking only. It would show 5% too many gallons. Do not use. |   |   |   |   |   |   |
| Check | Point |   |   |   | Gallons |   | Depth of brine, in |   | Pressure, inH2O |   | mA |   | Counts |   |
| 1 | LSLL-20, 4 in |   |   |   | 39.6575 |   | 4 |   | 4.2 |   | 5.12 |   | 5120 |   |
| 2 | Transfer stop |   |   |   | 60 |   | 6.0518 |   | 6.3544 |   | 5.6945 |   | 5694.51 |   |
| 3 | Mixer cover |   |   |   | 150 |   | 15.1295 |   | 15.886 |   | 8.2363 |   | 8236.27 |   |
| 4 | Full batch |   |   |   | 500 |   | 50.4318 |   | 52.9534 |   | 18.1209 |   | 18120.9 |   |
| 5 | High level |   |   |   | 540 |   | 54.4664 |   | 57.1897 |   | 19.2506 |   | 19250.6 |   |
| 6 | LIT-20 full scale |   |   |   | 566.536 |   | 57.1429 |   | 60 |   | 20 |   | 20000 |   |
| 7 | LSHH-20, 60 in |   |   |   | 594.863 |   | 60 |   | 63 |   | 20.8 |   | 20800 |   |
| 8 | Top of straight side, 66 in |   |   |   | 654.349 |   | 66 |   | 69.3 |   | Off scale |   | Off scale |   |
| LSLL-20 sits below the 60 gal stop and LSHH-20 sits above the 540 gal alarm, so the order of the level points is right. LIT-20 stops reading at 566.5 gal; LSHH-20 at 594.9 gal is above that, and the loop there would be right at the 20.80 mA fault limit. Expect a LIT-20 loop fault alongside a true … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The scale is for finished brine. On plain water (step 1, or CIP rinse) LIT-20 reads low: true gallons = reading x 1.05. The mixer therefore starts at 157.5 true gal, which is on the safe side for covering the impeller. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Pulse input working, FQ-21 on slot 1 point 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Quantity |   |   |   | Value |   | Units | Working |   |   |   |   |   |   |
| 1 | Card delay, ON or OFF |   |   |   | 8 |   | ms | 1769-IQ16, fixed. |   |   |   |   |   |   |
| 2 | Card RPI |   |   |   | 5 |   | ms | Slot 1 setup. |   |   |   |   |   |   |
| 3 | Task period |   |   |   | 20 |   | ms | Main task, periodic. |   |   |   |   |   |   |
| 4 | ON and OFF must each be longer than |   |   |   | 33 |   | ms | Steps 1 + 2 + 3, CS-04 2.3 |   |   |   |   |   |   |
| 5 | Highest batch flow |   |   |   | 45 |   | gpm | Narrative section 3, steps 1 and 2. |   |   |   |   |   |   |

… (14 more rows in the original file)

**Sheet: 3 Interlock Matrix**

| BMS-20 into CP-2: interlock matrix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T = trip, latched, needs HS-20A after the cause has cleared. P = permissive, returns by itself. H = also hardwired. A = alarm beacon. Blank = no action. An action removes the output: valve closed, motor stopped, batch not released. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: narrative section 5, E-301 and E-302 Rev B, with the changes on tab 6 made. "Fill" columns are SV-21, SV-22, BR-20, SV-23 and SV-25. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Cause | Input | Setpoint | Delay | SV-21<br>water<br>3/6 | SV-22<br>brine<br>3/7 | BR-20<br>request<br>4/6 | SV-23<br>vinegar<br>3/9 | SV-25<br>P-23 air<br>3/12 | M-21<br>mixer<br>4/2 | SV-24<br>outlet<br>3/10 | P-21<br>pump<br>Net | PL-20<br>released<br>3/13 | YA-20<br>beacon<br>3/14 | Remarks |
| Trips and alarms |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Safety relay SR-2 dropped | FL2\_SR2\_DI off | Emergency stop or guard door, Line 2 | None | T | T | T | T | T | TH | T | TH |   | A | SR-2X 33-34 opens the M-21 coil. SR-2X 13-14 and 23-24 open P-21 safe torque off, so the pump coasts. HS-20A must also clear drive fault F059. |
| 2 | Stop pressed | BMS\_HS20B\_DI off | Pressed or wire broken | None | T | T | T | T | T | T | T | T |   |   | No alarm. Pump ramps to a stop. |
| 3 | Low skid air | BMS\_PSL20\_DI off | Below 70 psig | 3 s | P | P | P | P | P |   | P |   |   | A | P-21 stops through ZSO-24 when XV-24 closes. Mixer keeps running. |
| 4 | T-20 high-high level | BMS\_LSHH20\_DI off | 60 in (594.9 gal) | 1 s | T | T | T | T | T |   |   |   |   | A |   |
| 5 | T-20 high level | BMS\_LIT20\_EU | At or above 540 gal (19.251 mA, 19251 counts) | None | P | P | P | P | P |   |   |   |   | A | Normal batches end at 500 gal. |
| 6 | LIT-20 loop fault | BMS\_LIT20\_Raw | Below 3600 or above 20800 counts | 2 s | T | T | T | T | T | T |   |   |   | A | SV-24 and P-21 keep going: a running transfer finishes on LSLL-20 and the 60 gal stop (row 29) is ignored. |
| 7 | No fill flow | BMS\_FIT21\_EU | Below 3 gpm (4.800 mA, 4800 counts) with SV-21, SV-22 or SV-23 on | 15 s | T | T | T | T | T |   |   |   |   | A |   |
| 8 | FIT-21 loop fault | BMS\_FIT21\_Raw | Below 3600 or above 20800 counts | 2 s | T | T | T | T | T |   |   |   |   | A |   |
| 9 | Lid open | BMS\_ZS20\_DI off | Lid not shut | None |   |   |   |   |   | TH |   |   |   | A | ZS-20 pole 1 also opens the M-21 coil. |
| 10 | Mixer overload | BMS\_M21OL\_DI off | Overload tripped, 3.0 A | None |   |   |   |   |   | TH |   |   |   | A | Overload 95-96 also opens the M-21 coil. (Comment 15) |
| 11 | Mixer failed to start | BMS\_M21RUN\_DI off | BMS\_M21\_DO on, aux not made | 3 s |   |   |   |   |   | T |   |   |   | A |   |
| 12 | T-20 low-low level | BMS\_LSLL20\_DI off | 4 in (39.7 gal) | 1 s |   |   |   |   |   |   |   | T |   | A | Armed only while P-21 is called to run. Input is on when wet. (Comment 7) |
| 13 | XV-24 not in position | BMS\_ZSO24\_DI, BMS\_ZSC24\_DI | SV-24 on without ZSO-24, or SV-24 off without ZSC-24 | 5 s |   |   |   |   |   |   | T | T |   | A |   |
| 14 | P-21 drive fault or lost network | BMS\_P21FLT off | Status bit 7 on, or connection down | None |   |   |   |   |   |   |   | T |   | A | Latch this in the PLC: with P045 = 0 a stop command clears the fault in the drive. XV-24 stays as called. |
| Release check, after 10 min of mixing. Does not stop a transfer already running |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 | Conductivity out of limits | BMS\_AIT20\_EU | Below 92 or above 108 mS/cm (11360, 12640 counts) | 60 s check |   |   |   |   |   |   |   |   | T | A | Both loops must hold inside limits, with no fault, for the whole 60 s. If not, the check has failed. HS-20A with all four conditions good starts a new 60 s check. (Comment 14) |
| 16 | Temperature out of limits | BMS\_TIT20\_EU | Below 50 or above 80 degF (5600, 8267 counts) | 60 s check |   |   |   |   |   |   |   |   | T | A | As row 15. |
| 17 | AIT-20 loop fault | BMS\_AIT20\_Raw | Below 3600 or above 20800 counts | 2 s |   |   |   |   |   |   |   |   | T | A | As row 15. |
| 18 | TIT-20 loop fault | BMS\_TIT20\_Raw | Below 3600 or above 20800 counts | 2 s |   |   |   |   |   |   |   |   | T | A | As row 15. |
| Permissives with no alarm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 | XV-24 not proved closed | BMS\_ZSC24\_DI off | Valve not fully closed | None | P | P | P | P | P |   |   |   |   |   |   |
| 20 | XV-24 not proved open | BMS\_ZSO24\_DI off | Valve not fully open | None |   |   |   |   |   |   |   | P |   |   |   |
| 21 | Mixer not covered | BMS\_LIT20\_EU | Below 150 gal (8.236 mA, 8236 counts) | None |   |   |   |   |   | P |   |   |   |   |   |
| 22 | Mixer not requested | Step logic | Request is on from 150 gal in step 1 until the batch is pumped down to 150 gal | None |   |   |   |   |   | P |   |   |   |   |   |
| 23 | Step 1 not active | Step logic | Water, 66% | None | P |   |   |   |   |   |   |   |   |   | Only one of steps 1, 2 and 3 is active at a time. |
| 24 | Step 2 not active | Step logic | Brine, 22% | None |   | P | P |   |   |   |   |   |   |   |   |
| 25 | Step 3 not active | Step logic | Vinegar, 12% | None |   |   |   | P | P |   |   |   |   |   |   |
| 26 | Fill step active | Step logic | Step 1, 2 or 3 | None |   |   |   |   |   |   | P |   |   |   | No outlet while filling. |
| 27 | Batch not released | BMS\_PL20\_DO off | Ignored in CIP mode | None |   |   |   |   |   |   | P | P |   |   | CIP mode stands in for this row and row 28 only. |
| 28 | Filler bowl not calling | FL2\_BrineCall off | Ignored in CIP mode | None |   |   |   |   |   |   | P | P |   |   |   |
| 29 | T-20 pumped down, normal stop | BMS\_LIT20\_EU | At or below 60 gal (5.695 mA, 5695 counts) | 3 s |   |   |   |   |   |   | P | P | P |   | Ignored while LIT-20 is in fault. Clears the release; the next batch sets it again. In force in CIP mode. (Comment 12) |
| Program rules that go with the matrix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reset: HS-20A acts on the press, not while held. A trip clears only if its cause is gone. The beacon latches for every A row, permissives included, and goes off at HS-20A once the cause has cleared. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interrupted batch: step number and FQ-21 count are held through any trip or permissive, and filling picks up from the count. Rev B does not say; this is an assumption. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Speed: P-21 runs at 40.00 Hz on a filler call and 50.00 Hz in CIP mode. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every T and P above also acts in CIP mode, except rows 27 and 28. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4 Drive Parameters**

| BMS-20 into CP-2: P-21 drive parameters |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Drive: PowerFlex 525, 25B-D010N104, 480 V, 5 HP, 10.5 A, in JB-20. Address 192.168.2.24. Motor: 5 HP, 460 V, 60 Hz, 4 pole, 1750 rpm, 6.6 A, SF 1.15. |   |   |   |   |   |   |   |
| Starting set: P-11 upload, 17 Jan 2026 (CS-04 5.4). "Changed" compares P-21 with P-11. Leave any parameter not listed at factory default. |   |   |   |   |   |   |   |
| A. Pump speed working |   |   |   |   |   |   |   |
| Step | Quantity | Value | Units | Working |   |   |   |
| 1 | Flow on test | 72 | gpm | Water test 19 Feb 2026, narrative section 2. |   |   |   |
| 2 | Speed on test | 60 | Hz | Same test. |   |   |   |
| 3 | Speed per gpm | 0.8333 | Hz/gpm | 60 / 72. Friction loss only, so flow is proportional to speed. |   |   |   |
| Use | Speed | Flow, gpm | Working | Speed, Hz | Network speed command | Motor sync rpm | Where it is used |
| Transfer | Running speed | 48 | 48 x 60 / 72 | 40 | 4000 | 1200 | Batch released and filler calls. |
| CIP | Running speed | 60 | 60 x 60 / 72 | 50 | 5000 | 1500 | CIP mode. Also the most the line may see, so it sets P044. |
| Lowest | Limit | 24 | 24 x 60 / 72 | 20 | 2000 | 600 | Sets P043. Not a running speed. |
| The PowerFlex 525 takes its network speed in hundredths of a hertz, so 4000 = 40.00 Hz. The tag BMS\_SC21\_EU holds Hz; multiply by 100 when writing P21:O.FreqCommand. |   |   |   |   |   |   |   |
| B. Parameter list |   |   |   |   |   |   |   |
| Parameter | Name | P-21 value | Units / selection | P-11 value | Factory default | Changed? | Where the value came from |
| P031 | Motor NP Volts | 460 | V | 460 | Drive rated | No | Motor nameplate, narrative section 2. Same as P-11. |
| P032 | Motor NP Hertz | 60 | Hz | 60 | 60 | No | Motor nameplate. Same as P-11. |
| P033 | Motor OL Current | 6.6 | A | 4.2 | Drive rated | Yes | Motor nameplate full-load amps, CS-04 5.3. Not the drive rating of 10.5 A and not raised for service factor. |
| P034 | Motor NP FLA | 6.6 | A | 4.2 | Drive rated | Yes | Motor nameplate full-load amps. |
| P035 | Motor NP Poles | 4 |   | 4 | 4 | No | Motor nameplate. Same as P-11. |
| P036 | Motor NP RPM | 1750 | rpm | 1755 | 1750 | Yes | Motor nameplate. |
| P037 | Motor NP Power | 3.7 | kW | 2.2 | Drive rated | Yes | 5 HP x 0.746 = 3.73 kW, entered as 3.7 to match how P-11 was entered (3 HP = 2.2). |
| P039 | Torque Perf Mode | 1 | SVC | 1 | 1 | No | P-11 upload, unchanged. |
| P041 | Accel Time 1 | 8 | s | 5 | 10 | Yes | Narrative section 4. Time from 0 to P044 (50 Hz), so 40 Hz is reached in 6.4 s. |
| P042 | Decel Time 1 | 10 | s | 5 | 10 | Yes | Narrative section 4. Time from P044 to 0, so 40 Hz stops in 8.0 s. |
| P043 | Minimum Freq | 20 | Hz | 15 | 0 | Yes | 24 gpm, section A. |
| P044 | Maximum Freq | 50 | Hz | 60 | 60 | Yes | 60 gpm, section A. At the factory 60 Hz the pump would give 72 gpm. |
| P045 | Stop Mode | 0 | Ramp, CF | 0 | 0 | No | P-11 upload, unchanged. Narrative section 4 wants a ramp to stop. |
| P046 | Start Source 1 | 5 | EtherNet/IP | 5 | 1 | No | P-11 upload, unchanged. CS-04 5.1. |
| P047 | Speed Reference1 | 15 | EtherNet/IP | 15 | 1 | No | P-11 upload, unchanged. CS-04 5.1. |
| C128 | EN Addr Sel | 1 | Parameters | 1 | 2 | No | P-11 upload, unchanged. Fixed address held in the drive. |
| C129 | EN IP Addr Cfg 1 | 192 |   | 192 | 0 | No | P-11 upload, unchanged. |
| C130 | EN IP Addr Cfg 2 | 168 |   | 168 | 0 | No | P-11 upload, unchanged. |
| C131 | EN IP Addr Cfg 3 | 2 |   | 2 | 0 | No | P-11 upload, unchanged. |
| C132 | EN IP Addr Cfg 4 | 24 |   | 21 | 0 | Yes | Next free drive address after .21, .22 and .23, CS-04 5.2 and Network sheet of the survey. |
| C133 | EN Subnet Cfg 1 | 255 |   | 255 | 0 | No | P-11 upload, unchanged. |
| C134 | EN Subnet Cfg 2 | 255 |   | 255 | 0 | No | P-11 upload, unchanged. |
| C135 | EN Subnet Cfg 3 | 255 |   | 255 | 0 | No | P-11 upload, unchanged. |
| C136 | EN Subnet Cfg 4 | 0 |   | 0 | 0 | No | P-11 upload, unchanged. |
| C137 | EN Gateway Cfg 1 | 192 |   | 192 | 0 | No | P-11 upload, unchanged. Gateway 192.168.2.1. |
| C138 | EN Gateway Cfg 2 | 168 |   | 168 | 0 | No | P-11 upload, unchanged. |
| C139 | EN Gateway Cfg 3 | 2 |   | 2 | 0 | No | P-11 upload, unchanged. |
| C140 | EN Gateway Cfg 4 | 1 |   | 1 | 0 | No | P-11 upload, unchanged. |
| C143 | EN Comm Flt Actn | 0 | Fault | 0 | 0 | No | P-11 upload, unchanged. CS-04 5.3: loss of communication is a drive fault. |
| A440 | PWM Frequency | 4 | kHz | 4 | 4 | No | P-11 upload, unchanged. |
| A541 | Auto Rstrt Tries | 0 |   | 0 | 0 | No | P-11 upload, unchanged. CS-04 5.3: no automatic restarts. |
| C. At the drive |   |   |   |   |   |   |   |
| Terminals: land only P21-S+, P21-S1 and P21-S2. Remove the factory jumpers between S+, S1 and S2. Leave the factory jumper between 01 and 11 in place; without it the drive sees a stop and will not run. (Comment 5) |   |   |   |   |   |   |   |
| After loading C128 to C140, cycle drive power so the address takes effect. Then add the drive to the PLC-2 I/O tree as P21 at 192.168.2.24, 20 ms RPI. |   |   |   |   |   |   |   |
| C143 is the network loss action. The program also watches the module connection, because a drive that is off the network cannot report its own fault. |   |   |   |   |   |   |   |

**Sheet: 5 24 VDC Load**

| BMS-20 into CP-2: 24 VDC load check on PS-2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Method: CS-04 section 6. Every new load on at once, added to the clamp readings of 24 Feb 2026. Limit is 80% of rating for the supply and for each branch fuse. Yellow cells are inputs. |   |   |   |   |   |   |   |   |   |
| A. New load by branch |   |   |   |   |   |   |   |   |   |
| Fuse | Load | Devices | Quantity | Each, A | New load, A | Working |   |   |   |
| FU-1 | 3-wire sensors | LSLL-20, LSHH-20, ZSO-24, ZSC-24 | 4 | 0.015 | 0.06 | 15 mA each, device list. |   |   |   |
| FU-1 | 1769-IQ16 input points | All new digital inputs | 11 | 0.008 | 0.088 | 8 mA per point, module sheet. Quantity is counted from tab 1. |   |   |   |
| FU-3 | Solenoid coils | SV-21, SV-22, SV-23, SV-24, SV-25 | 5 | 0.25 | 1.25 | 6.0 W / 24 V each. |   |   |   |
| FU-3 | Released light | PL-20 | 1 | 0.02 | 0.02 | 20 mA, device list. |   |   |   |
| FU-3 | Alarm beacon | YA-20 | 1 | 0.12 | 0.12 | 120 mA, device list. |   |   |   |
| FU-4 | 2-wire loops | LIT-20, TIT-20 | 2 | 0.022 | 0.044 | 22 mA per loop, CS-04 6.1. |   |   |   |
| FU-4 | Conductivity transmitter | AIT-20 | 1 | 0.2083 | 0.2083 | 5.0 W / 24 V. Its output loop is self-powered, so no 22 mA is added. |   |   |   |
|   | Total new load |   |   |   | 1.7903 |   |   |   |   |
| B. Branch and supply check |   |   |   |   |   |   |   |   |   |
| Fuse | Feeds | Used by BMS-20 for | Rating, A | 80% limit, A | Reading 24 Feb, A | New load, A | Total, A | % of rating | Result |
| FU-1 | Digital input devices and input circuits | Sensors and input points | 3 | 2.4 | 1.15 | 0.148 | 1.298 | 0.4327 | PASS |
| FU-2 | HMI-2 and network switch | One switch port, no new load | 3 | 2.4 | 1.2 | 0 | 1.2 | 0.4 | PASS |
| FU-3 | 1769-OB16 output loads | Solenoids, light, beacon | 5 | 4 | 1.9 | 1.39 | 3.29 | 0.658 | PASS |
| FU-4 | Instrument loops and 24 VDC instruments | LIT-20, TIT-20, AIT-20 | 2 | 1.6 | 0.25 | 0.2523 | 0.5023 | 0.2512 | PASS |
| FU-5 | Safety relays SR-2 and SR-2X | SR-2X was fitted before the reading | 2 | 1.6 | 0.35 | 0 | 0.35 | 0.175 | PASS |
| PS-2 | Supply total | All branches | 10 | 8 | 4.85 | 1.7903 | 6.6403 | 0.664 | PASS |
| Not on PS-2: M-21 coil and FIT-21 (120 VAC), BR-20 (24 VDC from SB-1), P-21 safe torque off (24 V from the drive). FU-6 stays empty. |   |   |   |   |   |   |   |   |   |
| PS-2 and every branch pass with the fuses as fitted. No fuse or supply change is needed. |   |   |   |   |   |   |   |   |   |

**Sheet: 6 Review Comments**

| BMS-20 Rev B: review comments for Rev C |   |   |   |   |
|---|---|---|---|---|
| Tabs 1 to 5 already show every change below. Two facts are still to be supplied: the CP-2 breaker for 1L (comment 16) and the SB-1 terminal numbers (comment 17). DL = device list BMS-20-DL, CN = control narrative BMS-20-CN. |   |   |   |   |
| Comments 1 to 11 and 15 to 17 fit the design to the panel and the standard. Comments 12 to 14 change how the batch runs: Rev B will not work as written without them. |   |   |   |   |
| No. | Document and item | What is wrong | Change required | Who makes it |
| 1 | E-301, drive terminals 11 and 02<br>DL item 23, P-21-CMD<br>E-302 block D | Run command is hardwired. CS-04 5.1 puts it on EtherNet/IP. | Delete the P-21-CMD relay and both wires. Change DL item 23 to "EtherNet/IP, logic command word". Run = bit 1 and bit 4 on, stop = bit 0 on. E-302 output P-21-CMD stays, as tag BMS\_P21CMD. | L. Patterson |
| 2 | E-301, drive terminals 14 and 15, note 4<br>DL item 28, SC-21 | Speed is a 4-20 mA signal. CS-04 5.1 puts it on EtherNet/IP, and CP-2 has no analog output card. | Delete the SC-21 pair and note 4. Change DL item 28 to "EtherNet/IP, speed word, 0.01 Hz per count". Transfer 40.00 Hz = 4000. CIP 50.00 Hz = 5000. | L. Patterson |
| 3 | E-301, drive terminals 17, 19, R1, R2, note 3<br>DL items 12 and 13 | Running and healthy are hardwired. CS-04 5.1 puts them on EtherNet/IP. They also do not fit: Rev B needs 11 PNP or contact inputs and CP-2 has 10. | Delete the four wires and note 3. Change DL items 12 and 13 to "EtherNet/IP, drive status word": running = bit 1, faulted = bit 7. Healthy means bit 7 off and the connection up. The other 9 inputs then fit with one left. | L. Patterson |
| 4 | E-301 and CN section 6, skid to panel cabling | No network cable is shown to the P-21 drive, and no address is given. | Add one shielded Cat 5e or better cable, P21-EN, from the CP-2 switch to the drive port in JB-20. It uses 1 of 3 free ports. Address 192.168.2.24, mask 255.255.255.0, gateway 192.168.2.1. If it shares the 1-1/2 in conduit with the 120 VAC wires, it must be rated 600 V. | L. Patterson |
| 5 | E-301, drive terminals 01, 11, S+, S1, S2 | Factory jumpers are not shown. The safety jumpers defeat safe torque off if left in. The drive will not run if the stop jumper is taken out. | Keep the SR-2X 13-14 and 23-24 circuits as drawn. Add a note: "Remove factory jumpers S+ to S1 to S2. Leave factory jumper 01 to 11 in place. No other control wiring." | L. Patterson, note<br>K. Little, at the drive |
| 6 | CN section 4, transfer speeds | Speeds are given only in gpm. The drive needs Hz, and 60 Hz would give 72 gpm against a 60 gpm limit. | Add: 72 gpm at 60 Hz = 1.2 gpm per Hz. Transfer 48 gpm = 40.0 Hz. CIP and maximum 60 gpm = 50.0 Hz. Minimum 24 gpm = 20.0 Hz. Set P044 = 50.0 and P043 = 20.0. | L. Patterson |
| 7 | DL item 1, LSLL-20<br>E-302 block D, LSLL-20 input | Output is ON when the fork is dry. A broken wire would look like a wet fork and the pump could run dry. CS-04 2.1 needs ON = healthy. | DL item 1: set the DIP switch to ON when wet. Change column J to "Output ON when fork is wet (level above 4 in)". E-302 block D: remove the NOT circle and change the text to "level above 4 in". LSHH-20 stays ON when dry, so the two forks have opposite DIP settings. | L. Patterson, documents<br>K. Little, DIP switch |
| 8 | DL item 7, FQ-21 K-factor | 100 pulses/gal is too fast for the input card. At 45 gpm each ON and OFF is 6.7 ms, and at 60 gpm 5.0 ms. CS-04 2.3 needs more than 8 + 5 + 20 = 33 ms. | Set K = 10 pulses/gal, 50% duty. ON and OFF are then 66.7 ms at 45 gpm and 50.0 ms at 60 gpm. One pulse is 0.1 gal, which is 0.17% of the 60 gal vinegar step. K = 1 does not work: 1 gal is 1.7% of that step. | L. Patterson, device list<br>K. Little, meter setting |
| 9 | DL items 5 and 6, ZSO-24 and ZSC-24 | Outputs are NPN. The ten free PNP and contact points have their common at 0 V and cannot read them. DL says the head comes NPN only, so CS-04 2.2 accepts it in a +24 V common group. | Keep the heads. Land them on slot 2 points 12 and 13, the labeler group with common at +24 V. Add to column K: "Slot 2 points 12 to 15 only." Do not move that common. | L. Patterson |
| 10 | DL item 24, LIT-20 | "Display in gal" has no scale. 0-60 inH2O is not 0-60 in of brine, because SG is 1.05. | Add: "0 to 566.5 gal finished brine at SG 1.05." Working: 60 / 1.05 = 57.14 in x 9.914 gal/in. Add a note that LSHH-20 at 60 in is 594.9 gal, above the top of the LIT-20 scale. No range change is needed; 540 gal is 19.25 mA. | L. Patterson |
| 11 | DL, I/O count and point columns | Count reads 13 DI, 10 DO, 4 AI, 1 AO. It is wrong once P-21 is on the network, and no panel points are listed. | Change the count to 11 DI, 9 DO, 4 AI, 0 AO, plus P-21 on EtherNet/IP. Add slot, point, wire number and PLC tag columns, copied from tab 1. | L. Patterson |
| 12 | CN sections 3 and 5, 60 gal stop<br>E-302 blocks C, D and F | A broken LIT-20 loop reads below 60 gal at once, but loop fault takes 2 s to declare. In those 2 s the transfer stops and the release clears, so it cannot finish on LSLL-20 as section 5 intends. | Put a 3 s delay on "at or below 60 gal", for the stop and for clearing the release. The fault is then declared first and the stop is ignored. Cost is 2.4 gal at 48 gpm (3.0 gal at 60 gpm), so the stop lands near 57 gal. LSLL-20 is at 39.7 gal. | L. Patterson |
| 13 | CN section 3, batch amounts | Transfer ends at 60 gal, then 500 gal more is added: 560 gal. The 540 gal interlock stops filling with 40 of 60 gal of vinegar in. The batch can then neither finish nor be released. Only a first batch from empty works. | Make each batch up to 500 gal. Additions = 66% water, 22% brine, 12% vinegar of (500 less the LIT-20 reading at start). From 60 gal: 290.4, 96.8 and 52.8 gal, total 440 (2904, 968 and 528 pulses). From empty: 330, 110 and 60 as now. Each batch sends 440 gal to the filler. Keep 540 gal; raising it … | L. Patterson |
| 14 | CN section 3, release check<br>E-302 block F | The check is made once, but nothing says what happens after it fails. A failed batch has no way to be released. | Add: "The check is the 60 s after the 10 minute mix. If any of the four conditions is lost in that time, the check fails. The failure latches. Once all four are good, HS-20A starts a new 60 s check. The mixer runs throughout." | L. Patterson |
| 15 | E-302 note 5<br>CN section 5, M-21 overload | Note 5 lists SR-2X and ZS-20 pole 1 as acting directly. On E-301, overload contact 95-96 also cuts the M-21 coil. | Add overload 95-96 to note 5. Add to the narrative line: "Contact 95-96 also cuts the M-21 coil directly." No wiring change. | L. Patterson |
| 16 | E-301, 1L and 1N, M-21 coil and FIT-21 | The 120 VAC source in CP-2 is not named, and the panel survey lists no 120 VAC circuits. FIT-21 power draw is not given. | Name the CP-2 breaker that feeds 1L and show it on E-301. Load is 60 VA = 0.5 A for M-21 hold plus FIT-21 nameplate VA. Do not use the SR-2 33-34 circuit (capper and rinser). Add FIT-21 VA to DL item 27. | K. Little, pick and record the breaker<br>L. Patterson, E-301 and DL |
| 17 | DL item 22, BR-20 | The CP-2 end is fixed at slot 4 point 6, but Rev B does not give the two terminals in the SB-1 panel. | Add the SB-1 terminal numbers for its 24 VDC supply and its brine request input. The pair runs to SB-1, not through JB-20. | L. Patterson |
