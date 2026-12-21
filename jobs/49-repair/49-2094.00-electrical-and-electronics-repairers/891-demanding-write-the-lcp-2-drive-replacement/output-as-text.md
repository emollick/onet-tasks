# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LCP-2\_drive\_change\_procedure.docx

[Open the file](output/LCP-2_drive_change_procedure.docx) · Word document, 367 KB

For Linh Davis and Joyce Taylor. Kelp Canyon pumps P-201, P-202 and P-203, January 2026.

**The drives go in over two nights, Sunday 25 and Tuesday 27 January, not one.** At the pace of last April's LCP-1 job, three drives in one night would leave the exhibit on one pump for 10 h 45 min. Joyce's limit is 9 hours. The work would also take about 15 hours, and the night is 12. Monday is left out because the exhibit needs 36 hours on two pumps in between.

| **Night**      | **Drive changed**            | **Exhibit on one pump (P-203 on bypass)** | **All pumps back in auto**          |
|----------------|------------------------------|-------------------------------------------|-------------------------------------|
| **Sun 25 Jan** | P-201, and panel preparation | 20:15 to 02:20, **6 h 05 min**            | 04:10. P-203 still on its old drive |
| **Tue 27 Jan** | P-202 and P-203              | 20:15 to 03:05, **6 h 50 min**            | 05:30. All three new                |

No time without a pump is planned. If work runs late, the crew stops at 03:30, closes the panel and restarts a pump that was not being worked on. That takes about 40 minutes.

**What is different from Monday's meeting**

- **The bypass needs temporary wiring.** The relays that hold P-203 on bypass are inside LCP-2. Lock out the panel and P-203 stops too. A temporary cord to the spare contact on the sump float keeps it running, with its automatic low-level trip.

- **8 kHz is not possible on any of the three.** P-201 will run at 2 kHz, P-202 and P-203 at 4 kHz. At 8 kHz the new drives cannot carry the pumps' current on a hot day, and the motor cables are too long. Expect more whine in the Kelp theater, most from P-201.

- **The line reactors stay.** Without them the drives draw more current than the panel wiring is rated for. They are not needed for space. The new drives fit once one wire duct moves up 1.5 in.

**What has to be decided or bought**

| **Who**            | **What**                                                                                                                                                                                                                                    | **By**                       |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| **Linh**           | Approve two nights in place of one, and the line reactors staying in.                                                                                                                                                                       | Wed 21 Jan                   |
| **Danielle**       | Buy three Class J fuse blocks, cord and small parts at the Harborline counter (list in section 2). **The fuses we bought do not fit the old blocks. Without new blocks there is no job.**                                                   | Order Wed 21, in shop Thu 22 |
| **Linh, Virginia** | Order one output filter for P-201, \$1,480, 7 to 8 weeks? Recommended. It lets P-201 go from 2 to 4 kHz in March. Fitting it takes one more night on one pump. It leaves \$820 on PO 26-0117 for the parts above, which are not priced yet. | Wed 21 Jan                   |
| **Virginia**       | Accept 2 and 4 kHz. Listen in the theater on Monday 26th. Until the filter comes, run P-202 and P-203 as the normal pair and keep P-201 as standby for the sleepover on the 28th and the dinner on the 29th.                                | Fri 23 Jan                   |
| **Michelle**       | Approve the temporary bypass and the isolation by lifted wires in unit 3F. While it is in use the two E-stops do not stop P-203.                                                                                                            | Fri 23 Jan                   |
| **Joyce**          | LSS operator on site both nights, no feeding from noon both days. The HMI shows no level, flow or ORP while the panel is dead, so LSS reads gauges by hand. Accept the risk below.                                                          | Wed 21 Jan                   |

**The main risk.** If P-203 itself stops while the panel is open, the exhibit has no pump. If it will not restart, closing the panel takes at least 40 minutes, and Joyce's no-pump limit is 20. Nothing in the plan removes this, so the bypass is proven before the second pump is stopped.

#### 1 Read this before you open anything

This is for Anthony Campbell and Samantha Foster. Work through sections 2 and 5 in order and initial each step. Wire numbers, terminals and settings are in the workbook, **LCP-2_termination_schedule_and_settings.xlsx**. Have it open at the panel. Times use the 24-hour clock.

- **LCP-2 has five supplies at 50 V or more.** DS-1 on the door does not make it dead. See section 4.

- **A lockout of LCP-2 stops P-203 on bypass** unless the temporary wiring in Part A is in and tested.

- **Never use HAND on any pump.** In HAND the PLC low-level trip does nothing, and no pump may run without an automatic sump trip. All running tests are done in AUTO, with the LSS operator giving the run command from the HMI.

- **The pumps start without warning.** If HS is in AUTO and the PLC wants the pump, the new drive starts as soon as it has power. Put HS-201, 202 and 203 to OFF before you close any switch.

- **Follow the survey, not the drawing, in two places.** On VFD-202, wires 2222 and 2223 are swapped. On VFD-203, wires 2034 and 2036 are crossed, and the pump turns the right way because of it. The workbook already has both right.

- **Remove both the EMC and VAR screws from every drive.** This supply is resistance grounded.

- **One pair at the panel, one task at a time.** There is no room for more, and the times assume it.

#### 2 Parts and shop work

##### Buy (Danielle, will-call by Thursday 22 January)

| **Qty** | **Item**                                                                                           | **Why**                                                                                                                                |
|---------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| 3       | Fuse block, 3-pole, 600 V, **Class J, 61 to 100 A size**, lugs for \#6 copper, with covers         | The old blocks are Class R. The JTD-80 fuses do not fit them, and with Class R the drive is good for only 5 kA. LCP-2 can see 19.4 kA. |
| 30 ft   | 14/3 SOOW cord, with 2 cord grips                                                                  | Temporary bypass, unit 3F to JB-210                                                                                                    |
| 1 lot   | \#16 and \#18 single ferrules, **\#18 twin ferrules**, 100 ft each \#16 and \#18 MTW, wire markers | New single runs of 2400 and 2401. The new terminals do not take two \#16 wires.                                                        |
| 1       | 4-point jumper bar for TB2                                                                         | 2401 at TB2-21 to 24                                                                                                                   |
| 6       | Insulating caps or boots for lifted \#6, 600 V                                                     | 2034 to 2036 in unit 3F, and spares                                                                                                    |
| 2       | 3 A fuse for FU-31 (match the one fitted)                                                          | Spares. The bypass hangs on this fuse.                                                                                                 |
| 2 each  | Step bit, \#7 drill, 1/4-20 tap                                                                    | LCP-1 lost 50 minutes to one broken step bit.                                                                                          |
| 10 ft   | \#6 THWN-2 copper and 6 compression splices                                                        | Only if a wire is short at the new lugs                                                                                                |
| 1       | VXF-055 dV/dt filter, \$1,480, **if approved**                                                     | P-201, fitted in March                                                                                                                 |

Already in the shop: three VX50-4052 drives, the copy keypad, twelve JTD-80 fuses (nine used, three spare) and three restart labels.

##### Bring to the job

Ten personal locks, tags and hasps. Category 2 arc-flash kit and gloves. A 600 V tester and a known source. Torque drivers for 5, 26 and 50 lb-in. 500 V insulation tester. Cordless tools and work lights, because the panel light and receptacle go dead. Magnetic sheet or film to cover drives while drilling. Form SP-07C and 16 numbered tags. Spare batteries for everything.

##### In the shop, Thursday 22 and Friday 23 January

| **No.** | **Do this**                                                                                                                                                                                                                                                                                             | **Record**               | **Initials** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|--------------|
| **S1**  | Match each serial number to its place: -0611 is VFD-201, -0614 is VFD-202, -0183 is VFD-203. Mark the covers.                                                                                                                                                                                           | Serials checked          |              |
| **S2**  | With no power on the drive, take out the **EMC and VAR screws** on all three. Bag and tape them to the old drive box.                                                                                                                                                                                   | 6 screws out             |              |
| **S3**  | Remove the NEMA 1 conduit boxes. Leave the top covers on.                                                                                                                                                                                                                                               |                          |              |
| **S4**  | Move the X2 link from 11-12 to **10-11**. Set S1 to **mA**. Leave the two X1 links in. Fit the 31-41 jumper. (Workbook, part A of each drive sheet.)                                                                                                                                                    | All three done           |              |
| **S5**  | Connect the new drive for VFD-203 (-0183) to the 480 V test outlet, L1, L2, L3 and ground only. Motor terminals empty, covers on, two people. Leave it on for **2 hours with no start command**. It was built in November 2024, and over 12 months without power means the capacitors must be reformed. | On \_\_\_\_ Off \_\_\_\_ |              |
| **S6**  | Do the same for the other two for 15 minutes each. There is no spare drive, so find a bad one now. The keypad may show A0061. Confirm it, because the screws were changed on purpose.                                                                                                                   | No faults                |              |
| **S7**  | Key in the settings from the workbook, one column per drive. The USB port or the 480 V supply will run the keypad. If you use COPY, key P01.01 and all of group 09 by hand and correct every pink cell. Leave P10.10 unlocked.                                                                          | Person 1                 |              |
| **S8**  | The second person reads every setting back against the workbook.                                                                                                                                                                                                                                        | Person 2                 |              |
| **S9**  | After each bench power-up: power off, outlet plug locked, wait 10 minutes, and measure DC+ to DC− and each to ground. Below 50 V before you touch a terminal.                                                                                                                                           | \_\_\_\_ V               |              |
| **S10** | Make a drilling template from a real drive. Compare the holes with Figure 2.                                                                                                                                                                                                                            | Pattern 7.1 x 20.6       |              |
| **S11** | Cut and number the new 2400 and 2401 runs, long enough to reach the new terminals. Make up cord TMP-1.                                                                                                                                                                                                  |                          |              |
| **S12** | Walk the job **with all doors shut**. Find JB-210, unit 3F, DS-OZ2, UPS-P1 circuit 6 and the cord route. Check that every isolation point takes two locks, and that the cord can enter unit 3F and JB-210 through a proper opening with the door closed.                                                | Any problem to Linh      |              |

##### Go or no-go

| **Sunday 25 January, 12:00**                                                                                                                    | **Tuesday 27 January, 12:00**                                                                                                                                                                                          |
|-------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| All the decisions on page 1 are in. Three Class J blocks are in hand. Shop steps S1 to S12 are signed. LSS operator confirmed, feeding stopped. | P-201 has run on its new drive since Monday with no trips. The exhibit has been on two pumps without a break since 08:15 Monday or earlier (36 hours). Virginia has listened. LSS operator confirmed, feeding stopped. |

#### 3 Timetable and stop times

Task times come from the LCP-1 log, without the broken step bit. Getting P-203 to bypass and back is William's 1 h 15 min each way. Two times are estimates: 45 minutes for the common wires, and 50 minutes for a lockout with five isolations (LCP-1 took 40 with two).

[TABLE]

##### Stop times

| **If, at this time**                                                              | **Then**                                                                                                                    |
|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **21:00, both nights.** P-203 is not proven on bypass with the float trip.        | Do not stop the second pump. Put unit 3F back (Part G). The night is off.                                                   |
| **00:30 Wednesday.** VFD-202 is not finished and you have not started on VFD-203. | Leave the old VFD-203 in. Finish VFD-202 and go to Part E.                                                                  |
| **03:30, both nights.** Any drive is not through its point-to-point check.        | Stop. Cap the loose ends, lock that drive's DS switch OFF, go to Part E, skipping E7 and E8. About 40 minutes to two pumps. |
| **04:30 Wednesday.** Part G has not started.                                      | Leave P-203 on the temporary bypass with the float trip. P-201 and P-202 carry the exhibit. Tell Linh, Michelle and LSS.    |
| **05:15, both nights.** Nine hours on one pump.                                   | The limit. Two pumps must be running before this.                                                                           |

#### 4 Isolation points for LCP-2

SP-07 treats the panel as one zone. All five must be off before work starts inside. Each of you puts your own lock and tag on points 1, 2, 3 and DS-203.

|       | **Isolation point**                            | **Voltage**                               | **What it feeds in LCP-2**                                                    | **How**                                                                                              |
|-------|------------------------------------------------|-------------------------------------------|-------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **1** | MCC-4 unit 5B breaker                          | 480 V, 3-phase                            | DS-1 line lugs, PDB-1, all three drives, CPT-1 and its 120 V (1X, TB1-3 to 5) | Lock OFF. DS-1 alone leaves its line lugs live.                                                      |
| **2** | UPS-P1 circuit 6, control room                 | 120 V                                     | TB1-1 and 2, PS-1, panel light, receptacle REC-1                              | Lock OFF. It stays live when 480 V is off.                                                           |
| **3** | DS-OZ2 at the OZ-2 skid, east end of pump room | 120 V from the skid (480 V at the switch) | TB4-11 and 12, CR-OZ contact (OZ1, OZ2)                                       | Lock OFF after LSS has stopped the ozone generator.                                                  |
| **4** | MCC-4 unit 3F, TB3F-1 and TB3F-2               | 120 V from CPT-3F                         | TB4-7 and 8, CR-ES and CR-LL contacts (341, 342)                              | **Cannot be locked, P-203 is running from it.** Wires lifted, capped and tagged in unit 3F (Part A). |
| **5** | MCC-4 unit 3F, M2 line lugs                    | 480 V if M2 closed or failed              | TB5-7, 8, 9 and VFD-203 output (2034 to 2036)                                 | **Same.** Wires lifted, capped and tagged. A contactor is not an isolation.                          |

**Still live, under 50 V:** wire 2401 (+24 V, TB3-1) and the 4 to 20 mA wires from the PLC-2 cabinet. Keep UPS-P1 circuit 4 on. Insulate 2401 whenever it is lifted. A short there can take down the PLC inputs for all three pumps.

**Stored energy:** wait 10 minutes after power is off, then measure the DC bus on every drive, old and new. The old guide gives no waiting time, so use 10 minutes for both.

| **Where**             | **Incident energy** | **Boundary** | **PPE**               |
|-----------------------|---------------------|--------------|-----------------------|
| LCP-2                 | 5.4 cal/cm²         | 3 ft 10 in   | Category 2            |
| MCC-4 units 5B and 3F | 6.1 cal/cm²         | 4 ft 2 in    | Category 2            |
| OZ-2 skid             | 3.0 cal/cm²         | 2 ft 8 in    | Category 1            |
| UPS-P1                | Under 1.2 cal/cm²   |              | Gloves, glasses       |
| MCC-4 main            | Above 40 cal/cm²    |              | **No energized work** |

#### 5 The work, step by step

**Sunday:** A, B, C, D (VFD-201), E, F (VFD-201), G, H. **Tuesday:** A, B, D (VFD-202), D (VFD-203), E, F (VFD-202), G, F (VFD-203), H. Print Parts A to H once for each night.

##### Part A Put P-203 on bypass with its own float trip

P-201 and P-202 stay in AUTO through this part, so the exhibit is on two pumps.

(picture)

Figure 1. Temporary bypass control circuit. Permanent circuit: E-207, rung 321.

| **No.** | **Do this**                                                                                                                                                                                                    | **Record**                       | **Initials** |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|--------------|
| **A1**  | LSS: surge aeration on. Stop the OZ-2 generator at the skid panel. Two pumps must run at least 30 minutes from here.                                                                                           | Ozone off \_\_\_\_               |              |
| **A2**  | HS-203 to OFF. P-203 stopped. SS-203 to OFF. Write down where HV-203D is now.                                                                                                                                  | HV-203D \_\_\_\_                 |              |
| **A3**  | CB-3F OFF. DS-203 OFF at the LCP-2 door. Both of you lock and tag both. Wait 10 minutes for VFD-203 to discharge.                                                                                              | Locks on \_\_\_\_                |              |
| **A4**  | Open unit 3F in category 2 PPE. Prove the tester, test dead on the load side of CB-3F, at M3, M2, TB3F and 2034 to 2036, prove the tester. **The line side of CB-3F stays live. Leave the shutters in place.** | Dead \_\_\_\_                    |              |
| **A5**  | Photograph and tag. Lift 2034, 2035 and 2036 from the M2 line lugs. Write down which wire was on which lug. Cap each one.                                                                                      | L \_\_\_\_ C \_\_\_\_ R \_\_\_\_ |              |
| **A6**  | Lift 341 at TB3F-1 and 342 at TB3F-2. Cap each one.                                                                                                                                                            |                                  |              |
| **A7**  | Run cord TMP-1. Black: TB3F-1 to JB-210:5. White taped red: TB3F-2 to JB-210:6. Green: ground at both ends. JB-210:1 and 2 are in use at 24 V. Keep clear of them.                                             |                                  |              |
| **A8**  | Meter from TB3F-1 to TB3F-2: closed with the float up, open with the float down.                                                                                                                               | Up \_\_\_\_ Down \_\_\_\_        |              |
| **A9**  | Log all eight items on form SP-07C, a numbered tag at each end.                                                                                                                                                | 8 items                          |              |
| **A10** | Close unit 3F. Take your locks off CB-3F. **Leave them on DS-203.** Sign on the door: "Temporary bypass. Do not turn SS-203 to DRIVE. E-stops do not stop P-203. To stop: SS-203 to OFF."                      | Sign on                          |              |
| **A11** | Set HV-203D where it was for the quarterly test. CB-3F ON, SS-203 to BYPASS. P-203 starts at full voltage. Set HV-203D for 24 psi on PI-203 (43.6 A on 20 November). Never below 22 psi.                       | \_\_\_\_ psi \_\_\_\_ A          |              |
| **A12** | **Prove the trip.** Drop the float. M3 must drop and PL-31 go out. Turn SS-203 to OFF, let the float up, wait for the pump to stop, then BYPASS again.                                                         | Trips \_\_\_\_                   |              |
| **A13** | At least 30 minutes after the ozone stopped: HS-201 to OFF, then HS-202 to OFF. **Write down the time. The 9-hour clock has started.** Trim HV-203D to hold 22 psi or more.                                    | Clock start \_\_\_\_             |              |
| **A14** | Read FIT-210 while it still has power. At least 1,050 gpm, about 1,150 expected. If not, HS-201 and HS-202 back to AUTO and stop here.                                                                         | \_\_\_\_ gpm                     |              |

##### Part B Lock out LCP-2 and test dead

[TABLE]

##### Part C Sunday only: move the duct, rewire the commons

(picture)

Figure 2. Drive positions, inches. The manual asks for 2.0 at the sides and 4.0 above and below.

| **No.** | **Do this**                                                                                                                                                   | **Record**    | **Initials** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|--------------|
| **C1**  | Cover all three drives and the terminal strips against chips.                                                                                                 | Covered       |              |
| **C2**  | Raise WD-2 by **1.5 in**. Drill and tap new 10-32 holes. Clear height between WD-2 and WD-3 must be at least 29.3 in. It is 28.0 now.                         | \_\_\_\_ in   |              |
| **C3**  | Vacuum. Check the tops of the drives for chips.                                                                                                               |               |              |
| **C4**  | Workbook, sheet **Common wires**, steps 1 to 18, in order. Figure 3 shows what changes.                                                                       | Sheet signed  |              |
| **C5**  | **Hold point.** Both of you check the sheet is complete. From here VFD-202 and VFD-203 can run again on their old drives even if VFD-201 is out of the panel. | Both \_\_\_\_ |              |

(picture)

Figure 3. The relays leave the drive and move to PS-1. The X2 link moves to 10-11.

##### Part D Change one drive

Same steps for each drive. Use the workbook sheet for that drive. Repeat in full for VFD-203 on Tuesday.

[TABLE]

##### Part E Inspect, close and energize

[TABLE]

##### Part F Start up a new drive

VFD-203 comes after Part G, because its motor is not connected until then. No identification run is needed in scalar control. If a new drive trips in this part, isolate it and leave it for another night. Opening LCP-2 again would put the exhibit back on one pump, and the 36-hour rule does not allow that.

| **No.** | **Do this**                                                                                                                                                                                                                                        | **Record**                | **Initials** |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|--------------|
| **F1**  | HS to OFF, DS switch ON. **VFD-203:** this is its first power. Confirm A0061 if it shows. No faults.                                                                                                                                               | Faults \_\_\_\_           |              |
| **F2**  | Read back every workbook setting on the keypad.                                                                                                                                                                                                    | Read back \_\_\_\_        |              |
| **F3**  | HMI, stopped: drive OK = 1, running = 0, speed 0, amps 0. Open the DS switch until the keypad goes dark: drive OK goes to 0 and the alarm comes. Close it again.                                                                                   | OK drops \_\_\_\_         |              |
| **F4**  | **VFD-203 only, enable.** SS-203 still at OFF. LSS gives the run command, HS-203 to AUTO: the drive must **not** start. HS-203 to OFF. SS-203 to DRIVE.                                                                                            | Stays off \_\_\_\_        |              |
| **F5**  | **VFD-203 only, direction.** Shaft still. HS-203 to AUTO, and back to OFF at 5 Hz. If it turns the wrong way, lock CB-3F and DS-203, wait 10 minutes, test dead and swap two wires at the M2 line lugs in unit 3F. LCP-2 stays closed and running. | Right way \_\_\_\_        |              |
| **F6**  | LSS gives the run command, HS to AUTO. Let it ramp. No trip, no noise, pressure rises.                                                                                                                                                             |                           |              |
| **F7**  | At three steady speeds, compare keypad and HMI (workbook, Meter values). Within 0.5 Hz and 1 A.                                                                                                                                                    | Table below               |              |
| **F8**  | Amps near 54 Hz against the old drive: P-201 39.2 A, P-202 38.6 A. P-203 has no reading. It must stay below 46.0 A.                                                                                                                                | \_\_\_\_ A at \_\_\_\_ Hz |              |
| **F9**  | Key P10.10 = 1. Fix a restart label at the motor. Leave HS in AUTO.                                                                                                                                                                                | Locked, labeled           |              |

| **Drive**   | **Keypad Hz / HMI Hz** | **Keypad A / HMI A** | **Keypad Hz / HMI Hz** | **Keypad A / HMI A** | **Keypad Hz / HMI Hz** | **Keypad A / HMI A** |
|-------------|------------------------|----------------------|------------------------|----------------------|------------------------|----------------------|
| **VFD-201** | /                      | /                    | /                      | /                    | /                      | /                    |
| **VFD-202** | /                      | /                    | /                      | /                    | /                      | /                    |
| **VFD-203** | /                      | /                    | /                      | /                    | /                      | /                    |

##### Part G P-203 back to its drive, temporary wiring out

P-201 and P-202 carry the exhibit. Confirm both are running before you start.

[TABLE]

##### Part H Hand back

| **No.** | **Do this**                                                                                                                                                          | **Record**        | **Initials** |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|--------------|
| **H1**  | All three HS in AUTO. LSS picks the running pair: Sunday night P-201 and P-202, so the new drive gets its run. After Tuesday P-202 and P-203, with P-201 as standby. |                   |              |
| **H2**  | LSS restarts ozone after 60 minutes of steady two-pump flow: DS-OZ2 ON, then the skid panel. Aeration stays on until two pumps have run for two hours.               | Ozone on \_\_\_\_ |              |
| **H3**  | Photograph each drive, terminals and fuse block. Initial the workbook sheets. File form SP-07C.                                                                      |                   |              |
| **H4**  | Tell LSS and Linh: what is running, what is not, any open item. Write it on the door if a drive is left isolated.                                                    | Told \_\_\_\_     |              |

#### 6 If it goes badly

The way back is always a pump that is not being worked on. On Sunday that is P-202 or the old P-203. On Tuesday it is P-201 on its new drive. Putting an old drive back takes about 3 h 15 min, so it is never the quick answer.

[TABLE]

##### Keypad codes you are most likely to see

| **Code**                          | **Meaning**                    | **Look at**                                          |
|-----------------------------------|--------------------------------|------------------------------------------------------|
| **A0042**                         | 24 V overload                  | Anything but the link on terminal 10. Is 2114 gone?  |
| **A0050**                         | Safe torque off open           | The two factory links at X1                          |
| **A0061**                         | EMC or VAR screw changed       | Confirm on the keypad. Expected once.                |
| **F0022 / F0003**                 | Input phase loss, undervoltage | Fuse not seated, DS switch, L1 to L3 lugs            |
| **F0024**                         | Motor ground fault             | Motor or cable. Leave it isolated for another night. |
| **F0035**                         | Motor overload                 | P09.02, or HV-203D for P-203                         |
| **F0081, or runs at 48 or 45 Hz** | Speed signal lost              | S1 at mA, P04.01, wires 2x20 and 2x21                |
| **Ready, but will not run**       | No run or no enable            | HS, CR-ES, link 10-11, P01.01, P03.02. P-203: M2.    |

#### 7 After the job

- **Monday 26 and Wednesday 28 January:** Virginia listens in the theater. Monday is the test of P-201 at 2 kHz. Wednesday is the normal pair, before the sleepover.

- **When the filter comes (mid-March if ordered by 21 January):** fit it to P-201 and change P10.01 from 2 to 4. It needs another lockout and one-pump night.

- **First hot week:** read the air temperature at the drive inlets with the door shut. The new drives must not see more than 50 °C. The old ones saw 46 °C.

- **HAND has no low-level trip on any of the three pumps.** This is how the panel is built today and the new drives do not change it. CR-LL has unused contacts that could go in the enable wires. Until that is done, HAND should be tagged "not for use". Linh to decide.

- **Drawings to mark up:** E-201 and E-202 (drives, Class J fuses, VFD-203 now 52 A, 2034 and 2036 as found), E-203 (TB2-9 and 0V), E-204 to E-206 (all drive terminals, relay supply, 2222 and 2223), E-208 (WD-2 and drive positions), E-209 (2400 and 2401 routing, TB2-21 to 24, bill of material).

#### 8 Why the plan is what it is

| **Question**                              | **Answer**                                                                                                                                                                                                                                                     |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Two drives on Sunday, one on Tuesday?** | No. Sunday also carries the duct and the common wires. With P-201 and P-202 both changed, that is 9 h 5 min on one pump. With P-202 left old it fits the 9 hours, but the last pump is not back until about 07:25, and the pump room has to be clear at 07:00. |
| **Why P-201 first?**                      | On both nights the pump that stops the clock is then one nobody touched that night. P-201 also gets two days of running before Tuesday depends on it.                                                                                                          |
| **Why not 8 kHz?**                        | At 46 °C in the panel a VX50-4052 carries 41.1 A at 8 kHz. P-201 has reached 42.7 A and P-202 41.9 A. P-203 has reached 41.0 A, which leaves nothing. Cable limits at 8 kHz are 80, 80 and 150 ft. The runs are 165, 138 and 160 ft.                           |
| **Why 2 kHz on P-201?**                   | Its cable is 165 ft. The limit at 4 kHz with the load reactor is 150 ft, at 2 kHz 200 ft. With the dV/dt filter 4 kHz is allowed to 500 ft. 8 kHz is not permitted with the filter, so no purchase brings 8 kHz back.                                          |
| **Why keep the line reactors?**           | Without one the drive draws 62 A, and the wire must carry 125 % of that, 77.5 A (NEC 430.122). The \#6 is good for 65 A. With the reactor it is 49 A and 61.3 A. The distributor is right about the warranty only.                                             |
| **Why move the relays to PS-1?**          | They take 146 mA. The new drive gives 100 mA for everything. On overload it reads every input as open and the pump stops.                                                                                                                                      |

##### Assumed, to be confirmed

- Units 5B and DS-OZ2 can take two padlocks. The cord can enter unit 3F and JB-210 through a proper opening (step S12).

- TB2-20 has four usable points, as E-209 says. If one is taken, jumper to spare TB2-25.

- The holes in the drive are centered on its body (step S10). The manual gives the pattern but not its position.

- LSS can choose the running pair and give run commands from the HMI without a change to the PLC program.

- LCP-1 times hold for a crew that is new to LCP-2. The spare time each night is there for this.

- The insulation test value (500 V, 5 megohms) and the NEC figures are standard practice. They are not in the job folder.

##### Approvals

| **Role**                   | **Name**         | **Signature** | **Date** |
|----------------------------|------------------|---------------|----------|
| Prepared by                |                  |               |          |
| Facilities and Engineering | Linh Davis       |               |          |
| Safety, SP-07              | Michelle Garrett |               |          |
| Life Support Systems       | Virginia Nguyen  |               |          |
| Curator of Fishes          | Joyce Taylor     |               |          |
| Crew                       | Anthony Campbell |               |          |
| Crew                       | Samantha Foster  |               |          |

## LCP-2\_termination\_schedule\_and\_settings.xlsx

[Open the file](output/LCP-2_termination_schedule_and_settings.xlsx) · Excel workbook, 45 KB

**Sheet: Start here**

| LCP-2 drive change: terminations and settings |   |   |
|---|---|---|
| Ostrander AF300 to Halvorsen VX50-4052, P-201, P-202 and P-203. Use with the Word procedure, which gives the order of work, the lockout and the stop times. |   |   |
| Sheet | What it is for | When |
| Common wires | Wires 2400, 2401, 2114 and the relay return | Sunday 25 January, before VFD-201 is removed |
| VFD-201 wires | Every wire on the P-201 drive, old terminal to new | Sunday 25 January |
| VFD-202 wires | Every wire on the P-202 drive | Tuesday 27 January |
| VFD-203 wires | Every wire on the P-203 drive | Tuesday 27 January |
| 3F temporary | Wires lifted and added at MCC-4 unit 3F and JB-210 so P-203 can run on bypass | Both nights, start and end |
| Settings | Every VX50 setting for all three drives, with entry and read-back boxes | Shop, then read back at the panel |
| Meter values | What the HMI should show, and the mA behind it | Start-up |
| Why | The calculations behind the settings and the parts | Reference |
| Where these drives catch people out |   |   |
| EMC and VAR screws | Take both out of every drive. The 480 V supply is resistance grounded (NGR-4). With the screws in, one ground fault can destroy the drive. |   |
| DI link at X2 | Move the factory link from 11-12 to 10-11. Wire 2400 goes to 12 (DGND), never to 11 or 10. Never join 10 (+24V) of two drives. |   |
| Relay terminals | The order is reversed. Old R1A, R1B, R1C is 12, 13, 14. New RO1 is 31 common, 32 N.C., 33 N.O. Follow the number, not the position. |   |
| DI2 | Factory setting is start reverse. Wire 2111 (enable) lands here. Set P03.02 = 2 before the drive sees 480 V at the panel. |   |
| One wire per terminal | X1 to X4 take one wire, or two #18 in one twin ferrule. Two #16 wires do not fit. The 2400 and 2401 chains become single runs from the terminal strip. |   |
| Wire 2114 | Does not go to the new drive. The relays take more than terminal 10 can supply. They move to PS-1. |   |
| VFD-202, 2222 and 2223 | They are swapped on the old drive (2222 on 10, 2223 on 9) and the old settings match that. On the new drive, 2222 goes to 25 and 2223 to 26. |   |
| VFD-203, 2034 and 2036 | They are crossed on the old drive, and the pump turns the right way. Keep them crossed: 2036 on T1, 2034 on T3. |   |
| Shields | Grounded at the PLC end. Do not land them on terminal 28. |   |
| COPY on the keypad | Does not carry P01.01 or group 09. The three drives also differ in other places. Read back every line on the Settings sheet. |   |
| Marks and sources |   |   |
| Yellow | Different from the drawing, from factory, or from a straight swap. Read the note. |   |
| Landed / Checked | Landed: initials of the person who made the termination. Checked: the other person, after a tug test and point-to-point check. |   |
| Sources | Drawings E-201 to E-209 rev D, field survey and parameter read-out of 18 December 2025, AF3-UG-07, VX50-IM-480-E, PLC-2 I/O list rev 14. |   |

**Sheet: Common wires**

| Common wires: 2400, 2401 and the relay supply |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sunday 25 January, after the panel is tested dead and the duct is moved, before VFD-201 comes out. When this sheet is signed, VFD-202 and VFD-203 can run again whatever happens to VFD-201. |   |   |   |   |   |   |   |   |
| Step | Wire | From | To | Do this | Wire and end | Landed | Checked | Why |
| 1. Relay supply moves from VFD-201 to PS-1 |   |   |   |   |   |   |   |   |
| 1 | 2114 | VFD-201:6 | TB2-14 | Remove this wire completely | #16 |   |   | CR-LL 62, PL-21 22 and CR-OZ 62 mA make 146 mA. Terminal 10 of the VX50 gives 100 mA. On overload it reads every input as open and the pump stops. |
| 2 | 2114 (new) | TB2-9 (FU-12, 2 A) | TB2-14 | Add | #16, single ferrules |   |   | Spare fused 24 V from PS-1. Jumper TB2-14 to TB2-16 stays. |
| 3 | 2400, relay return | CR-LL:13, CR-OZ:13, PL-21 | TB2-20 | Lift at TB2-20. Land on the open TB2-2 point. Renumber 0V at both ends | existing #16 |   |   | It is one conductor. Now the relays sit wholly on PS-1, and 2400 belongs only to the drives. |
| 4 | check | TB2-2 | TB2-20 | Ohmmeter, must read open |   |   |   | PS-1 0V and 2400 are not bonded. Keep it that way. If not open, the return is on the wrong terminal. |
| 2. Wire 2400 becomes one run to each drive from TB2-20 (four jumpered points) |   |   |   |   |   |   |   |   |
| 5 | 2400 | old chain | VFD-201:5, VFD-202:5, VFD-203:5, HS-203 / CR-ES | Remove all chain wires between these points | #16 |   |   | A VX50 terminal will not take two #16 wires. A chain through a drive would also drop the other pumps when that drive is out. |
| 6 | 2400 (new) | TB2-20 point 1 | VFD-201 (new) X2:12 | Run now, land with VFD-201 | #16, single ferrule |   |   |   |
| 7 | 2400 (new) | TB2-20 point 2 | VFD-202:5 (old drive) | Run and land. Leave slack to reach X2:12 on Tuesday | #16, single ferrule |   |   |   |
| 8 | 2400 (new) | TB2-20 point 3 | VFD-203:5 (old drive) | Run and land. Leave slack to reach X2:12 on Tuesday | #16, single ferrule |   |   |   |
| 9 | 2400 (new) | TB2-20 point 4 | HS-203 / CR-ES common | Run and land | #16, single ferrule |   |   | HS-201 and HS-202 commons are jumpered at HS-203. The wire from here to PLC O:3 COM stays. If a TB2-20 point is taken, jumper on TB2-25. |
| 3. Wire 2401 becomes one run to each drive from TB2-21 to 24. LIVE 24 V from the PLC cabinet |   |   |   |   |   |   |   |   |
| 10 | jumper bar | TB2-21 | TB2-22, 23, 24 | Fit a 4-point jumper bar |   |   |   | Spare points today. |
| 11 | 2401 | old chain | TB3-1, VFD-201:14/16, VFD-202:14/16, VFD-203:14/16 | Remove the wires between TB3-1 and VFD-201 and between drives. Keep the 14-16 jumpers on VFD-202 and VFD-203 | #16 |   |   | Lift at TB3-1 first and insulate. |
| 12 | 2401 (new) | TB2-22 | VFD-201 (new) X4:31 | Run now, land with VFD-201 | #18, twin ferrule at drive |   |   |   |
| 13 | 2401 (new) | TB2-23 | VFD-202:14 (old drive) | Run and land. Leave slack to reach X4:31 | #18, single ferrule for now |   |   |   |
| 14 | 2401 (new) | TB2-24 | VFD-203:14 (old drive) | Run and land. Leave slack to reach X4:31 | #18, single ferrule for now |   |   |   |
| 15 | 2401 (new) | TB3-1 | TB2-21 | Add, and land TB3-1 last | #16, single ferrules |   |   | TB3-1 is the live end. |
| 4. Prove it before touching a drive |   |   |   |   |   |   |   |   |
| 16 | 2400 | TB2-20 | VFD-202:5, VFD-203:5, HS-203, PLC O:3 COM | Continuity, under 1 ohm each |   |   |   |   |
| 17 | 2401 | TB2-21 | VFD-202:14 and 16, VFD-203:14 and 16 | 24 V DC present to PLC field common, all four |   |   |   | This is a voltage check because 2401 is live. |
| 18 | 2114 / 0V | TB2-14 | TB2-2 | No short. Reads the relay coils |   |   |   | Float up, so CR-LL is in circuit. |

**Sheet: VFD-201 wires**

| VFD-201 (P-201): old drive to new |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Sunday 25 January. Old AF300-4052, new VX50-4052-N1, planned serial VX4-2537-0611. Panel locked out and tested dead. Drawings E-202 and E-204. Tag every wire before lifting it. |   |   |   |   |   |   |   |   |   |
| Wire | Other end | OLD terminal<br>(as found) | NEW terminal | Do this | Wire and end | Torque<br>lb-in | Landed | Checked | Note |
| A. On the bench, before the drive goes to the panel |   |   |   |   |   |   |   |   |   |
| EMC screw | Left of L1, lower cover |   | out | Remove, bag and tag |   |   |   |   | Supply is resistance grounded. Manual 4.1. |
| VAR screw | Left of L1, lower cover |   | out | Remove, bag and tag |   |   |   |   | Both screws, not just EMC. |
| Link at X2 |   |   | 10-11 | Move from 11-12 to 10-11 | factory link | 5 |   |   | Sink inputs. The panel contacts switch to common, as they did on the AF300. |
| Switch S1 | Beside X3 |   | mA | Move from V to mA |   |   |   |   | AI1 is 4 to 20 mA. Must match P04.01 = 1. S2 stays as shipped. |
| Links at X1 |   |   | 1-2 and 1-3 | Leave both in | factory links |   |   |   | Safe torque off is not used. The E-stop stays on the enable input, as today. Nothing else lands on X1. |
| Jumper 2401 | X4:31 to X4:41 |   | 31 and 41 | Make up on the bench | #18, twin ferrule at 31, single at 41 | 5 |   |   | The free leg of the twin ferrule takes the 2401 run from the terminal strip. |
| B. Fuse block FB-1 |   |   |   |   |   |   |   |   |   |
| DS-201 phase 1 | DS-201 load side 1 | FB-1 line 1 | FB-1 line 1 | Move to new Class J block | #6 | block label |   |   | New 100 A frame Class J block with JTD-80-ID fuses. The old Class R block and fuses do not give the drive its short-circuit rating. |
| DS-201 phase 2 | DS-201 load side 2 | FB-1 line 2 | FB-1 line 2 | Move to new Class J block | #6 | block label |   |   | Keep the phase order. |
| DS-201 phase 3 | DS-201 load side 3 | FB-1 line 3 | FB-1 line 3 | Move to new Class J block | #6 | block label |   |   | Keep the phase order. |
| 201F1 | LR-1 line 1 | FB-1 load 1 | FB-1 load 1 | Move to new Class J block | #6 | block label |   |   | LR-1 stays in. |
| 201F2 | LR-1 line 2 | FB-1 load 2 | FB-1 load 2 | Move to new Class J block | #6 | block label |   |   |   |
| 201F3 | LR-1 line 3 | FB-1 load 3 | FB-1 load 3 | Move to new Class J block | #6 | block label |   |   |   |
| C. Power and ground |   |   |   |   |   |   |   |   |   |
| 2011 | LR-1 load 1 | L1 | L1 | Move | #6, strip to suit lug | 50 |   |   | Supply goes to L terminals only. |
| 2012 | LR-1 load 2 | L2 | L2 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2013 | LR-1 load 3 | L3 | L3 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2014 | LDR-1 line 1 | T1 | T1 | Move | #6, strip to suit lug | 50 |   |   | LDR-1 stays in. The motor cable is too long without it. |
| 2015 | LDR-1 line 2 | T2 | T2 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2016 | LDR-1 line 3 | T3 | T3 | Move | #6, strip to suit lug | 50 |   |   |   |
| Ground | Panel ground bar | ground lug | PE | Move | #10 green | 26 |   |   |   |
| D. Control: old terminals 1 to 6 |   |   |   |   |   |   |   |   |   |
| 2110 | HS-201 and PLC O:3/0 | 1 RUN | X2:13  DI1 | Move | #16, single ferrule | 5 |   |   | Run. P03.01 = 1. |
| 2111 | CR-ES 9-5 | 2 ENABLE | X2:14  DI2 | Move | #16, single ferrule | 5 |   |   | Enable. P03.02 = 2. Factory setting is start reverse. |
| 2112 | PLC O:3/4 | 3 RESET | X2:15  DI3 | Move | #16, single ferrule | 5 |   |   | Fault reset. P03.03 = 3. |
| 2113 | HS-201 HAND, 2nd block | 4 MS1 | X2:16  DI4 | Move | #16, single ferrule | 5 |   |   | Fixed 50 Hz in HAND. P03.04 = 4. |
| 2400 | TB2-20 point 1 | 5 COM | X2:12  DGND | Land the new single 2400 run | #16, single ferrule | 5 |   |   | One wire only. The old chain from drive to drive is taken out on Sunday, see Common wires. |
| 2114 | TB2-14 | 6 +24V | none | Remove this wire |   |   |   |   | The float, flow switch and relays move to PS-1, see Common wires. Terminal 10 holds only the link. |
| E. Analog: old terminals 7 to 11 |   |   |   |   |   |   |   |   |   |
| 2120 | TB3-2, PLC O:5.0 (+) | 7 AI+ | X3:20  AI1 | Move | #18 TSP, single ferrule | 5 |   |   | Speed reference. S1 at mA. |
| 2121 | TB3-3, PLC AO COM | 8 AI COM | X3:21  AGND | Move | #18 TSP, single ferrule | 5 |   |   |   |
| 2122 | TB3-4, PLC I:4.0 speed | 9 AO1 | X3:25  AO1 | Move | #18 TSP, single ferrule | 5 |   |   | Output speed. |
| 2123 | TB3-5, PLC I:4.1 amps | 10 AO2 | X3:26  AO2 | Move | #18 TSP, single ferrule | 5 |   |   | Output current. |
| 2124 | TB3-6, PLC AI COM | 11 AO COM | X3:27  AGND | Move | #18 TSP, single ferrule | 5 |   |   |   |
| Shields, 2 | Grounded at PLC-2 | not landed | none | Insulate and fold back |   |   |   |   | Do not use terminal 28. One end only. |
| F. Relays: old terminals 12 to 16 |   |   |   |   |   |   |   |   |   |
| 2130 | TB3-7, PLC I:2/0 drive OK | 12 R1A (N.O.) | X4:33  RO1A | Move | #16, single ferrule | 5 |   |   | P07.01 = 4, closed when healthy. Open on fault or no power, as today. |
| none |   | 13 R1B (N.C.) | none (X4:32) | Leave empty |   |   |   |   |   |
| 2401 | TB2-22 | 14 R1C (common) | X4:31  RO1C | Land the new single 2401 run | #18 in the twin ferrule with the jumper | 5 |   |   | 24 V from the PLC cabinet. Still live with LCP-2 locked out. Keep it insulated until landed. |
| 2131 | TB3-8, PLC I:2/1 running | 15 R2A (N.O.) | X4:43  RO2A | Move | #16, single ferrule | 5 |   |   | P07.02 = 2. |
| 2401 | Jumper from X4:31 | 16 R2C (common) | X4:41  RO2C | Land the bench-made jumper | #18, single ferrule | 5 |   |   | Old jumper 14-16 goes with the old drive. |
| G. These stay empty. Look before the cover goes on |   |   |   |   |   |   |   |   |   |
| X2 |   |   | 17, 18 | Confirm empty |   |   |   |   |   |
| X3 |   |   | 22, 23, 24, 28 | Confirm empty |   |   |   |   |   |
| X4 |   |   | 32, 42 | Confirm empty |   |   |   |   |   |

**Sheet: VFD-202 wires**

| VFD-202 (P-202): old drive to new |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tuesday 27 January. Old AF300-4052, new VX50-4052-N1, planned serial VX4-2537-0614. Panel locked out and tested dead. Drawings E-202 and E-205. Tag every wire before lifting it. |   |   |   |   |   |   |   |   |   |
| Wire | Other end | OLD terminal<br>(as found) | NEW terminal | Do this | Wire and end | Torque<br>lb-in | Landed | Checked | Note |
| A. On the bench, before the drive goes to the panel |   |   |   |   |   |   |   |   |   |
| EMC screw | Left of L1, lower cover |   | out | Remove, bag and tag |   |   |   |   | Supply is resistance grounded. Manual 4.1. |
| VAR screw | Left of L1, lower cover |   | out | Remove, bag and tag |   |   |   |   | Both screws, not just EMC. |
| Link at X2 |   |   | 10-11 | Move from 11-12 to 10-11 | factory link | 5 |   |   | Sink inputs. The panel contacts switch to common, as they did on the AF300. |
| Switch S1 | Beside X3 |   | mA | Move from V to mA |   |   |   |   | AI1 is 4 to 20 mA. Must match P04.01 = 1. S2 stays as shipped. |
| Links at X1 |   |   | 1-2 and 1-3 | Leave both in | factory links |   |   |   | Safe torque off is not used. The E-stop stays on the enable input, as today. Nothing else lands on X1. |
| Jumper 2401 | X4:31 to X4:41 |   | 31 and 41 | Make up on the bench | #18, twin ferrule at 31, single at 41 | 5 |   |   | The free leg of the twin ferrule takes the 2401 run from the terminal strip. |
| B. Fuse block FB-2 |   |   |   |   |   |   |   |   |   |
| DS-202 phase 1 | DS-202 load side 1 | FB-2 line 1 | FB-2 line 1 | Move to new Class J block | #6 | block label |   |   | New 100 A frame Class J block with JTD-80-ID fuses. The old Class R block and fuses do not give the drive its short-circuit rating. |
| DS-202 phase 2 | DS-202 load side 2 | FB-2 line 2 | FB-2 line 2 | Move to new Class J block | #6 | block label |   |   | Keep the phase order. |
| DS-202 phase 3 | DS-202 load side 3 | FB-2 line 3 | FB-2 line 3 | Move to new Class J block | #6 | block label |   |   | Keep the phase order. |
| 202F1 | LR-2 line 1 | FB-2 load 1 | FB-2 load 1 | Move to new Class J block | #6 | block label |   |   | LR-2 stays in. |
| 202F2 | LR-2 line 2 | FB-2 load 2 | FB-2 load 2 | Move to new Class J block | #6 | block label |   |   |   |
| 202F3 | LR-2 line 3 | FB-2 load 3 | FB-2 load 3 | Move to new Class J block | #6 | block label |   |   |   |
| C. Power and ground |   |   |   |   |   |   |   |   |   |
| 2021 | LR-2 load 1 | L1 | L1 | Move | #6, strip to suit lug | 50 |   |   | Supply goes to L terminals only. |
| 2022 | LR-2 load 2 | L2 | L2 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2023 | LR-2 load 3 | L3 | L3 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2024 | LDR-2 line 1 | T1 | T1 | Move | #6, strip to suit lug | 50 |   |   | LDR-2 stays in. The motor cable is too long without it. |
| 2025 | LDR-2 line 2 | T2 | T2 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2026 | LDR-2 line 3 | T3 | T3 | Move | #6, strip to suit lug | 50 |   |   |   |
| Ground | Panel ground bar | ground lug | PE | Move | #10 green | 26 |   |   |   |
| D. Control: old terminals 1 to 6 |   |   |   |   |   |   |   |   |   |
| 2210 | HS-202 and PLC O:3/1 | 1 RUN | X2:13  DI1 | Move | #16, single ferrule | 5 |   |   | Run. P03.01 = 1. |
| 2211 | CR-ES 10-6 | 2 ENABLE | X2:14  DI2 | Move | #16, single ferrule | 5 |   |   | Enable. P03.02 = 2. Factory setting is start reverse. |
| 2212 | PLC O:3/5 | 3 RESET | X2:15  DI3 | Move | #16, single ferrule | 5 |   |   | Fault reset. P03.03 = 3. |
| 2213 | HS-202 HAND, 2nd block | 4 MS1 | X2:16  DI4 | Move | #16, single ferrule | 5 |   |   | Fixed 50 Hz in HAND. P03.04 = 4. |
| 2400 | TB2-20 point 2 | 5 COM | X2:12  DGND | Move the single 2400 run here | #16, single ferrule | 5 |   |   | One wire only. The old chain from drive to drive is taken out on Sunday, see Common wires. |
| none |   | 6 +24V | none | Nothing to move |   |   |   |   | Terminal 10 holds only the link. |
| E. Analog: old terminals 7 to 11 |   |   |   |   |   |   |   |   |   |
| 2220 | TB3-12, PLC O:5.1 (+) | 7 AI+ | X3:20  AI1 | Move | #18 TSP, single ferrule | 5 |   |   | Speed reference. S1 at mA. |
| 2221 | TB3-13, PLC AO COM | 8 AI COM | X3:21  AGND | Move | #18 TSP, single ferrule | 5 |   |   |   |
| 2222 | TB3-14, PLC I:4.2 speed | 10 AO2 | X3:25  AO1 | Move, crosses over | #18 TSP, single ferrule | 5 |   |   | As found on 10, drawing says 9. This is the SPEED wire to the PLC, so it goes to AO1. |
| 2223 | TB3-15, PLC I:4.3 amps | 9 AO1 | X3:26  AO2 | Move, crosses over | #18 TSP, single ferrule | 5 |   |   | As found on 9, drawing says 10. This is the AMPS wire to the PLC, so it goes to AO2. |
| 2224 | TB3-16, PLC AI COM | 11 AO COM | X3:27  AGND | Move | #18 TSP, single ferrule | 5 |   |   |   |
| Shields, 2 | Grounded at PLC-2 | not landed | none | Insulate and fold back |   |   |   |   | Do not use terminal 28. One end only. |
| F. Relays: old terminals 12 to 16 |   |   |   |   |   |   |   |   |   |
| 2230 | TB3-17, PLC I:2/2 drive OK | 12 R1A (N.O.) | X4:33  RO1A | Move | #16, single ferrule | 5 |   |   | P07.01 = 4, closed when healthy. Open on fault or no power, as today. |
| none |   | 13 R1B (N.C.) | none (X4:32) | Leave empty |   |   |   |   |   |
| 2401 | TB2-23 | 14 R1C (common) | X4:31  RO1C | Move the single 2401 run here | #18 in the twin ferrule with the jumper | 5 |   |   | 24 V from the PLC cabinet. Still live with LCP-2 locked out. Keep it insulated until landed. |
| 2231 | TB3-18, PLC I:2/3 running | 15 R2A (N.O.) | X4:43  RO2A | Move | #16, single ferrule | 5 |   |   | P07.02 = 2. |
| 2401 | Jumper from X4:31 | 16 R2C (common) | X4:41  RO2C | Land the bench-made jumper | #18, single ferrule | 5 |   |   | Old jumper 14-16 goes with the old drive. |
| G. These stay empty. Look before the cover goes on |   |   |   |   |   |   |   |   |   |
| X2 |   |   | 17, 18 | Confirm empty |   |   |   |   |   |
| X3 |   |   | 22, 23, 24, 28 | Confirm empty |   |   |   |   |   |
| X4 |   |   | 32, 42 | Confirm empty |   |   |   |   |   |

**Sheet: VFD-203 wires**

| VFD-203 (P-203): old drive to new |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tuesday 27 January. Old AF300-4065, new VX50-4052-N1, planned serial VX4-2446-0183. Panel locked out and tested dead. Drawings E-202 and E-206. Tag every wire before lifting it. |   |   |   |   |   |   |   |   |   |
| Wire | Other end | OLD terminal<br>(as found) | NEW terminal | Do this | Wire and end | Torque<br>lb-in | Landed | Checked | Note |
| A. On the bench, before the drive goes to the panel |   |   |   |   |   |   |   |   |   |
| EMC screw | Left of L1, lower cover |   | out | Remove, bag and tag |   |   |   |   | Supply is resistance grounded. Manual 4.1. |
| VAR screw | Left of L1, lower cover |   | out | Remove, bag and tag |   |   |   |   | Both screws, not just EMC. |
| Link at X2 |   |   | 10-11 | Move from 11-12 to 10-11 | factory link | 5 |   |   | Sink inputs. The panel contacts switch to common, as they did on the AF300. |
| Switch S1 | Beside X3 |   | mA | Move from V to mA |   |   |   |   | AI1 is 4 to 20 mA. Must match P04.01 = 1. S2 stays as shipped. |
| Links at X1 |   |   | 1-2 and 1-3 | Leave both in | factory links |   |   |   | Safe torque off is not used. The E-stop stays on the enable input, as today. Nothing else lands on X1. |
| Jumper 2401 | X4:31 to X4:41 |   | 31 and 41 | Make up on the bench | #18, twin ferrule at 31, single at 41 | 5 |   |   | The free leg of the twin ferrule takes the 2401 run from the terminal strip. |
| B. Fuse block FB-3 |   |   |   |   |   |   |   |   |   |
| DS-203 phase 1 | DS-203 load side 1 | FB-3 line 1 | FB-3 line 1 | Move to new Class J block | #6 | block label |   |   | New 100 A frame Class J block with JTD-80-ID fuses. The old Class R block and fuses do not give the drive its short-circuit rating. |
| DS-203 phase 2 | DS-203 load side 2 | FB-3 line 2 | FB-3 line 2 | Move to new Class J block | #6 | block label |   |   | Keep the phase order. |
| DS-203 phase 3 | DS-203 load side 3 | FB-3 line 3 | FB-3 line 3 | Move to new Class J block | #6 | block label |   |   | Keep the phase order. |
| 203F1 | LR-3 line 1 | FB-3 load 1 | FB-3 load 1 | Move to new Class J block | #6 | block label |   |   | LR-3 stays in. |
| 203F2 | LR-3 line 2 | FB-3 load 2 | FB-3 load 2 | Move to new Class J block | #6 | block label |   |   |   |
| 203F3 | LR-3 line 3 | FB-3 load 3 | FB-3 load 3 | Move to new Class J block | #6 | block label |   |   |   |
| C. Power and ground |   |   |   |   |   |   |   |   |   |
| 2031 | LR-3 load 1 | L1 | L1 | Move | #6, strip to suit lug | 50 |   |   | Supply goes to L terminals only. |
| 2032 | LR-3 load 2 | L2 | L2 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2033 | LR-3 load 3 | L3 | L3 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2036 | TB5-9 | T1 | T1 | Move, as found | #6, strip to suit lug | 50 |   |   | E-202 shows 2034 here. The survey found 2036, and P-203 turns the right way. Keep it. |
| 2035 | TB5-8 | T2 | T2 | Move | #6, strip to suit lug | 50 |   |   |   |
| 2034 | TB5-7 | T3 | T3 | Move, as found | #6, strip to suit lug | 50 |   |   | E-202 shows 2036 here. The survey found 2034. Keep it. |
| Ground | Panel ground bar | ground lug | PE | Move | #10 green | 26 |   |   | This lug was loose on the old drive. Pull-test it. |
| D. Control: old terminals 1 to 6 |   |   |   |   |   |   |   |   |   |
| 2310 | HS-203 and PLC O:3/2 | 1 RUN | X2:13  DI1 | Move | #16, single ferrule | 5 |   |   | Run. P03.01 = 1. |
| 2311 | TB4-10 (M2 AUX), CR-ES 11-7 | 2 ENABLE | X2:14  DI2 | Move | #16, single ferrule | 5 |   |   | Enable. P03.02 = 2. Factory setting is start reverse. |
| 2312 | PLC O:3/6 | 3 RESET | X2:15  DI3 | Move | #16, single ferrule | 5 |   |   | Fault reset. P03.03 = 3. |
| 2313 | HS-203 HAND, 2nd block | 4 MS1 | X2:16  DI4 | Move | #16, single ferrule | 5 |   |   | Fixed 50 Hz in HAND. P03.04 = 4. |
| 2400 | TB2-20 point 3 | 5 COM | X2:12  DGND | Move the single 2400 run here | #16, single ferrule | 5 |   |   | One wire only. The old chain from drive to drive is taken out on Sunday, see Common wires. |
| none |   | 6 +24V | none | Nothing to move |   |   |   |   | Terminal 10 holds only the link. |
| E. Analog: old terminals 7 to 11 |   |   |   |   |   |   |   |   |   |
| 2320 | TB3-22, PLC O:5.2 (+) | 7 AI+ | X3:20  AI1 | Move | #18 TSP, single ferrule | 5 |   |   | Speed reference. S1 at mA. |
| 2321 | TB3-23, PLC AO COM | 8 AI COM | X3:21  AGND | Move | #18 TSP, single ferrule | 5 |   |   |   |
| 2322 | TB3-24, PLC I:4.4 speed | 9 AO1 | X3:25  AO1 | Move | #18 TSP, single ferrule | 5 |   |   | Output speed. |
| 2323 | TB3-25, PLC I:4.5 amps | 10 AO2 | X3:26  AO2 | Move | #18 TSP, single ferrule | 5 |   |   | Output current. |
| 2324 | TB3-26, PLC AI COM | 11 AO COM | X3:27  AGND | Move | #18 TSP, single ferrule | 5 |   |   |   |
| Shields, 2 | Grounded at PLC-2 | not landed | none | Insulate and fold back |   |   |   |   | Do not use terminal 28. One end only. |
| F. Relays: old terminals 12 to 16 |   |   |   |   |   |   |   |   |   |
| 2330 | TB3-27, PLC I:2/4 drive OK | 12 R1A (N.O.) | X4:33  RO1A | Move | #16, single ferrule | 5 |   |   | P07.01 = 4, closed when healthy. Open on fault or no power, as today. |
| none |   | 13 R1B (N.C.) | none (X4:32) | Leave empty |   |   |   |   |   |
| 2401 | TB2-24 | 14 R1C (common) | X4:31  RO1C | Move the single 2401 run here | #18 in the twin ferrule with the jumper | 5 |   |   | 24 V from the PLC cabinet. Still live with LCP-2 locked out. Keep it insulated until landed. |
| 2331 | TB3-28, PLC I:2/5 running | 15 R2A (N.O.) | X4:43  RO2A | Move | #16, single ferrule | 5 |   |   | P07.02 = 2. |
| 2401 | Jumper from X4:31 | 16 R2C (common) | X4:41  RO2C | Land the bench-made jumper | #18, single ferrule | 5 |   |   | Old jumper 14-16 goes with the old drive. |
| G. These stay empty. Look before the cover goes on |   |   |   |   |   |   |   |   |   |
| X2 |   |   | 17, 18 | Confirm empty |   |   |   |   |   |
| X3 |   |   | 22, 23, 24, 28 | Confirm empty |   |   |   |   |   |
| X4 |   |   | 32, 42 | Confirm empty |   |   |   |   |   |

**Sheet: 3F temporary**

| MCC-4 unit 3F and JB-210: temporary bypass wiring |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Both nights. Copy each line to form SP-07C. Work only with CB-3F and DS-203 locked OFF and unit 3F tested dead. The line side of CB-3F stays live behind the shutters. |   |   |   |   |   |   |   |   |   |
| Step | Item | At | Start of night | End of night | Tag no. | Lifted / on | Put back | Checked | Note |
| 1 | 2034 | M2 line lug \_\_\_\_ | Lift, cap for 600 V, tag | Back on the same lug |   |   |   |   | Write the lug position as found. Lug order sets the direction of P-203 on the drive. E-207 shows left, center, right = 2034, 2035, 2036. |
| 2 | 2035 | M2 line lug \_\_\_\_ | Lift, cap for 600 V, tag | Back on the same lug |   |   |   |   |   |
| 3 | 2036 | M2 line lug \_\_\_\_ | Lift, cap for 600 V, tag | Back on the same lug |   |   |   |   | Opens the only path for 480 V from P-203 into LCP-2. |
| 4 | 341 | TB3F-1 | Lift the wire that goes to LCP-2. Cap, tag | Back on TB3F-1 |   |   |   |   | Takes the 120 V from unit 3F out of LCP-2. |
| 5 | 342 | TB3F-2 | Lift the wire that goes to LCP-2. Cap, tag | Back on TB3F-2 |   |   |   |   |   |
| 6 | TMP-1 black | TB3F-1 to JB-210:5 | Add | Remove |   |   |   |   | 14/3 SOOW cord, one run, through cord grips. JB-210:1 and 2 are 24 V live and in service. Do not disturb. |
| 7 | TMP-1 white, taped red | TB3F-2 to JB-210:6 | Add | Remove |   |   |   |   |   |
| 8 | TMP-1 green | Ground at unit 3F and JB-210 | Add | Remove |   |   |   |   |   |
| Tests |   |   |   |   |   |   |   |   |   |
| 9 | Float, dead | TB3F-1 to TB3F-2 | Closed with float up, open with float down | Not needed |   |   |   |   |   |
| 10 | Float, running | P-203 on bypass, P-201 and P-202 also running | Drop the float: M3 drops, PL-31 goes out | Repeat on the permanent wiring |   |   |   |   | If test 10 fails, do not stop P-201 or P-202. |
| 11 | Count | Unit 3F and JB-210 | 8 items on form SP-07C | 8 items signed off, none left |   |   |   |   |   |

**Sheet: Settings**

| VX50 settings to key in |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = change from factory. Pink = the drives differ, take the right column. Key from top to bottom: P02.02 must go in before P04, P05 and P06. "Set" is the person keying, "read" is the second person. Key P10.10 last, at the panel, after start-up. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Setting | Factory | VFD-201 | VFD-202 | VFD-203 | Comes from (AF300) | Note | 201<br>set | 201<br>read | 202<br>set | 202<br>read | 203<br>set | 203<br>read |
| Group 01  Start, stop, direction |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P01.01 | Control place | 0 | 1 | 1 | 1 | A01 = 1 | 1 = terminals. Not carried by COPY. |   |   |   |   |   |   |
| P01.02 | Start command type | 1 | 1 | 1 | 1 | Maintained contact | 1 = two-wire. |   |   |   |   |   |   |
| P01.03 | Start method | 0 | 1 | 1 | 1 | A43 = 1 | 1 = flying start. |   |   |   |   |   |   |
| P01.04 | Stop method | 0 | 1 | 1 | 1 | A09 = 1 | 1 = ramp. |   |   |   |   |   |   |
| P01.05 | Start command at power-up | 0 | 1 | 1 | 1 | A42 = 1 | 1 = restarts by itself. Put HS to OFF before closing any switch. |   |   |   |   |   |   |
| P01.06 | Direction | 1 | 0 | 0 | 0 | A10 = 0 | 0 = forward only. |   |   |   |   |   |   |
| P01.07 | Speed reference | 0 | 1 | 1 | 1 | A02 = 1 | 1 = AI1. |   |   |   |   |   |   |
| Group 02  Limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P02.01 | Minimum frequency, Hz | 0 | 30 | 30 | 30 | A07 |   |   |   |   |   |   |   |
| P02.02 | Maximum frequency, Hz | 60 | 57 | 57 | 58 | A08 | Key before groups 04, 05 and 06. |   |   |   |   |   |   |
| P02.03 | Output current limit, A | 57.2 | 57.2 | 57.2 | 57.2 | None | Factory value, 1.1 x 52 A. |   |   |   |   |   |   |
| P02.10 | Skip band 1, lower, Hz | 0 | 39 | 43 | 35 | A30 minus A31 | Old drive: center and half-width. New drive: two edges. |   |   |   |   |   |   |
| P02.11 | Skip band 1, upper, Hz | 0 | 43 | 46 | 37 | A30 plus A31 |   |   |   |   |   |   |   |
| P02.12 | Skip band 2, lower, Hz | 0 | 0 | 0 | 0 | None | Off. |   |   |   |   |   |   |
| P02.13 | Skip band 2, upper, Hz | 0 | 0 | 0 | 0 | None | Off. |   |   |   |   |   |   |
| Group 03  Digital inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P03.01 | DI1 function | 1 | 1 | 1 | 1 | RUN | Start forward. |   |   |   |   |   |   |
| P03.02 | DI2 function | 5 | 2 | 2 | 2 | ENABLE | Run enable. Factory value is start reverse. |   |   |   |   |   |   |
| P03.03 | DI3 function | 4 | 3 | 3 | 3 | RESET | Fault reset. |   |   |   |   |   |   |
| P03.04 | DI4 function | 0 | 4 | 4 | 4 | MS1 | Preset speed 1. |   |   |   |   |   |   |
| P03.05 | DI5 function | 0 | 0 | 0 | 0 | None |   |   |   |   |   |   |   |
| P03.06 | DI6 function | 0 | 0 | 0 | 0 | None |   |   |   |   |   |   |   |
| P03.10 | Preset speed 1, Hz | 10 | 50 | 50 | 50 | A17 | Speed in HAND. |   |   |   |   |   |   |
| Group 04  Speed reference |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P04.01 | AI1 unit | 0 | 1 | 1 | 1 | 4 to 20 mA | 1 = mA. Switch S1 must also be at mA. |   |   |   |   |   |   |
| P04.02 | AI1 low, mA | 0 | 4 | 4 | 4 | A12 |   |   |   |   |   |   |   |
| P04.03 | AI1 high, mA | 20 | 20 | 20 | 20 | A14 | Factory is 10.0 in V, 20.0 in mA. |   |   |   |   |   |   |
| P04.04 | Frequency at AI1 low, Hz | 0 | 0 | 0 | 0 | A13 |   |   |   |   |   |   |   |
| P04.05 | Frequency at AI1 high, Hz | as P02.02 | 60 | 60 | 60 | A15, PLC range 0 to 60 Hz | Key 60.0. Left alone it follows P02.02 and the pump runs slow of the PLC. |   |   |   |   |   |   |
| P04.06 | AI1 filter, s | 0.1 | 0.1 | 0.1 | 0.1 | None |   |   |   |   |   |   |   |
| P04.07 | Action on low AI1 | 0 | 3 | 3 | 3 | A16 = 2 | 3 = run at P04.09. |   |   |   |   |   |   |
| P04.08 | AI1 limit, mA | 3 | 3 | 3 | 3 | Fixed 3 mA |   |   |   |   |   |   |   |
| P04.09 | Safe speed, Hz | 0 | 48 | 48 | 45 | A18 | Speed on loss of the PLC signal. |   |   |   |   |   |   |
| Group 05  Ramps |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P05.01 | Acceleration time, s | 20 | 28.5 | 28.5 | 29 | A05 = 30 s to 60 Hz | VX50 times to P02.02, not to 60 Hz. Same rate as today. |   |   |   |   |   |   |
| P05.02 | Deceleration time, s | 20 | 42.8 | 42.8 | 43.5 | A06 = 45 s from 60 Hz | Same. |   |   |   |   |   |   |
| P05.03 | S-curve, s | 0 | 0 | 0 | 0 | None |   |   |   |   |   |   |   |
| Group 06  Outputs to the PLC |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P06.01 | AO1 source | 1 | 1 | 1 | 1 | Wire 2x22, speed | 1 = output frequency. Same on all three, including VFD-202. |   |   |   |   |   |   |
| P06.02 | AO1 range | 0 | 1 | 1 | 1 | 4 to 20 mA | 1 = 4 to 20 mA. |   |   |   |   |   |   |
| P06.03 | AO1 value at 20 mA, Hz | as P02.02 | 72 | 72 | 72 | 120 % of 60 Hz | PLC range 0 to 72.0 Hz. |   |   |   |   |   |   |
| P06.11 | AO2 source | 2 | 2 | 2 | 2 | Wire 2x23, amps | 2 = output current. |   |   |   |   |   |   |
| P06.12 | AO2 range | 0 | 1 | 1 | 1 | 4 to 20 mA | 1 = 4 to 20 mA. |   |   |   |   |   |   |
| P06.13 | AO2 value at 20 mA, A | 78 | 104 | 104 | 130 | 200 % of 52, 52, 65 A | P-203 stays at 130. The PLC still expects the old 65 A drive. |   |   |   |   |   |   |
| Group 07  Relays |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P07.01 | RO1 closes when | 3 | 4 | 4 | 4 | Relay 1 | 4 = no fault active. Factory value would tell the PLC the opposite. |   |   |   |   |   |   |
| P07.02 | RO2 closes when | 2 | 2 | 2 | 2 | Relay 2 | 2 = running. |   |   |   |   |   |   |
| Group 08  Protection |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P08.01 | Auto reset, attempts | 0 | 5 | 5 | 5 | A40 | Fit the restart label at the motor. |   |   |   |   |   |   |
| P08.02 | Auto reset, delay, s | 3 | 20 | 20 | 20 | A41 |   |   |   |   |   |   |   |
| P08.03 | Auto reset covers | 6 | 7 | 7 | 7 | A40: over/undervoltage, overcurrent | 1 + 2 + 4. |   |   |   |   |   |   |
| P08.05 | Motor overload class | 20 | 20 | 20 | 20 | None on AF300 |   |   |   |   |   |   |   |
| P08.06 | Undervoltage ride-through | 0 | 1 | 1 | 1 | A44 = 1 |   |   |   |   |   |   |   |
| P08.07 | Input phase loss | 1 | 1 | 1 | 1 | None | Fault. |   |   |   |   |   |   |
| P08.08 | Motor ground fault | 1 | 1 | 1 | 1 | None | Fault. |   |   |   |   |   |   |
| Group 09  Motor, from the nameplate. None of these are carried by COPY |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (13 more rows in the original file)

**Sheet: Meter values**

| What the HMI should show |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Compare the keypad with the HMI at three speeds. Green cells take your own reading. Speed within 0.5 Hz, amps within 1 A. |   |   |   |   |   |   |
| Speed, all three pumps |   |   |   |   |   |   |
| Keypad Hz | Reference mA at AI1 | AO1 mA | HMI shows Hz | Pump | Keypad Hz | HMI Hz |
| 0 | 4 | 4 | 0 |   |   |   |
| 30 | 12 | 10.6667 | 30 |   |   |   |
| 38 | 14.1333 | 12.4444 | 38 |   |   |   |
| 48 | 16.8 | 14.6667 | 48 |   |   |   |
| 50 | 17.3333 | 15.1111 | 50 |   |   |   |
| 54 | 18.4 | 16 | 54 |   |   |   |
| 57 | 19.2 | 16.6667 | 57 |   |   |   |
| 58 | 19.4667 | 16.8889 | 58 |   |   |   |
| Amps |   |   |   |   |   |   |
| Keypad amps | P-201, P-202<br>AO2 mA | P-203<br>AO2 mA | HMI shows A | Pump | Keypad A | HMI A |
| 0 | 4 | 4 | 0 |   |   |   |
| 20 | 7.0769 | 6.4615 | 20 |   |   |   |
| 30 | 8.6154 | 7.6923 | 30 |   |   |   |
| 35 | 9.3846 | 8.3077 | 35 |   |   |   |
| 40 | 10.1538 | 8.9231 | 40 |   |   |   |
| 45 | 10.9231 | 9.5385 | 45 |   |   |   |
| Old readings to compare with |   |   |   |   |   |   |
| Pump | Amps, 17 Dec | At Hz | Highest, 12 months | At Hz | Nameplate A |   |
| P-201 | 39.2 | 54 | 42.7 | 57 | 48.5 |   |
| P-202 | 38.6 | 54 | 41.9 | 57 | 47.8 |   |
| P-203 | standby |   | 41 | 58 | 46 |   |
| If P-203 amps on the HMI read about 25 % high, P06.13 is at 104 instead of 130. If speed and amps are swapped, check wires 2x22 and 2x23. |   |   |   |   |   |   |

**Sheet: Why**

| The calculations |   |   |   |   |   |
|---|---|---|---|---|---|
| Live formulas. Green cells are inputs from the folder. |   |   |   |   |   |
| 1. Carrier: what current each drive can carry |   |   |   |   |   |
|   | 2 kHz | 4 kHz | 6 kHz | 8 kHz | Source |
| Rated output, A | 52 |   |   |   | Manual 2.1, VX50-4052 |
| Air at the drive inlets, °C | 46 |   |   |   | Survey, 9 September 2025, old drives |
| Carrier factor kC | 1 | 1 | 0.92 | 0.84 | Manual 2.2 |
| Continuous output available, A | 48.88 | 48.88 | 44.9696 | 41.0592 | Rated x kT x kC |
| P-201: spare over highest logged 42.7 A | 6.18 | 6.18 | 2.2696 | -1.6408 | Below zero: the drive overheats on a hot week. |
| P-201: spare over nameplate 48.5 A | 0.38 | 0.38 | -3.5304 | -7.4408 |   |
| P-202: spare over highest logged 41.9 A | 6.98 | 6.98 | 3.0696 | -0.8408 |   |
| P-202: spare over nameplate 47.8 A | 1.08 | 1.08 | -2.8304 | -6.7408 |   |
| P-203: spare over highest logged 41.0 A | 7.88 | 7.88 | 3.9696 | 0.0592 | Only 0.1 A, no margin. |
| P-203: spare over nameplate 46.0 A | 2.88 | 2.88 | -1.0304 | -4.9408 |   |
| 2. Carrier: how long the motor cable may be |   |   |   |   |   |
|   | Cable ft | Limit 2 kHz | Limit 4 kHz | Limit 8 kHz | Result |
| P-201, general purpose, load reactor | 165 | 200 | 150 | 80 | Highest listed carrier: 2 kHz. LDR-1 stays. |
| P-202, general purpose, load reactor | 138 | 200 | 150 | 80 | Highest listed carrier: 4 kHz. LDR-2 stays. |
| P-203, inverter duty, no output reactor | 160 | 400 | 300 | 150 | Highest listed carrier: 4 kHz. Both legs through BYP-203 count. |
| P-201 with a VXF-055 dV/dt filter | 165 | 650 | 500 | no | 4 kHz possible. 8 kHz is not permitted with the filter. |
| Carrier in the Settings sheet, kHz | 2 | 4 | 4 |   | P-201, P-202, P-203. The manual lists no cable length for 6 kHz. |
| 3. Line reactors: why they stay |   |   |   |   |   |
|   | With reactor | Without | Wire rating, A |   | Source |
| Drive input current, A | 49 | 62 |   |   | Manual 2.1 |
| Branch wire must carry, A | 61.25 | 77.5 | 65 |   | 125 % of input current, NEC 430.122. #6 copper at 75 °C, NEC table 310.16. |
| Branch wire result | OK | TOO SMALL |   |   |   |
| LCP-2 feeder must carry, three drives, A | 159.25 | 201.5 | 175 |   | 2/0 copper at 75 °C. Unit 5B is 175 A. |
| Feeder result | OK | TOO SMALL |   |   |   |
| 4. Fuses |   |   |   |   |   |
|   | Fault kA | Rating kA |   |   | Source |
| Old Class R 100 A block with a VX50 | 19.4 | 5 |   |   | Fault level E-201. Manual 4.2: any other protection gives 5 kA. Not acceptable. |
| Class J 80 A (bought) | 19.4 | 100 |   |   | 80 A is the maximum for VX50-4052. Needs Class J blocks, which are not bought. |
| 5. Relay supply, mA |   |   |   |   |   |
|   | CR-LL | PL-21 | CR-OZ | Total |   |
| Load on wire 2114 | 62 | 22 | 62 | 146 | VX50 terminal 10 gives 100 mA, and its own inputs need up to 28 mA of that. PS-1: 1.9 A now, 5.0 A rated. |
| 6. Settings that are calculated |   |   |   |   |   |
|   | VFD-201 | VFD-202 | VFD-203 |   | Check against Settings |
| Skip band lower, Hz | 39 | 43 | 35 |   | Matches P02.10. A30 minus A31 |
| Skip band upper, Hz | 43 | 46 | 37 |   | Matches P02.11. A30 plus A31 |
| Acceleration, s | 28.5 | 28.5 | 29 |   | Matches P05.01. A05 scaled to P02.02 |
| Deceleration, s | 42.75 | 42.75 | 43.5 |   | Matches P05.02. A06 scaled to P02.02 |
| Speed at 20 mA, Hz | 72 | 72 | 72 |   | Matches P06.03. AF300 4.4 |
| Amps at 20 mA | 104 | 104 | 130 |   | Matches P06.13. AF300 4.4 |
| Motor amps on the old drive setting | 48.36 | 47.84 | 46.15 |   | Matches P09.02. Within 0.2 A of the nameplate |
| 7. Space, inches |   |   |   |   |   |
|   | Needed | Available | Spare |   |   |
| Width, three R4 frames and four 2.0 gaps | 34.1 | 36 | 1.9 |   | E-208 |
| Height, as it is now | 29.3 | 28 | -1.3 |   | Short. WD-2 has to move. |
| Height, WD-2 raised 1.5 | 29.3 | 29.5 | 0.2 |   | WD-2 then sits 1.5 below CPT-1 and the fuse blocks. |
| 8. Storage time on 25 January 2026 |   |   |   |   |   |
|   | Built, year/week | Months |   |   |   |
| VX4-2446-0183 | 2024 / 46 | 14.4547 |   |   | Over 12 months: 2 hours on 480 V with no run command before it is loaded. |
| VX4-2537-0611 and -0614 | 2025 / 37 | 4.5664 |   |   | Under 12 months. No action. |
