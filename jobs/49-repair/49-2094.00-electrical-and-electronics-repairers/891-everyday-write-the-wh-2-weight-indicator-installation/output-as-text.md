# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MP-26-014\_Rev0\_WH-2\_Indicator\_Changeout.docx

[Open the file](output/MP-26-014_Rev0_WH-2_Indicator_Changeout.docx) · Word document, 538 KB

**SHINGLE CREEK PRECAST, INC. INSTALLATION PROCEDURE**

| Procedure no. | MP-26-014                                | Rev      | 0                    | Work order | WO 26-0387              |
|---------------|------------------------------------------|----------|----------------------|------------|-------------------------|
| Equipment     | Cement weigh hopper WH-2, indicator WI-2 | Panel    | CP-2                 | Location   | Batch Plant 2 mezzanine |
| Written by    |                                          | Date     | 02/11/2026           | Work date  | Saturday 02/21/2026     |
| Installers    | Kevin Padilla, Luz Boyd                  | Drawings | E-214 Rev D, sh. 1-3 |            |                         |

#### 1 Scope

*What is removed, what is installed, what does not change.*

**Removed:** Fairmont 5200 weight indicator WI-2, S/N 5200-13-04417, from the CP-2 door.

**Installed:** Halvorsen HW-620-AC, S/N HW6-25-11832, as WI-2, in adapter plate AP-620-52. Relays CR21 (SP1 overfill permissive), CR22 (SP2 hopper empty), CR23 (SP3 vibrator enable) and CR24 (unwired spare) on rail 2. Five new wires and a three-pole comb. FU6 goes into service with a 1 A fuse. FU3 changes from 1 A to 500 mA time-delay.

**Does not change:** load cells LC-1 to LC-3, JB-2, field cables C-201 to C-206, BCP-1, RD-2, setpoint values, FU4, FU5. Do not open JB-2. Do not change anything in BCP-1 or RD-2.

**Order of work:** steps 5.1 to 5.9 are done with CP-2 powered. Hang locks 1 and 2 of Section 4 at step 5.2 and locks 3 to 5 at step 5.10. Then work straight through Sections 5 to 9. HOLD A (after 9A) and HOLD B (after 9C) need Vikram Cox's signature before anyone goes on.

**Stop time:** if HOLD B is not signed by **3:00 PM Saturday**, go to the back-out, steps 10.11 to 10.22. The 5200 goes back in.

**If a reading is outside its tolerance:** stop, write down what you got, and call Vikram Cox. Do not adjust a setting to make a reading come right.

#### 2 References

| **Document**                                                      | **Rev / date**    | **Used for**                                                                                     |
|-------------------------------------------------------------------|-------------------|--------------------------------------------------------------------------------------------------|
| E-214, WH-2 / CP-2 wiring, sheets 1 to 3                          | Rev D, 10/03/2023 | Wire numbers, terminals, energy sources, panel layout. Take one print to the job for red mark-up |
| 620-INS, HW-620 Installation and Setup Guide (firmware 3.2x)      | Rev D, 2024       | Terminals, jumpers, parameters, torque, test menu                                                |
| RSL-DS-03, RSL relay data sheet                                   | 06/2024           | Relay terminals, contact ratings, comb and partition plates                                      |
| Load cell certificates ML-23-60411, -60412, -60413 (LC-1, -2, -3) | 08/29/2023        | Rated output and bridge resistance                                                               |
| WI-2 Fairmont 5200 setup, read by V. Cox                          | 02/05/2026        | Source of the settings in Section 8                                                              |
| WH-2 last calibration, Nokomis Scale report 25-1187               | 09/16/2025        | Empty weight 862 lb, past mV and mA readings                                                     |
| BCP-1 points and RD-2 settings (BCP-1 program print)              | 08/14/2020        | What BCP-1 and RD-2 must see                                                                     |
| RR-26-0093, receiving report and job kit list                     | 02/04/2026        | Parts, tools, calibration due dates                                                              |
| MS-12, Control Panel Wiring and Device Installation               | Rev 4, 04/15/2024 | Plant rules for lockout, wiring, checks, holds                                                   |
| V. Cox e-mail, WH-2 indicator changeout                           | 02/06/2026        | Relay assignment, 500 ± 3 lb acceptance, 3:00 PM stop                                            |

#### 3 Parts, materials and tools

| **Item**                                                                                                              | **Part no. or ID**          | **Qty**              | **Used for**                                                                                                                                   |
|-----------------------------------------------------------------------------------------------------------------------|-----------------------------|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **Parts and materials.** Maintenance cage, shelf C-4, tote marked WH-2.                                               |                             |                      |                                                                                                                                                |
| Weight indicator, 120 VAC, with gasket, 4 side clamps, plugs J1 to J5                                                 | HW-620-AC, S/N HW6-25-11832 | 1                    | New WI-2                                                                                                                                       |
| Adapter plate with gasket, four \#10-32 x 3/4 screws, lock washers, nuts                                              | AP-620-52                   | 1                    | Covers the 5200 cutout                                                                                                                         |
| Slim relay with socket, 6 A contact, **grey**                                                                         | RSL-24                      | 3                    | CR21, CR23, CR24 (spare)                                                                                                                       |
| Slim relay with socket, gold contact, **grey with yellow stripe**                                                     | RSL-24-G                    | 1                    | **CR22 only.** DI-3 draws 5 mA and RSL-24 needs at least 10 mA. 120 VAC coils would destroy the gold contact, so it never goes at CR21 or CR23 |
| Jumper comb, 3 pole, red                                                                                              | RSL-CB3                     | 1                    | A1 of CR21, CR22, CR23                                                                                                                         |
| Partition plate                                                                                                       | RSL-PP                      | 2                    | CR21 / CR22 and CR22 / CR23                                                                                                                    |
| DIN rail end stop                                                                                                     | RSL-ES                      | 2                    | Each end of the relay group                                                                                                                    |
| Fuse, 5 x 20 mm, 500 mA time-delay, 250 V                                                                             | F5T500                      | 1 of 5               | FU3. Replaces the 1 A fuse                                                                                                                     |
| Fuse, 5 x 20 mm, 1 A time-delay, 250 V                                                                                | F5T1A                       | 1 of 5               | FU6. Holder is empty now                                                                                                                       |
| MTW wire, 18 AWG, blue                                                                                                | \-                          | 50 ft                | 2461, 2471, 2472, 2473                                                                                                                         |
| MTW wire, 18 AWG, white with blue stripe                                                                              | \-                          | 50 ft                | 2402 to J2-9                                                                                                                                   |
| Insulated ferrules, 14, 18, 20 AWG; heat-shrink labels; device markers                                                | \-                          | 1 lot                | All terminations, wire and device tags                                                                                                         |
| Cold-galvanizing spray, gray touch-up paint, 1/2 in spiral wrap, ties, electrical tape                                | \-                          | 1 lot                | Drilled holes, door loop, shields                                                                                                              |
| **Test equipment and tools reserved for 02/21/2026**                                                                  |                             |                      |                                                                                                                                                |
| Digital multimeter, 0.01 mV and 0.01 mA resolution                                                                    | DMM-07, cal due 06/30/2026  | 1                    | Every electrical reading                                                                                                                       |
| Torque screwdriver, 2 to 20 lb-in                                                                                     | TD-03, cal due 09/15/2026   | 1                    | Terminals, plugs, side clamps                                                                                                                  |
| Torque screwdriver, 15 to 80 lb-in                                                                                    | TD-05, cal due 09/15/2026   | 1                    | Adapter plate screws, 20 lb-in                                                                                                                 |
| Test weights, 50 lb, class F                                                                                          | TW-50, cal due 08/31/2026   | 10                   | 500 lb check                                                                                                                                   |
| Drill, \#7 bit, step-bit deburr, HEPA vacuum, magnetic chip tray                                                      | DR-02                       | 1                    | Door holes                                                                                                                                     |
| **Not on the kit list. Bring these.**                                                                                 |                             |                      |                                                                                                                                                |
| Personal locks and tags; lockout clips for CB7 and CB9                                                                | \-                          | 5 per person; 1 each | Section 4. One lock per person on every point                                                                                                  |
| PPE and tools for energized work; DS-2 door-interlock defeat tool                                                     | Per EHS review              | \-                   | Steps 5.4 to 5.8, 9B and 9C are measured with the door open and DS-2 ON                                                                        |
| Fresh 9 V battery                                                                                                     | \-                          | 1                    | Known live DC source for proving the meter                                                                                                     |
| Two radios; extension cord from outside CP-2                                                                          | \-                          | \-                   | Batch office and MCC-B checks. RCPT-1 is dead with DS-2 open                                                                                   |
| Ferrule crimper, strippers, level, tape measure, center punch, cover sheet, bags and tags, red pencil, print of E-214 | \-                          | \-                   | Sections 5 to 7, mark-up                                                                                                                       |

#### 4 Energy isolation

*One row per source. MS-12 section 2.*

Hang the locks in the order listed. Each person on the job, Vikram Cox included if he works in the panel or at the hopper, hangs a personal lock on **all five** points. Write every lock number in the row.

**Live-dead-live:** prove the meter on a known live source, take the reading, prove the meter again. For AC use a live 120 VAC receptacle outside CP-2. For DC use the 9 V battery.

**Yellow wires in CP-2 (3071, 3072, 3083, 3084) stay live with DS-2 open** until CB7 and CB9 are off. **DS-2 line lugs stay live all day.** Keep their cover on. If there is no cover, stop and have LP-B circuit 14 opened and locked as well.

[TABLE]

**Turned back on for testing (MS-12, 2.4):** DS-2 at step 9B.1 (locked again at 9B.9, back on at 9B.10; locked briefly again in 9C each time a plug is pulled). CB7 and CB9 at step 9C.1. **MCC-B 4C and AV-2 stay locked from step 5.2 until step 10.4 / 10.5**, so the screw and the gate air are locked out whenever test weights are on the hopper.

#### 5 As-found readings and removal

[TABLE]

#### 6 Mechanical installation

[TABLE]

(picture)

**Figure 1.** CP-2 door, front view, adapter plate holes.

#### 7 Termination schedule

*One row per conductor, shields and jumpers included. "Fixed end" is the end that does not move; for a new wire give the starting terminal.*

Ferrule every stranded end. One wire per terminal. Torque, then tug-test. "Landed" is initialed by the person who lands it, "Checked" by the other person. Leave a 3 in loop at each plug. Run new door wires through the existing low-voltage hinge loop and spiral wrap. Keep 120 VAC wiring 2 in from signal and 24 VDC wiring, crossing at right angles; the relays are the one exception.

**The HW-620 pin order is not the 5200 order.** J1 runs PE-N-L. On J3 the shield is pin 4 and +SIG is pin 3; on the 5200 they were the other way round.

| **Row**                                                                                                                               | **Wire no.** | **Color, AWG** | **Cable / harness** | **Fixed end**              | **Old terminal**       | **New terminal**                        | **Notes**                                                       | **Landed** | **Checked** |
|---------------------------------------------------------------------------------------------------------------------------------------|--------------|----------------|---------------------|----------------------------|------------------------|-----------------------------------------|-----------------------------------------------------------------|------------|-------------|
| **Plug J1, power.** Strip 0.28 in, torque 5.0 lb-in                                                                                   |              |                |                     |                            |                        |                                         |                                                                 |            |             |
| 1                                                                                                                                     | 1031         | BLK, 14        | H-1, 120 VAC        | FU3 load side              | TB1-1 (L1)             | **J1-3** (L)                            |                                                                 |            |             |
| 2                                                                                                                                     | 1002         | WHT, 14        | H-1, 120 VAC        | TS1-2                      | TB1-2 (N)              | **J1-2** (N)                            |                                                                 |            |             |
| 3                                                                                                                                     | GND          | GRN/YEL, 14    | H-1, 120 VAC        | Door ground stud           | TB1-3 (GND)            | **J1-1** (PE)                           | Grounds the case. No wire on the chassis stud                   |            |             |
| **Plug J3, load cells.** Strip 0.25 in, torque 2.2 lb-in. Do not touch the JB-2 end                                                   |              |                |                     |                            |                        |                                         |                                                                 |            |             |
| 4                                                                                                                                     | C-201 RED    | RED, 20        | C-201               | JB-2 +EXC                  | TB2-1                  | **J3-1** (+EXC)                         |                                                                 |            |             |
| 5                                                                                                                                     | C-201 BLU    | BLU, 20        | C-201               | JB-2 +SEN                  | TB2-2                  | **J3-2** (+SEN)                         | JP1 must be off                                                 |            |             |
| 6                                                                                                                                     | C-201 GRN    | GRN, 20        | C-201               | JB-2 +SIG                  | TB2-4                  | **J3-3** (+SIG)                         | Was terminal 4, now pin 3                                       |            |             |
| 7                                                                                                                                     | C-201 shield | Shield / drain | C-201               | Cut back and taped at JB-2 | TB2-3                  | **J3-4** (SHLD)                         | Was terminal 3, now pin 4. Grounded here only. Sleeve the drain |            |             |
| 8                                                                                                                                     | C-201 WHT    | WHT, 20        | C-201               | JB-2 -SIG                  | TB2-5                  | **J3-5** (-SIG)                         |                                                                 |            |             |
| 9                                                                                                                                     | C-201 BRN    | BRN, 20        | C-201               | JB-2 -SEN                  | TB2-6                  | **J3-6** (-SEN)                         | JP2 must be off                                                 |            |             |
| 10                                                                                                                                    | C-201 BLK    | BLK, 20        | C-201               | JB-2 -EXC                  | TB2-7                  | **J3-7** (-EXC)                         |                                                                 |            |             |
| **Plug J4, analog output.** Strip 0.25 in, torque 2.2 lb-in                                                                           |              |                |                     |                            |                        |                                         |                                                                 |            |             |
| 11                                                                                                                                    | 2041         | BLK, 18        | C-202               | BCP-1 AI-2 +               | TB3-1 (mA +)           | **J4-1** (+mA)                          |                                                                 |            |             |
| 12                                                                                                                                    | 2042         | CLR, 18        | C-202               | BCP-1 AI-2 -               | TB3-2 (mA -)           | **J4-2** (COM)                          |                                                                 |            |             |
| 13                                                                                                                                    | C-202 shield | Shield         | C-202               | BCP-1 ground               | Taped back, not landed | **Not landed.** Stays taped back        | Grounded at BCP-1 only                                          |            |             |
| **Plug J2, inputs and input common.** Strip 0.25 in, torque 2.2 lb-in                                                                 |              |                |                     |                            |                        |                                         |                                                                 |            |             |
| 14                                                                                                                                    | 2051         | BLU, 18        | H-1, low volt.      | PB-2 term. 3               | TB5-1 (ZERO)           | **J2-1** (DI1)                          |                                                                 |            |             |
| 15                                                                                                                                    | 2052         | BLU, 18        | H-1, low volt.      | TS4-3                      | TB5-2 (TARE)           | **J2-2** (DI2)                          |                                                                 |            |             |
| 16                                                                                                                                    | 2050         | WHT/BLU, 18    | H-1, low volt.      | TS4-4                      | TB5-4 (COM)            | **J2-4** (DCOM)                         |                                                                 |            |             |
| **Plug J5, serial to RD-2.** Strip 0.25 in, torque 2.2 lb-in                                                                          |              |                |                     |                            |                        |                                         |                                                                 |            |             |
| 17                                                                                                                                    | 2061         | WHT, 20        | C-205               | RD-2 RX                    | TB6-1 (TXD)            | **J5-1** (TX232)                        |                                                                 |            |             |
| 18                                                                                                                                    | 2062         | BLK, 20        | C-205               | RD-2 SG                    | TB6-3 (GND)            | **J5-3** (SG)                           | Pin 3, not pin 2                                                |            |             |
| 19                                                                                                                                    | C-205 shield | Shield         | C-205               | CP-2 PE bar                | Not landed on WI-2     | **Not landed on WI-2.** Stays on PE bar | Grounded at the PE bar only                                     |            |             |
| **Relay contacts.** Strip 0.31 in, torque 3.5 lb-in. Coil slack, full length, in the wireway: 120 VAC above rail 2, 3083 / 3084 below |              |                |                     |                            |                        |                                         |                                                                 |            |             |
| 20                                                                                                                                    | 3071         | YEL, 14        | H-1, 120 VAC        | TS2-1                      | TB4-1 (K1 COM)         | **CR21-11**                             | 120 VAC from BCP-1 CB7                                          |            |             |
| 21                                                                                                                                    | 3072         | YEL, 14        | H-1, 120 VAC        | TS2-2                      | TB4-2 (K1 NO)          | **CR21-14**                             | To DO-6 and M2 coil                                             |            |             |
| 22                                                                                                                                    | 3083         | YEL, 18        | H-1, low volt.      | TS2-3                      | TB4-4 (K2 COM)         | **CR22-11**                             | 24 VDC from BCP-1 CB9                                           |            |             |
| 23                                                                                                                                    | 3084         | YEL, 18        | H-1, low volt.      | TS2-4                      | TB4-5 (K2 NO)          | **CR22-14**                             | To BCP-1 DI-3                                                   |            |             |
| 24                                                                                                                                    | 1061         | RED, 14        | H-1, 120 VAC        | FU4 load side              | TB4-7 (K3 COM)         | **CR23-11**                             |                                                                 |            |             |
| 25                                                                                                                                    | 1062         | RED, 14        | H-1, 120 VAC        | TS1-6                      | TB4-8 (K3 NO)          | **CR23-14**                             | To SV-2                                                         |            |             |
| **New wires and comb.** Relay end 0.31 in, 3.5 lb-in. J2 end 0.25 in, 2.2 lb-in. FU6 and TS3-7: 7 lb-in. Label both ends              |              |                |                     |                            |                        |                                         |                                                                 |            |             |
| 26                                                                                                                                    | 2461         | BLU, 18        | Panel               | FU6 load side              | New wire               | **CR21-A1** (+)                         | Feeds all three coils                                           |            |             |
| 27                                                                                                                                    | 2461         | Comb, red      | RSL-CB3             | CR21-A1                    | New jumper             | **CR22-A1** (+)                         | Comb pole 1 to 2                                                |            |             |
| 28                                                                                                                                    | 2461         | Comb, red      | RSL-CB3             | CR22-A1                    | New jumper             | **CR23-A1** (+)                         | Comb pole 2 to 3                                                |            |             |
| 29                                                                                                                                    | 2471         | BLU, 18        | H-1, low volt.      | CR21-A2 (-)                | New wire               | **J2-5** (DO1)                          | SP1                                                             |            |             |
| 30                                                                                                                                    | 2472         | BLU, 18        | H-1, low volt.      | CR22-A2 (-)                | New wire               | **J2-6** (DO2)                          | SP2                                                             |            |             |
| 31                                                                                                                                    | 2473         | BLU, 18        | H-1, low volt.      | CR23-A2 (-)                | New wire               | **J2-7** (DO3)                          | SP3                                                             |            |             |
| 32                                                                                                                                    | 2402         | WHT/BLU, 18    | H-1, low volt.      | TS3-7                      | New wire               | **J2-9** (DCOM)                         | 24 V common. No coil works without it                           |            |             |

**Left open:** J2-3, J2-8, J4-3, J4-4, J5-2, J5-4, J5-5, chassis stud; terminal 12 on CR21, CR22 and CR23; all five terminals of CR24. **Not moved:** 2050 from TS4-4 to PB-2 terminal 4; 2401 to FU6 line side; C-203, C-204, C-206 and their shields.

(picture)

**Figure 2.** HW-620 seen from behind, with the wire on each pin. Pin 1 is at the left.

(picture)

**Figure 3.** Relay group and setpoint circuits.

#### 8 Device settings

*In order of entry. Switches and jumpers first.*

**Do items 1 to 3 at step 6.1, items 4 to 43 at step 9B.11, items 44 to 48 at steps 9B.18 and 9B.19.** Keep the order. Changing UNIT, CAP or DIV later clears the setpoints and the calibration.

**Keys:** UP and DOWN move through the list. ENTER opens a value, UP and DOWN change it, ENTER stores it. ZERO goes back one level. "Factory" is what you will find in a new unit; where it differs from the Enter column it has to be changed.

| **No.**                                                     | **Parameter** | **Enter**       | **Source of value**                                                                            | **Entered** | **Checked** |
|-------------------------------------------------------------|---------------|-----------------|------------------------------------------------------------------------------------------------|-------------|-------------|
| 1                                                           | JP1           | **Removed**     | 620-INS section 5. C-201 is 6-wire with remote sense                                           |             |             |
| 2                                                           | JP2           | **Removed**     | Same                                                                                           |             |             |
| 3                                                           | SW1           | **SETUP**       | 620-INS section 4. Opens the menus, holds outputs off                                          |             |             |
| **General**                                                 |               |                 |                                                                                                |             |             |
| 4                                                           | UNIT          | **lb**          | 5200 F1.1. Factory lb                                                                          |             |             |
| 5                                                           | CAP           | **3000**        | 5200 F1.2. Factory 10000                                                                       |             |             |
| 6                                                           | DIV           | **1**           | 5200 F1.3. Factory 2                                                                           |             |             |
| 7                                                           | FILT          | **1.0**         | 5200 F1.4, 1.0 s. Factory 0.5                                                                  |             |             |
| 8                                                           | MOT.W         | **3**           | 5200 F1.5. Factory 3                                                                           |             |             |
| 9                                                           | AZT           | **0.5**         | 5200 F1.6. Factory OFF                                                                         |             |             |
| 10                                                          | Z.RNG         | **2**           | 5200 F1.7. 2% of 3,000 = 60 lb. Factory 2                                                      |             |             |
| 11                                                          | Z.PWR         | **OFF**         | 5200 F1.8. Cement left in the hopper must still show after a power loss. **Factory ON**        |             |             |
| 12                                                          | ERR.HI        | **105**         | 5200 F1.9. 3,150 lb. Factory 105                                                               |             |             |
| **Inputs**                                                  |               |                 |                                                                                                |             |             |
| 13                                                          | DI1.FN        | **ZERO**        | 5200 F4.1, PB-2. Factory OFF                                                                   |             |             |
| 14                                                          | DI2.FN        | **TARE**        | 5200 F4.2, BCP-1 DO-5. A closure under 5 lb gross clears the tare, as now. Factory OFF         |             |             |
| 15                                                          | DI3.FN        | **OFF**         | 5200 F4.3. Factory OFF                                                                         |             |             |
| **Setpoint outputs**                                        |               |                 |                                                                                                |             |             |
| 16                                                          | DO1.MD        | **BELOW**       | 5200 F2.3, ENERGIZE BELOW. CR21 drops out at setpoint, on fault and on power loss. Factory OFF |             |             |
| 17                                                          | DO1.SR        | **GROSS**       | 5200 F2.10. Factory NET                                                                        |             |             |
| 18                                                          | DO1.SP        | **2900**        | 5200 F2.1, SP1 overfill permissive. Factory 0                                                  |             |             |
| 19                                                          | DO1.HY        | **20**          | 5200 F2.2. Off at 2900 rising, back on at 2,880 falling. Factory 0                             |             |             |
| 20                                                          | DO2.MD        | **BELOW**       | 5200 F2.6, ENERGIZE BELOW. CR22 drops out at setpoint, on fault and on power loss. Factory OFF |             |             |
| 21                                                          | DO2.SR        | **GROSS**       | 5200 F2.10. Factory NET                                                                        |             |             |
| 22                                                          | DO2.SP        | **15**          | 5200 F2.4, SP2 hopper empty. Factory 0                                                         |             |             |
| 23                                                          | DO2.HY        | **5**           | 5200 F2.5. Off at 15 rising, back on at 10 falling. Factory 0                                  |             |             |
| 24                                                          | DO3.MD        | **BELOW**       | 5200 F2.9, ENERGIZE BELOW. CR23 drops out at setpoint, on fault and on power loss. Factory OFF |             |             |
| 25                                                          | DO3.SR        | **GROSS**       | 5200 F2.10. Factory NET                                                                        |             |             |
| 26                                                          | DO3.SP        | **400**         | 5200 F2.7, SP3 vibrator enable. Factory 0                                                      |             |             |
| 27                                                          | DO3.HY        | **20**          | 5200 F2.8. Off at 400 rising, back on at 380 falling. Factory 0                                |             |             |
| 28                                                          | DO4.MD        | **OFF**         | Output not used. Factory OFF                                                                   |             |             |
| 29                                                          | DO4.SR        | **NET**         | Not used, leave at factory                                                                     |             |             |
| 30                                                          | DO4.SP        | **0**           | Not used, leave at factory                                                                     |             |             |
| 31                                                          | DO4.HY        | **0**           | Not used, leave at factory                                                                     |             |             |
| **Analog output to BCP-1 AI-2**                             |               |                 |                                                                                                |             |             |

… (the rest is in the original file)
