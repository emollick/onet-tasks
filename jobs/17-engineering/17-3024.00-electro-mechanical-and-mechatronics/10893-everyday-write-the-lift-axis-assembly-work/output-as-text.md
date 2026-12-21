# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WI-4420-200\_RevA.docx

[Open the file](output/WI-4420-200_RevA.docx) · Word document, 1.5 MB

[TABLE]

#### 1 Reference documents

[TABLE]

#### 2 Safety

**Lifting.** Backplate 68 kg, finished axis about 100 kg. Hoist only, at the two M12 eyebolt holes in the top edge of item 1, with rated eyebolts. Nobody under or beside the load. Feet clear.

**The carriage can run away.** The ball screw back-drives. Build flat on the bench. The axis goes upright only after the brake is proven (step 440) and the carriage is blocked (step 450). Never tilt the loose ball screw: the nut can run off the end.

**Hot bearings.** 80 to 90 °C off the induction heater. Heat gloves. No watch, rings or loose steel near the heater, and stay away from it if you have a pacemaker.

**Pinch points.** Carriage against stops, plate onto blocks, open coupling. Say "moving" before you push the carriage or turn the screw. Only one person moves it.

**Motor, 3.7 kg.** Strap it down on the bench and hold it until all four screws are in. Never hit the shaft or the hub: the encoder is on that shaft.

**Electrical.** 24 VDC only. No power on the assembly before HOLD 5 is signed. With the brake powered the carriage is free to move. With the brake off, do not force the carriage or the shaft.

**Small things.** Safety glasses for the retaining ring (step 70). Shims and cut cable ties are sharp. Use alcohol and threadlocker with the fan on, away from the heater.

#### 3 Tools, gauges and consumables

| **Tool, gauge or consumable**                                                          | **Size / range**                        | **Used at step**                                     |
|----------------------------------------------------------------------------------------|-----------------------------------------|------------------------------------------------------|
| Hoist, 2 rated M12 eyebolts, spreader beam and slings                                  | 100 kg or more                          | 20, 450, 460                                         |
| T1 torque screwdriver                                                                  | 0.2 to 1.2 N·m                          | 280, 290, 410                                        |
| T2 torque wrench                                                                       | 1 to 6 N·m                              | 140, 160, 250, 280, 310, 340, 350, 380, 390, 400     |
| T3 torque wrench                                                                       | 2 to 10 N·m                             | 40, 100, 110, 280, 340, 380                          |
| T4 torque wrench                                                                       | 4 to 20 N·m                             | 40, 100, 110, 180, 190, 220, 230, 260, 300, 360, 380 |
| T5 torque wrench                                                                       | 10 to 60 N·m                            | 80, 180, 220, 230, 300, 360                          |
| T6 dial torque gauge with collet for Ø16 plain shaft                                   | 0 to 1 N·m                              | 320                                                  |
| Hex bits, incl. 3 mm long reach; hook spanner socket for KM4; circlip pliers, external | 3, 4, 5, 6 mm; KM4; 20 mm shaft         | 40 to 400                                            |
| Dial test indicator with magnetic base, flat tip, rail shoe and shaft clamp            | 0.002 mm reading                        | 110, 190, 230, 360                                   |
| Straightedge, 1 m                                                                      | Straight within 0.005 mm                | 110                                                  |
| Outside micrometer; depth micrometer; 1 m rule or height gauge                         | 0.01 mm; 0.01 mm; 0.5 mm                | 80, 250, 340, 350                                    |
| Feeler gauges, incl. long blades (150 mm or more); gauge blocks                        | 0.02 to 1.20 mm; 15.5, 16.0 and 16.5 mm | 110, 300, 340, 380                                   |
| Spring scale                                                                           | 0 to 50 N                               | 190                                                  |
| Induction heater with probe; heat gloves                                               | 90 °C setting                           | 60, 70                                               |
| Seal ring tool, arbor press, V-blocks and vise with soft jaws                          | For 47 mm seal                          | 30, 50, 80                                           |
| Rail clamps, oil stone, plastic block, soft mallet, 2 equal plastic strips             | Strips about 7 mm thick                 | 20, 110, 190, 210, 230, 360                          |
| Grease gun and scale                                                                   | 0.1 g reading                           | 80, 140, 310                                         |
| 2 bench supplies, 24 VDC, current limit set to 1.0 A; test lead for motor plug X2      | 24 V ±10 %                              | 260, 430, 440                                        |
| Multimeter; low-resistance ohmmeter; ferrule crimper; jacket stripper                  | 0.01 ohm reading for bond               | 410, 420, 430                                        |
| H1 grease NLGI 2; blue threadlocker; isopropyl alcohol; orange paint pen; light oil    | Shop stock                              | All                                                  |
| Ferrules, cable markers, cable ties, masking tape, rubber bands, touch-up paint        | Shop stock                              | 30, 50, 110, 140, 270, 280, 340, 400, 410            |

#### 4 Build order at a glance

**How to use this.** One instruction covers all four units. Unit 1 is LA40-0001, unit 2 is LA40-0002, unit 3 is LA40-0003, unit 4 is LA40-0004. Initial each step on the line for your unit. Write measured values in section 7.

**Ends and sides.** Upper end is the motor end. LH and RH are as seen from the front with the motor end up (Figure 1). Keep using these names while the axis lies flat.

**Two people.** Assembler 1 has the main bench, Assembler 2 has the sub bench. If Assembler 2 runs out of work, start steps 30 to 100 for the next serial number. Keep each tagged set with its own unit. Stay off the main bench while Assembler 1 is reading an indicator.

**Screws.** Threadlocker (blue, one drop, both threads degreased) on items 39, 40, 41 and 42 only. None on 37, 38, 43. Screws in a pattern of four or more go crosswise in two passes, half torque then full. Orange witness mark after final torque. A marked screw is finished.

| **Phase**  | **Assembler 1, main bench**                                                                         | **Assembler 2, sub bench**                                                                                           | **Est. elapsed** |
|------------|-----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|------------------|
| 1 Prepare  | 10, 20 Check the sets. Backplate onto the bench.                                                    | Same steps, together                                                                                                 | 0.5 h            |
| 2 Parallel | 110 to 160 LH rail, **HOLD 1A**, RH rail loose, blocks, stop angles made up, flag on carriage plate | 30 to 100 Sub-assembly A: ball screw with nut bracket, both bearing ends, **HOLD 2**, cap                            | 3.0 h            |
| 3 Together | 170, 180 Ball screw in between the rails, carriage plate on                                         | Same steps, together                                                                                                 | 0.5 h            |
| 4 Parallel | 190 to 250 RH rail final, **HOLD 1B**, hole caps, stops, screw alignment, **HOLD 3A**, cover        | 260 to 290 Sub-assembly B: motor. Sub-assembly C: sensor bar. Terminal box, bond, photo-eye. Then next unit, step 30 | 3.0 h            |
| 5 Together | 300 to 350 Nut to carriage, grease, turning torque, **HOLD 3B**, sensors set, cable carrier         | Same steps, together                                                                                                 | 2.0 h            |
| 6 Parallel | 360 to 390 Motor mount, **HOLD 4**, coupling, motor, guard                                          | 400, 410 Route cables, land wires (section 6)                                                                        | 1.5 h            |
| 7 Together | 420 to 460 **HOLD 5**, power-on check, brake check, nameplate, handover                             | Same steps, together                                                                                                 | 1.5 h            |
| Total      |                                                                                                     |                                                                                                                      | 12.0 h per unit  |

**Hold points.** Work stops until QC (Judith) signs the build record, section 7. Work the hold does not touch can carry on.

| **Hold** | **At step** | **QC checks**                                | **Why it stops here**                                  |
|----------|-------------|----------------------------------------------|--------------------------------------------------------|
| HOLD 1A  | 120         | LH rail straight and parallel to datum B     | Everything else is set from this rail                  |
| HOLD 1B  | 200         | RH rail parallel to LH rail, even push force | Rails must be right before the hole caps go in         |
| HOLD 2   | 90          | Locknut, bent tab, grease, shim pack         | The cap hides the nut and tab                          |
| HOLD 3A  | 240         | Ball screw alignment after final torque      | Must be right before the nut is bolted to the carriage |
| HOLD 3B  | 330         | Turning torque                               | Motor and brake hide any drag                          |
| HOLD 4   | 370         | Motor mount runout after final torque        | The coupling hub covers the Ø16 journal                |
| HOLD 5   | 420         | Point-to-point and bond                      | Before any power goes on the assembly                  |

(picture: Figure 1. Front views from drawing sheet 1. Left: finished axis. Right: with carriage plate, sensor bar, guard, motor and electrical removed. Numbers in circles are parts list items.) (picture: Figure 1. Front views from drawing sheet 1. Left: finished axis. Right: with carriage plate, sensor bar, guard, motor and electrical removed. Numbers in circles are parts list items.)

**Figure 1.** Front views from drawing sheet 1. Left: finished axis. Right: with carriage plate, sensor bar, guard, motor and electrical removed. Numbers in circles are parts list items.

#### 5 Assembly steps

[TABLE]

#### 6 Wiring

| **Cable**         | **From (device / wire)**        | **To (terminal)** | **Ferrule / torque**      | **Landed**  | **Checked** |
|-------------------|---------------------------------|-------------------|---------------------------|-------------|-------------|
| **W11 (G1)**      | SQ1 upper overtravel / BN brown | **TB1-1**         | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W11 (G1)**      | SQ1 upper overtravel / BU blue  | **TB1-5**         | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W11 (G1)**      | SQ1 upper overtravel / BK black | **TB1-9**         | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W12 (G2)**      | SQ2 home / BN brown             | **TB1-2**         | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W12 (G2)**      | SQ2 home / BU blue              | **TB1-6**         | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W12 (G2)**      | SQ2 home / BK black             | **TB1-10**        | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W13 (G3)**      | SQ3 lower overtravel / BN brown | **TB1-3**         | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W13 (G3)**      | SQ3 lower overtravel / BU blue  | **TB1-7**         | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W13 (G3)**      | SQ3 lower overtravel / BK black | **TB1-11**        | Light blue, 8 mm. 0.5 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W14 (G4)**      | BQ1 photo-eye / BN brown        | **TB1-4**         | Turquoise, 8 mm. 0.5 N·m  | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W14 (G4)**      | BQ1 photo-eye / BU blue         | **TB1-8**         | Turquoise, 8 mm. 0.5 N·m  | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W14 (G4)**      | BQ1 photo-eye / BK black        | **TB1-12**        | Turquoise, 8 mm. 0.5 N·m  | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W14 (G4)**      | BQ1 photo-eye / WH white        | **TB1-13**        | Turquoise, 8 mm. 0.5 N·m  | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |
| **W15 (bushing)** | PE1 stud / GN/YE, 4 mm²         | **TB1-PE**        | Ready made, gray. 0.8 N·m | 1☐ 2☐ 3☐ 4☐ | 1☐ 2☐ 3☐ 4☐ |

Strip each wire 10 mm for an 8 mm ferrule. W15 comes ready made. Its M6 nut at PE1 gets 5 N·m. All field wires go on the left side of TB1, one per clamp. TB1-1 to 4 and TB1-5 to 8 are already jumpered by the panel shop. TB1-13 is a spare and goes no further. No motor wires land in this box. Tick boxes are unit 1 to 4.

**Point-to-point check, step 420.** Supply off and disconnected. One probe on the field side of the clamp (left of TB1), one on the X1 pin.

| **Probe here**             | **and here**         | **Must read**                   | **Units 1 to 4** |
|----------------------------|----------------------|---------------------------------|------------------|
| TB1-1, 2, 3, 4 (all brown) | X1-1                 | Connected                       | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| TB1-5, 6, 7, 8 (all blue)  | X1-2                 | Connected                       | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| TB1-9 (SQ1 black)          | X1-3                 | Connected                       | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| TB1-10 (SQ2 black)         | X1-4                 | Connected                       | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| TB1-11 (SQ3 black)         | X1-5                 | Connected                       | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| TB1-12 (BQ1 black)         | X1-6                 | Connected                       | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| TB1-13 (BQ1 white)         | X1-1 to X1-6, and PE | Not connected (no direct short) | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| X1-1                       | X1-2, then X1-PE     | Not connected (no direct short) | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| X1-2                       | X1-PE                | Not connected (no direct short) | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| Backplate, bare metal      | X1-PE                | 0.1 ohm max. Value in section 7 | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |

**Switch states, step 430.** 24 VDC on X1-1 (+) and X1-2 (0 V). Read each pin to X1-2.

| **Device**                 | **Pin** | **Flag at switch**               | **Flag away**         | **LED**                           | **Units 1 to 4** |
|----------------------------|---------|----------------------------------|-----------------------|-----------------------------------|------------------|
| SQ1 upper overtravel, N.C. | X1-3    | 0 V (open)                       | 24 V                  | On when flag is away              | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| SQ2 home, N.O.             | X1-4    | 24 V                             | 0 V (open)            | On when flag is at switch         | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| SQ3 lower overtravel, N.C. | X1-5    | 0 V (open)                       | 24 V                  | On when flag is away              | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |
| BQ1 pan present            | X1-6    | 24 V with target at 50 to 250 mm | 0 V (open), no target | TB1-13 (white) reads the opposite | 1 ☐ 2 ☐ 3 ☐ 4 ☐  |

#### 7 Build record

[TABLE]

#### 8 Revision history

| **Rev** | **Date**   | **Change**                                                                         | **By** |
|---------|------------|------------------------------------------------------------------------------------|--------|
| A       | 2026-06-16 | First issue, for WO 61847 (4 units). Built from 4420-200 Rev C and 4420-E01 Rev B. |        |
|         |            |                                                                                    |        |
