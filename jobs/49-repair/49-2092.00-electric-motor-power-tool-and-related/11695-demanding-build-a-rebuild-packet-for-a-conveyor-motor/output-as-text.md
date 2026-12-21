# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WO\_26-0317\_Bench\_Packet.docx

[Open the file](output/WO_26-0317_Bench_Packet.docx) · Word document, 160 KB

WO 26-0317 task 040. 150 HP spare off the Cape Wolverton, CHM445T-150-4-5-R. ECN-26-031 Rev B. Shop starts Mon 16 Feb 2026

**Parts will not stop Friday 27 Feb if you approve one bearing and the orders go out Monday.** The first deadline is **Friday 20 Feb**: two more cables have to reach the motor before the tunnel closes. The motor cannot go back the way it came out. It was a 575 V belt-drive motor, and this job needs 460 V, on a drive, through a coupling.

##### Decide by Mon 16 Feb

| **1. Fan-end bearing**      | **Approve BRG-0402 (6318/HC5C3, ceramic balls), free on the shelf. Recommend yes.** On a drive the maker wants this bearing insulating. Their own part, BRG-0405, is due 9 Mar. Ceramic balls do not pass current and the size is the same. It is not the maker's part number, so it needs your OK. A plain 6318/C3 will not do. (SB-12-1 sec 3; Stores) |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **2. Drive-end conversion** | **Release Tim to cut the drive-end bracket and both caps from roller to ball bearing. Recommend yes.** The roller is for belt pull. The maker uses a ball bearing with a coupling. The cut is permanent, but new ball-type parts are about six weeks out. (Guide T5-1, sec 5.5, T12-1)                                                                   |

##### Order Mon 16 Feb

| **Item**                                                             | **Lead**       | **Here by**                  | **Why**                                                                                                                       |
|----------------------------------------------------------------------|----------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Brake coil K870-460 (BRK-504), 1**                                 | 3 working days | Thu 19 Feb                   | The 575 V coil that came on the brake is wrong for a 480 V feed. None on hand                                                 |
| **Grounding ring CH-88337 (CHP-1141), 1**                            | 4 working days | Fri 20 Feb                   | Needed at the 3.375 in shaft. The CH-88287 on the shelf is too small                                                          |
| **dV/dt filter, 480 V 200 A (ELC-720), 1**                           | 8 working days | Thu 26 Feb                   | Goes at the drive in MCC-4, not on the motor, so it does not hold the 27th. Do not run the motor on the drive without it      |
| **Conductive silver paint; marine epoxy paint**                      | Not known      | Need by Tue 24 Feb           | Neither is on Beatriz's list. Get a date when you order                                                                       |
| **Maybe: Class H lacing cord or slot wedge; brake end disc S870-13** | Not known      | Carl and Nathan tell you Mon | Cord and wedge only if the shelf stock is not marked Class H. Disc only if it is missing: Tom's sheet lists three of the four |

Counted with the order placed Mon 16 Feb as day zero. If a vendor shuts for Presidents' Day that Monday, add a day. Winding wire is in stock: do not wait for the \#14 or \#15.

##### Tell

[TABLE]

#### Machining: Tim Simpson

Tom checked the drive end against the motor **as it was built**, with a roller bearing. It leaves with a **ball bearing at both ends** (the maker's Arrangement D), because it now drives through a coupling. The drive-end limits are different, so some of Tom's "OK" calls change. Use the limits below.

##### Work to these

[TABLE]

##### Tom's readings against the limits for this job

[TABLE]

##### Notes on the jobs

| **Job 1**     | Finish 32 µin Ra or better. Taper and out of round 0.0003 in (0.008 mm) maximum. Shoulder square within 0.0005 in. Seat runout to centers 0.001 in (0.025 mm) maximum. No knurling or peening. (Guide sec 5.3)                                                                                                                                     |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Job 2**     | Concentric to the register within 0.002 in (0.05 mm) TIR. Out of round 0.0006 in (0.015 mm) maximum. The ring has to slide here, so do not leave it tight. (Guide sec 5.4)                                                                                                                                                                         |
| **Job 3**     | If the counterbore lands on 7.8749, the sleeve is 7.8775. Shrink it in, pin or stake at three places on the joint, then finish bore. No filler, plating or adhesive. Make the sleeve the full width of the bore and flush or just under both faces, so the cap clearance does not change. Tom did not give that width: measure it. (Guide sec 5.4) |
| **Jobs 4, 5** | Face the spigot square within 0.002 in and break the edge. Caps sit metal to metal on the bracket. **No gasket under them,** a gasket would change both gaps. (Guide sec 5.5; Tom)                                                                                                                                                                 |
| **Job 6**     | Balance after job 1, with the rotor carried on the bearing seats. Add weight at the end-ring lugs. Do not drill the end rings. Then fit the fan and trim on its hub. (Guide sec 5.7)                                                                                                                                                               |

##### How the cap sizes were worked

(picture)

| **Step**                            | **Sum**                                                                                                                                                                                      | **Result**                      |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| Room for both spigots and both gaps | 2.2055 bracket − 1.6929 bearing                                                                                                                                                              | **0.5126 in (13.02 mm)**        |
| Where the ring sits                 | Tom found both bearing faces flush and the ring between the two spigots with 0.0016 in to spare. The ball bearing is the same width on the same shoulder, so its ring sits in the same place | **0.256 in from each cap face** |
| Inner spigot                        | 0.2559 − 0.0689 (1.75 mm, middle of Gap A). **Take off 0.069**                                                                                                                               | **0.187 in**                    |
| Outer spigot                        | 0.256 − 0.197 (5.0 mm, Gap C for the new spring in SB-09-3). **Take off 0.196**                                                                                                              | **0.059 in**                    |
| Check                               | 0.5126 − 0.187 − 0.059 = 0.2666 in (6.77 mm) left. Needed: 1.75 + 5.0 = 6.75 mm                                                                                                              | **Good**                        |

Gap C is 5.0 mm, not the 6.0 in the guide. SB-09-3 changed the spring and the gap for this frame.

##### How the other numbers were worked

| **Seat and bore targets** | Middle of the limits / 25.4. Shaft (90.003 + 90.018) / 2 = 90.0105 mm = 3.5437 in. Bore (190.000 + 190.029) / 2 = 190.0145 mm = 7.4809 in. "Keep inside" is rounded inward.                                                                                              |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Balance**               | Grade G2.5. Allowed total = 9549 × 2.5 × rotor kg / rpm. Rotor 518 lb from the guide (T1-1) = 235 kg, at 1800 rpm = 3,116 g·mm = 4.33 oz·in, split evenly, 2.16 per plane. The scale was out, so 2.1 also covers a rotor 3 % light. The drive never runs it above 60 Hz. |

##### Machining record: not measured yet, and as-left sizes

| **Check or as-left size**                                         | **Limit**                                                    | **Tim** | **Second person** |
|-------------------------------------------------------------------|--------------------------------------------------------------|---------|-------------------|
| Shaft cracks at keyway ends and bearing shoulders                 | None (Guide sec 4.6)                                         |         |                   |
| Bracket register to frame, clearance on diameter, drive / fan end | 0.000 – 0.005 in (Guide T5-8)                                |         |                   |
| Coupling hub bore when it lands, about 18 Feb. Shaft is 3.3748    | 3.375 in (ECN sec 1). Ask Kevin for the coupling maker's fit |         |                   |
| Fan-end bracket bore width (sets the sleeve length)               | Measure                                                      |         |                   |
| Drive-end seat, 3 planes × 2 directions                           | 3.5435 – 3.5440 in                                           |         |                   |
| Drive-end seat runout to shaft centers                            | 0.001 in (Guide sec 5.3)                                     |         |                   |
| Drive-end bore, 3 planes × 2 directions                           | 7.4804 – 7.4814 in                                           |         |                   |
| Fan-end bore, 3 planes × 2 directions                             | 7.4804 – 7.4814 in                                           |         |                   |
| Inner / outer cap spigots                                         | 0.187 / 0.059, ± 0.003 in                                    |         |                   |
| Residual unbalance, drive end / fan end                           | 2.1 oz·in each                                               |         |                   |

All machined seats need a second reading by a different person before assembly (Guide sec 8.1).

#### Winding: Carl Ellis

It came in as the factory 575 V winding: your strip count matches the guide line for this frame and core. It goes back as **460 V, Class H, inverter duty**. The calculation is in the Excel file with live formulas. **Please check it before you cut wire.**

##### Wind this

| **Coils**                    | 72 coils, 12 groups of 6, two layer lap, 4 pole, span **1-15**                                     | Guide sec 7.2; your strip data |
|------------------------------|----------------------------------------------------------------------------------------------------|--------------------------------|
| **Turns per coil**           | **6**, same in every coil                                                                          | Worked below                   |
| **Wires in hand**            | **3 \#16 + 4 \#17**, 7 wires, heavy, Class H, **inverter grade**                                   | Worked below; SB-12-1          |
| **Connection**               | **4 parallel wye**, 3 leads out. It was 4 parallel delta                                           | Worked below                   |
| **Mean turn**                | 57.5 in. Check it against a stripped coil before you set the form                                  | Guide T7-1                     |
| **Coil extension**           | 5.1 in connection end, 4.9 in other end. These are maximums                                        | Your strip data; Guide sec 7.4 |
| **Resistance, line to line** | **0.0572 Ω at 77 °F (25 °C)**, 0.0561 Ω at 68 °F. Accept ± 5 %, phases within 2 % of their average | Worked in Excel; Guide sec 9.1 |

##### Strip and burn-off

| **Burn off at 650 °F maximum, measured on the core iron, not the oven air.** This is a Generation 2 motor (serial BR0911, week 11 of 2009, red core-plate line). The 750 °F figure is for the next generation and would ruin this core plate. (Guide T2-2, T2-3, sec 7.1) |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **Core test, 85 kl/sq in, 10 minutes** | **Reading**       | **Limit**                  | **What we do**                                         |
|----------------------------------------|-------------------|----------------------------|--------------------------------------------------------|
| Loss before burn-off                   | 2.1 W/lb          | 4.0 W/lb                   | Good. Go ahead and burn off                            |
| Hottest spot before                    | 9 °F over average | 18 °F over average         | Good                                                   |
| **Loss after burn-off and cleaning**   | \_\_\_\_\_\_\_\_  | **2.52 W/lb** (2.1 × 1.20) | Stop and tell Deepa if over. 4.0 is not the limit here |
| **Hottest spot after**                 | \_\_\_\_\_\_\_\_  | 18 °F over average         | Look hard at slot 41                                   |

Limits from Guide T7-4. The ground was in slot 41, bottom side, with copper showing. Clean slots by brush or glass bead. If you find fused iron there, do not file it without another core test afterward. The old space heater and thermostats go in the burn-off.

##### Materials. All on the shelf except as noted

| **Item**           | **Use**                         | **Need**                      | **Free** | **Not this**                                                                                               |
|--------------------|---------------------------------|-------------------------------|----------|------------------------------------------------------------------------------------------------------------|
| **Wire \#16**      | WIR-2160, inverter grade        | **52.5 lb**. 3 spools at 17.5 | 64 lb    | WIR-1160 or 1170. Standard film is not allowed in any strand                                               |
| **Wire \#17**      | WIR-2170, inverter grade        | **55.6 lb**. 4 spools at 13.9 | 60 lb    | The other 10 lb belong to WO 26-0148                                                                       |
| **Slot liner**     | INS-302, 0.020 aramid           | 72 slots                      | 85 sq ft | INS-301, 0.015. It is what came out                                                                        |
| **Coil separator** | INS-305, 0.015 aramid           | 72 slots                      | 40 sq ft | INS-304, 0.010                                                                                             |
| **Phase paper**    | INS-310, 0.010 aramid           | Between all groups, both ends | 70 sq ft |                                                                                                            |
| **Slot wedge**     | INS-314, 0.031                  | 72 slots                      | 600 ft   | Check it is marked Class H                                                                                 |
| **Sleeving**       | INS-320, glass, silicone        | First coil lead of each group | 900 ft   |                                                                                                            |
| **Lacing cord**    | INS-326, polyester              | Lace every coil               | 14 rolls | **Check the roll is marked Class H.** If not, tell Deepa Monday so it can be ordered                       |
| **Resin**          | RES-014, epoxy, Class H, VPI    | One VPI cycle                 | 240 gal  | RES-010 in dip tank 1 is Class F                                                                           |
| **Thermostats**    | CHP-1134, CH-81170, 170 °C      | 1 set, one per phase          | 1 set    | CH-81155, 155 °C, is for Class F                                                                           |
| **Leads**          | LED-062, 1/0                    | 3 leads                       | 60 ft    | \#1 as found is good for 155 A, 1/0 for 185 A. We have 180 A. The 150 °C lead wire is what the guide lists |
| **Lugs**           | LUG-012, CL-10                  | 3                             | 8        |                                                                                                            |
| **Space heater**   | CHP-1130, CH-80150, 150 W 120 V | 1                             | 2        |                                                                                                            |

Sources: SB-12-1 sec 1, 2 and 5; Guide sec 7.5 to 7.7, T3-1, T7-6; Stores 11 Feb. Class H is needed because the motor runs at full torque down to 24 Hz. In this frame Class F stops at 30 Hz, Class H goes to 20 Hz (SB-12-1 T2). **Only 4.4 lb of \#17 is spare, so there is no second try from stock.** Split the spools and weigh them first.

##### Connection

Number the groups 1 to 12 in order around the core. S is the start of a group, F the finish. Each group is one circuit. Neighboring poles of a phase are reversed. The star point is made inside and not brought out.

| **Phase** | **Tie together and bring out** | **Tie together into the star** |
|-----------|--------------------------------|--------------------------------|
| **T1**    | S1, F4, S7, F10                | F1, S4, F7, S10                |
| **T2**    | S3, F6, S9, F12                | F3, S6, F9, S12                |
| **T3**    | S5, F8, S11, F2                | F5, S8, F11, S2                |

The guide has no connection diagram. This is the standard 60° layout for 4 poles. Check it against the old connection end before you cut it off: the groups in each phase should match. Only the delta closing changes to a star.

##### Order of work

| **1** | Record lead positions and photograph the connection end. Cut it off. Burn off, strip, clean, repeat the core test.                                                                                                                 |
|-------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **2** | Fit liners. Wind, with seven wires in hand. Expect a tight slot: 84 wires, 73.7 % fill against a limit of 74.0 %.                                                                                                                  |
| **3** | Phase paper between all groups at both ends. Sleeve the first coil lead of each group. Lace every coil.                                                                                                                            |
| **4** | Tie one 170 °C thermostat to each phase at the connection end. Wire the three in series to P1 and P2.                                                                                                                              |
| **5** | Crimp, then silver braze the lead connections. Sleeve, tie and brace. Leads T1, T2, T3 in 1/0 through the standard box. It takes up to 2/0, so the large box is not needed. Bring H1, H2, P1, P2 out beside them on the brass tag. |
| **6** | One VPI cycle in the Class H epoxy. Cure to the resin maker's sheet at the tank. The cure is not in the guide. Keep resin out of the registers and bolt holes.                                                                     |
| **7** | Strap on the space heater. Measure resistance in three phases and write it on the winding record. Hand over to Nathan. **He does the high-potential test, once. Do not do one at this bench.**                                     |

##### How the winding was chosen

[TABLE]

Every other way of making up the wire was tried in Excel. These are the ones you might reach for:

| **In hand**         | **Copper, 98 % or more** | **Fill, 74.0 % or less** | **Result**                                   |
|---------------------|--------------------------|--------------------------|----------------------------------------------|
| 5 \#15              | 102.1 %                  | 74.2 %                   | Too full, and only 55 lb of 110 on the shelf |
| 4 \#14              | 103.0 %                  | 74.4 %                   | Too full, none on the shelf                  |
| 3 \#14 + 1 \#15     | 97.7 %                   | 70.7 %                   | Short of copper, no \#14                     |
| 4 \#15 + 1 \#16     | 97.9 %                   | 71.2 %                   | Short of copper                              |
| 1 \#15 + 5 \#16     | 101.3 %                  | 74.2 %                   | Too full                                     |
| **3 \#16 + 4 \#17** | **99.9 %**               | **73.7 %**               | **Passes, and is in stock**                  |

Do not copy a 150 HP, 460 V line out of the guide. The Generation 2 one is a 444T with a 10.0 in core and the Generation 3 one has a 12.25 in core. Ours is 10.6 in. (Guide T7-1, T7-2)

#### Assembly, brake and test: Nathan Nunez

The motor leaves with a **ball bearing at both ends**, a wave spring at the drive end, a 460 V winding, and a brake on its own supply. Do not match what came out: the bearings, the spring and the brake wiring all change.

##### Pull these

| **Part**                                                 | **Stock no.**           | **Qty**    | **Note**                                                                                |
|----------------------------------------------------------|-------------------------|------------|-----------------------------------------------------------------------------------------|
| Drive-end bearing 6318/C3, steel cage                    | BRG-0398                | 1          | The one Beatriz already pulled. **Not the NU318**                                       |
| Fan-end bearing 6318/HC5C3, ceramic balls                | BRG-0402                | 1          | **Wait for Deepa's OK.** Tell her if the cage is not steel: the stock list does not say |
| Wave spring CH-74418-2                                   | CHP-1102                | 1          | Only one on hand. **Not the old -1**                                                    |
| Shaft seal CH-30337                                      | CHP-1117                | 2          | Both ends                                                                               |
| Gasket set CH-70445                                      | CHP-1120                | 1          | Generation 2 set. None under the drive-end bearing caps                                 |
| Bracket bolts 5/8-11 × 2-1/2, Gr 5                       | HDW-410                 | as removed | New. Not stainless, not M16. Check length against the old ones                          |
| Cap screws 1/2-13 × 4-1/2, Gr 5                          | HDW-420                 | as removed | New. Check length against the old ones                                                  |
| Grease Polarex EM 2                                      | GRS-201                 | 2 tubes    | 14.5 oz needed, tubes are 14 oz                                                         |
| Nickel anti-seize                                        | GRS-209                 | 1          |                                                                                         |
| Plug nut kit N870-01; cover gasket G870-04               | BRK-512; BRK-513        | 1 each     | Plug nuts are changed with the coil                                                     |
| Second nameplate; lubrication plate                      | CHP-1150; CHP-1151      | 1 each     | Text on the last page                                                                   |
| **On order:** coil K870-460; ring CH-88337; silver paint | BRK-504; CHP-1141; none | 1 each     | Expected Thu 19 Feb; Fri 20 Feb; date to come                                           |

Sources: Guide sec 5.2, 5.8, 8.1, T12-1; SB-09-3; SB-12-1 sec 3; Brake T3, T7; Stores 11 Feb. The bulletin asks for an insulating bearing at the fan end **and** a ring at the drive end. Fit both.

##### Torque, in three steps, crosswise

| **Fastener**                    | **Threads**                               | **Steps, lb-ft** | **Final, lb-ft** | **Source**           |
|---------------------------------|-------------------------------------------|------------------|------------------|----------------------|
| Bracket bolts, 5/8-11 Gr 5      | Nickel anti-seize, threads and under head | 37, 75           | **112**          | SB-09-3 T1           |
| Bearing cap screws, 1/2-13 Gr 5 | Nickel anti-seize, threads and under head | 19, 37           | **56**           | SB-09-3 T1           |
| Terminal box to frame, 3/8-16   | Clean, dry                                |                  | **25**           | Guide T8-1           |
| Terminal studs, 1/2-13 brass    | Clean, dry. No compound                   |                  | **22**           | Guide T8-1; SB-09-3  |
| Fan clamp screw                 | Clean, dry                                |                  | **18**           | Guide sec 8.3        |
| Brake housing, four 1/2-13      | Clean, dry. No compound                   |                  | **50**           | Brake sec 2; SB-09-3 |
| Brake hub set screws            | Clean, dry                                |                  | **15**           | Brake sec 2          |

The 150 and 75 in the guide are for dry threads. With anti-seize they stretch the bolt. The installer torques the foot bolts to 420 dry (Guide T8-1).

##### Assembly

| **\#** | **Step**                                                                                                                                                                                                                                                                                                                                                                                                         | **Source**                                |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| **1**  | Check Tim's as-left sizes have a second person's reading. Flush old grease out of caps, pipes and relief ports.                                                                                                                                                                                                                                                                                                  | Guide sec 4.4, 8.1                        |
| **2**  | Inner caps on the shaft first. Heat bearings by induction to **230 °F maximum**, demagnetize, seat on the shoulder and hold. A 0.0015 in feeler must not go in.                                                                                                                                                                                                                                                  | Guide sec 5.8                             |
| **3**  | **Before any grease,** bolt the motor up dry once, fan-end bearing clamped. With the rotor against its fan-end location, measure from the bracket outer face in to the bearing outer ring: **0.256 in** (accept 0.247 to 0.266, which keeps both gaps in). Less the 0.059 spigot, that is **Gap C, 5.0 mm** (limit 4.7 to 5.3). **Gap A** is then 0.5126 − 0.256 − 0.187 = 0.070 in, 1.77 mm (limit 1.5 to 2.0). | Guide T5-7; SB-09-3 T2; machining section |
| **4**  | Open it up and grease: **7.5 oz drive end, 7.0 oz fan end.** Pack the bearing full by hand, the rest in the caps, one third to one half full.                                                                                                                                                                                                                                                                    | Guide T6-2, Arr. D                        |
| **5**  | Enter the rotor over a fiber sheet. Fan-end bracket first. Clamp its bearing: cap clearance 0 to 0.10 mm (0.05 as found).                                                                                                                                                                                                                                                                                        | Guide sec 5.1, 8.1                        |
| **6**  | Drive-end bracket, wave spring in the outer gap, outer cap. No gaskets under these caps.                                                                                                                                                                                                                                                                                                                         | Guide sec 8.1; Tom                        |
| **7**  | Torque as above. Turn by hand. Air gap at four places each end, no reading more than 10 % off that end's average.                                                                                                                                                                                                                                                                                                | Guide T5-8                                |
| **8**  | Fan and cover, blade clearance 0.12 in minimum all round. Then the brake.                                                                                                                                                                                                                                                                                                                                        | Guide sec 8.3                             |
| **9**  | Two coats marine epoxy, 5 to 7 mils total. Keep it off the plates, shaft, drains, ground pad, grease fittings and the bare spot for the ring.                                                                                                                                                                                                                                                                    | Guide sec 10.4                            |
| **10** | **After the test run:** coupling hub, then the grounding ring at the drive end. Polish the shaft under the ring to bright steel, coat with silver paint, and bond the ring to bare metal on the bracket. Leave room for the ring when you set the hub.                                                                                                                                                           | SB-12-1 sec 3                             |

##### Brake: Dunmore 870-450

| **Item**                           | **As found**          | **Limit**            | **What we do**                                                                   | **Source**      |
|------------------------------------|-----------------------|----------------------|----------------------------------------------------------------------------------|-----------------|
| Torque setting                     | At full, 450 lb-ft    | At least 369 lb-ft   | **Set 400 lb-ft: both nuts back 1-1/2 turns from full**                          | Brake sec 1, T2 |
| Magnet gap                         | 0.121 in              | Reset at 0.115       | **Set to 0.075 in** (0.070 – 0.080), after the torque                            | Brake T4        |
| Coil                               | K870-575              | Supply is 480 V      | **Change to K870-460.** Fit new plug nuts, check magnet faces                    | Brake T3, sec 5 |
| Coil leads                         | On T1 and T3          | Constant 60 Hz volts | **Take off the motor leads**                                                     | Brake T3        |
| Friction discs, 3                  | 0.402 / 0.398 / 0.405 | Replace at 0.375     | Keep. Keep oil and grease off them                                               | Brake T5        |
| Stationary discs, 3                | 0.183 / 0.182 / 0.184 | Replace at 0.170     | Keep                                                                             | Brake T5        |
| End stationary disc, the thick one | Not on your sheet     | One per brake        | **Find it.** Goes on last. None in stores, so tell Deepa Monday if it is missing | Brake sec 2, T7 |
| Spring free length                 | 2.75 in, both         | Replace at 2.719     | Keep both                                                                        | Brake T5        |
| Spline backlash                    | 0.008 in              | Replace over 0.020   | Keep                                                                             | Brake T5        |
| Stub runout / adapter face runout  | Not measured          | 0.002 / 0.004 in     | Measure before the hub goes on                                                   | Brake sec 2     |

| **Torque**                        | The belt pulls back with 246 lb-ft at the motor shaft (ECN sec 1). On an incline the brake must hold 150 %: 246 × 1.5 = 369 lb-ft. The lowest setting that covers it is 400. Set both springs to full first, **2-13/32 in** over the washers, then back both nuts off 1-1/2 turns. |
|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Volts**                         | B1 and B2 go to their own terminals, marked "BRAKE 480 V 60 Hz, NOT FROM DRIVE". Kevin feeds them from MCC-4 through a contactor. 480 V on a 460 V coil is 4 % high, inside the 10 % allowed. From the drive it would see about 184 V at 24 Hz (460 × 24 / 60) and burn out.       |
| **Why not a coil off the shelf?** | There is no 230 V supply. The 115 V coil draws 31 A to pull in. Over 210 ft of \#12 (about 1.6 Ω per 1000 ft) it would see about 99 V, and needs 103.5 V.                                                                                                                          |
| **Finish**                        | Work the manual release: the hub must turn free by hand, then lock when let go. Measure the gap again after 50 stops.                                                                                                                                                              |

##### Test sheet

| **Test**                                                                             | **Accept**                                                              | **Reading** | **Source**           |
|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------|-------------|----------------------|
| **Before the motor is closed, after final cure**                                     |                                                                         |             |                      |
| Insulation resistance to ground, 500 Vdc, 1 min                                      | 100 MΩ or more, corrected to 40 °C                                      |             | Guide T9-1           |
| Resistance line to line at \_\_\_\_ °F                                               | 0.0572 Ω at 77 °F, 0.0561 at 68 °F, ± 5 %. Phases within 2 % of average |             | Excel; Guide sec 9.1 |
| High potential to ground, 1 min. **One test only, ac or dc**                         | **1920 V ac** or 3260 V dc. Any repeat at 80 %: 1536 ac or 2608 dc      |             | Guide T9-1, 460 V    |
| Surge comparison                                                                     | **1920 V peak**, traces match                                           |             | Guide T9-1, 460 V    |
| Space heater, H1-H2                                                                  | About 96 Ω (120² / 150 W). 500 Vdc to ground on its own                 |             | Guide T3-1, 9.1      |
| Thermostats, P1-P2                                                                   | Closed when cold. 500 Vdc to ground on their own                        |             | Guide sec 7.7, 9.1   |
| **After assembly. 460 V, 60 Hz sine supply, uncoupled, brake held off, half key in** |                                                                         |             |                      |
| Insulation resistance again                                                          | 100 MΩ or more, corrected to 40 °C                                      |             | Guide sec 9.1        |
| No-load amps, T1 / T2 / T3                                                           | **57.5 A**, accept 51.8 to 63.2. Unbalance 5 % or less                  |             | Excel; Guide sec 9.2 |
| Vibration, three directions, each bearing                                            | 0.15 in/s peak or less                                                  |             | Guide sec 9.2        |
| Bearing temperature, run until steady, 1 hour minimum                                | Rise 72 °F or less and level at the end                                 |             | Guide sec 9.2        |
| Brake pull-in on 480 V 60 Hz                                                         | Seats cleanly, no hum. 414 to 506 V at the coil                         |             | Brake T3, T6         |
| Brake hold, torque bar on the shaft                                                  | Holds 369 lb-ft. Our own shop check, not in the manuals                 |             | 246 × 1.5            |

Heaters and thermostats are disconnected for the winding tests. The test volts follow the new 460 V plate, not the old 575 V one. To correct insulation resistance, the usual shop rule is to halve it for each 10 °C the winding is below 40 °C, so at 68 °F you need to read 400 MΩ. The guide does not give a rule. 57.5 A = 46 × 575 / 460.

##### Plates

Leave the original plate on. Stamp these two. (Guide sec 2.3, 6.1; SB-12-1 sec 6)

[TABLE]


… (the rest is in the original file)

## WO\_26-0317\_Winding\_Calculation\_460V.xlsx

[Open the file](output/WO_26-0317_Winding_Calculation_460V.xlsx) · Excel workbook, 102 KB

**Sheet: Winding calc**

| Winding calculation: 575 V factory winding to 460 V |   |   |   |   |   |
|---|---|---|---|---|---|
| WO 26-0317 task 040   CHM445T-150-4-5-R, s/n BR0911-20613 (built week 11 of 2009, Generation 2)   Guide CH-445 sec 7.4, bulletin SB-12-1 |   |   |   |   |   |
| Wind: 6 turns per coil, 4 parallel wye, 3 #16 + 4 #17 in hand, heavy, Class H, inverter grade, span 1-15.   All 8 checks pass. |   |   |   |   |   |
| Yellow cells are inputs. Change any of them and everything below, and the result line above, recalculates. |   |   |   |   |   |
| 1  Inputs | 575 V factory | 460 V rewind | Unit | How worked | Source |
| Horsepower | 150 | 150 | hp | Same horsepower, poles and frequency | Plate; ECN-26-031 sec 2 |
| Line volts | 575 | 460 | V | 480 V bus and drive, so the motor is rated 460 V | Plate; ECN sec 3 |
| Connection, Y or D (delta) | D | Y |   | Type Y or D | Guide T7-1; chosen on sheet "Connection" |
| Parallel circuits | 4 | 4 |   | One circuit per pole group | Guide T7-1; chosen |
| Turns per coil | 13 | 6 |   | Same turns in every coil | Guide T7-1 and strip count; chosen |
| Wire size A | 14 | 16 | AWG |   | Guide T7-1 and strip count; chosen |
| Wires in hand, size A | 1 | 3 |   |   | as above |
| Wire size B | 15 | 17 | AWG |   | Guide T7-1 and strip count; chosen |
| Wires in hand, size B | 1 | 4 |   | Enter 0 for a single-size conductor | as above |
| Coils | 72 | 72 |   | 12 groups of 6, two layer. One coil per slot | Guide sec 7.2 |
| Core length | 10.6 | 10.6 | in | Table and strip reading agree | Guide T7-1; inspection sheet |
| Stator bore | 11.8 | 11.8 | in |   | Inspection sheet |
| Mean turn | 57.5 | 57.5 | in | Same span and core, so same coil | Guide T7-1 |
| Net slot area, standard liner | 0.318 | 0.318 | sq in | Gen 2, 445T. (Gen 3 is 0.331, not this motor) | Guide T7-3 |
| Taken up by 0.020 liner and 0.015 separator | 0 | 0.018 | sq in | Heavier insulation for drive duty | SB-12-1 Table 1 |
| Full-load amps, factory | 144 |   | A |   | Plate; Guide T7-1 |
| No-load amps, factory | 46 |   | A |   | Guide T7-1 |
| 2  Flux | 575 V factory | 460 V rewind | Unit | How worked | Source |
| Volts across each phase | 575 | 265.581 | V | Wye: line volts / 1.732.  Delta: line volts | Calculated |
| Turns in series per circuit | 78 | 36 | turns | Coils / 3 phases / circuits × turns per coil | Calculated |
| Volts per turn | 7.3718 | 7.3773 | V | Phase volts / turns in series. Flux follows this number | Calculated |
| Winding factor, span 1-15 | 0.8985 | 0.8985 |   | Pitch factor × spread factor, 6 slots per pole per phase. Same both ways | Standard formula |
| Peak air gap flux density | 49.2462 | 49.2826 | kl/sq in | Volts per turn / (4.44 × 60 Hz × winding factor), over one pole area. Terminal volts used | Standard formula |
| Flux against factory | 0 | 0.0007 |   | Limit is 1.5 % either way | Guide sec 7.4 |
| 3  Copper | 575 V factory | 460 V rewind | Unit | How worked | Source |
| Full-load line amps | 144 | 180 | A | Varies inversely with volts: 144 × 575 / 460 | Guide sec 7.4 |
| Amps in each circuit | 20.7846 | 45 | A | Phase amps / parallel circuits. Delta phase amps = line / 1.732 | Calculated |
| Conductor area | 7370 | 15940 | CM | Wires × bare area each, both sizes added | Guide T7-5 |
| Circular mils per amp | 354.589 | 354.222 | CM/A | Conductor area / circuit amps | Calculated |
| Circular mils per amp against factory | 1 | 0.999 |   | Limit is 98 % or more | Guide sec 7.4 |
| 4  Slot | 575 V factory | 460 V rewind | Unit | How worked | Source |
| Net slot area left for wire | 0.318 | 0.3 | sq in | 0.318 less the heavier insulation | Guide T7-3; SB-12-1 T1 |
| Wires in one slot | 52 | 84 |   | 2 coil sides × turns × wires in hand | Calculated |
| Sum of wire diameters squared | 0.2174 | 0.2212 | sq in | Overall diameter squared, added for every wire in the slot | Guide sec 7.4, T7-5 |
| Slot fill | 0.6835 | 0.7375 |   | Limit is 74.0 % or less | Guide sec 7.4 |
| 5  Test values and copper weight | 575 V factory | 460 V rewind | Unit | How worked | Source |
| No-load amps at rated volts, 60 Hz | 46 | 57.5 | A | Same core and same flux: 46 × 575 / 460 | Guide sec 7.4, 4.5 |
| No-load amps, cross-check by ampere-turns | 46 | 57.5852 | A | Same ampere-turns per circuit, adjusted for the flux change. Should land within 1 A of the line above | Calculated |
| Length of one wire in one circuit | 373.75 | 172.5 | ft | Turns in series × mean turn / 12 | Calculated |
| Conductor ohms per 1000 ft, 20 °C | 1.4059 | 0.65 | Ω | All wires in hand in parallel | Guide T7-5 |
| Resistance line to line, 25 °C | 0.0893 | 0.0572 | Ω | Wye: 2 × phase.  Delta: 2/3 × phase.  20 to 25 °C by 259.5 / 254.5 | Guide App. A |
| Factory table value, to prove the method | 0.0894 |   | Ω | Column B above should land on this | Guide T7-1 |
| Length of each wire, whole stator | 4485 | 2070 | ft | 72 coils × turns × mean turn / 12 | Calculated |
| Allowance for film, set-up and ends | 1.0815 | 1.0815 | × | 3 % film × 5 % set-up and ends (1.03 × 1.05) | Guide App. A |
| Spool weight needed, size A | 60.1465 | 52.4529 | lb | Wires × length × lb per 1000 ft × allowance | Guide T7-5, App. A |
| Spool weight needed, size B | 47.8747 | 55.6094 | lb | as above | Guide T7-5, App. A |
| Weight on each spool, size A | 60.1465 | 17.4843 | lb | One spool per wire in hand. Split the stock to this before winding | Calculated |
| Weight on each spool, size B | 47.8747 | 13.9024 | lb | as above | Calculated |
| 6  Checks on the 460 V winding | Limit | This winding | Unit | Result | Source |
| Air gap flux, departure from factory | 0.015 | 0.0007 |   | PASS | Guide sec 7.4 |
| Circular mils per amp, share of factory | 0.98 | 0.999 |   | PASS | Guide sec 7.4 |
| Slot fill | 0.74 | 0.7375 |   | PASS | Guide sec 7.4 |
| Wires in hand | 8 | 7 |   | PASS | Guide sec 7.4 |
| Two sizes, next to each other in gauge | 1 | 1 | step | PASS | Guide sec 7.4 |
| Size A, inverter grade free in stores | 64 | 52.4529 | lb | PASS | Stores list 11 Feb |

… (2 more rows in the original file)

**Sheet: Connection**

| Which connection gives whole turns at the right flux |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Exact turns = 13 × (new phase volts / 575) × (new circuits / 4).  Limit: flux within 1.5 % of factory, same turns in every coil (guide sec 7.4) |   |   |   |   |   |   |   |   |   |
| Connection | Circuits | Y or D | Phase volts | Exact turns | Turns, rounded down | Flux change | Turns, rounded up | Flux change | Result |
| 1-wye | 1 | Y | 265.581 | 1.5011 | 1 | 0.5011 | 2 | -0.2494 | No |
| 1-delta | 1 | D | 460 | 2.6 | 2 | 0.3 | 3 | -0.1333 | No |
| 2-wye | 2 | Y | 265.581 | 3.0022 | 3 | 0.0007 | 4 | -0.2494 | Flux OK at 3 turns |
| 2-delta | 2 | D | 460 | 5.2 | 5 | 0.04 | 6 | -0.1333 | No |
| 4-wye | 4 | Y | 265.581 | 6.0044 | 6 | 0.0007 | 7 | -0.1422 | Flux OK at 6 turns |
| 4-delta | 4 | D | 460 | 10.4 | 10 | 0.04 | 11 | -0.0545 | No |
| Staying with the factory 4-delta needs 10.4 turns. 10 turns puts the flux 4 % high, 11 turns puts it 5.5 % low. Neither is allowed. |   |   |   |   |   |   |   |   |   |
| 4-wye at 6 turns is right. 2-wye at 3 turns has the same flux, but the wire sheet shows it needs #13 and #14 or #14 and #15 inverter-grade wire that is not on the shelf. |   |   |   |   |   |   |   |   |   |
| Do not copy a 150 HP 460 V line out of the guide. The Gen 2 one (11 turns, 3 #15) is a 444T with a 10.0 in core, the Gen 3 one (9 turns, 3 #15) is a 445T with a 12.25 in core. |   |   |   |   |   |   |   |   |   |

**Sheet: Wire search**

| Every wire combination allowed by the guide, tried |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One size, or two sizes next to each other in gauge, up to 8 wires in hand, #13 to #19. Filter the Result column to see what passes |   |   |   |   |   |   |   |   |   |   |   |   |
| Winding A | 4-wye | circuits | 4 | turns | 6 |   | Combinations tried | 448 |   | That one is | A: 3 #16 + 4 #17 |   |
| Winding B | 2-wye | circuits | 2 | turns | 3 |   | Meet flux, copper and fill | 4 |   |   |   |   |
|   |   |   |   |   |   |   | ... and can be wound from stock | 1 |   |   |   |   |
| Winding | Size A | Wires A | Size B | Wires B | Conductor | Area, CM | CM/A against factory | Slot fill | Size A needed, lb | Size B needed, lb | Enough inverter wire on shelf | Result |
| A | 13 | 1 |   | 0 | 1 #13 | 5180 | 0.3246 | 0.2292 | 35.1477 | 0 | no | short of copper |
| A | 13 | 1 | 14 | 1 | 1 #13 + 1 #14 | 9290 | 0.5822 | 0.4153 | 35.1477 | 27.7599 | no | short of copper |
| A | 13 | 1 | 14 | 2 | 1 #13 + 2 #14 | 13400 | 0.8398 | 0.6013 | 35.1477 | 55.5199 | no | short of copper |
| A | 13 | 1 | 14 | 3 | 1 #13 + 3 #14 | 17510 | 1.0974 | 0.7874 | 35.1477 | 83.2798 | no | too full |
| A | 13 | 1 | 14 | 4 | 1 #13 + 4 #14 | 21620 | 1.3549 | 0.9734 | 35.1477 | 111.04 | no | too full |
| A | 13 | 1 | 14 | 5 | 1 #13 + 5 #14 | 25730 | 1.6125 | 1.1595 | 35.1477 | 138.8 | no | too full |
| A | 13 | 1 | 14 | 6 | 1 #13 + 6 #14 | 29840 | 1.8701 | 1.3455 | 35.1477 | 166.56 | no | too full |
| A | 13 | 1 | 14 | 7 | 1 #13 + 7 #14 | 33950 | 2.1277 | 1.5316 | 35.1477 | 194.32 | no | too full |
| A | 13 | 2 |   | 0 | 2 #13 | 10360 | 0.6493 | 0.4584 | 70.2953 | 0 | no | short of copper |
| A | 13 | 2 | 14 | 1 | 2 #13 + 1 #14 | 14470 | 0.9068 | 0.6445 | 70.2953 | 27.7599 | no | short of copper |
| A | 13 | 2 | 14 | 2 | 2 #13 + 2 #14 | 18580 | 1.1644 | 0.8305 | 70.2953 | 55.5199 | no | too full |
| A | 13 | 2 | 14 | 3 | 2 #13 + 3 #14 | 22690 | 1.422 | 1.0166 | 70.2953 | 83.2798 | no | too full |
| A | 13 | 2 | 14 | 4 | 2 #13 + 4 #14 | 26800 | 1.6796 | 1.2026 | 70.2953 | 111.04 | no | too full |
| A | 13 | 2 | 14 | 5 | 2 #13 + 5 #14 | 30910 | 1.9371 | 1.3887 | 70.2953 | 138.8 | no | too full |
| A | 13 | 2 | 14 | 6 | 2 #13 + 6 #14 | 35020 | 2.1947 | 1.5747 | 70.2953 | 166.56 | no | too full |
| A | 13 | 3 |   | 0 | 3 #13 | 15540 | 0.9739 | 0.6877 | 105.443 | 0 | no | short of copper |
| A | 13 | 3 | 14 | 1 | 3 #13 + 1 #14 | 19650 | 1.2315 | 0.8737 | 105.443 | 27.7599 | no | too full |
| A | 13 | 3 | 14 | 2 | 3 #13 + 2 #14 | 23760 | 1.489 | 1.0598 | 105.443 | 55.5199 | no | too full |
| A | 13 | 3 | 14 | 3 | 3 #13 + 3 #14 | 27870 | 1.7466 | 1.2458 | 105.443 | 83.2798 | no | too full |
| A | 13 | 3 | 14 | 4 | 3 #13 + 4 #14 | 31980 | 2.0042 | 1.4319 | 105.443 | 111.04 | no | too full |
| A | 13 | 3 | 14 | 5 | 3 #13 + 5 #14 | 36090 | 2.2618 | 1.6179 | 105.443 | 138.8 | no | too full |
| A | 13 | 4 |   | 0 | 4 #13 | 20720 | 1.2985 | 0.9169 | 140.591 | 0 | no | too full |
| A | 13 | 4 | 14 | 1 | 4 #13 + 1 #14 | 24830 | 1.5561 | 1.1029 | 140.591 | 27.7599 | no | too full |
| A | 13 | 4 | 14 | 2 | 4 #13 + 2 #14 | 28940 | 1.8137 | 1.289 | 140.591 | 55.5199 | no | too full |
| A | 13 | 4 | 14 | 3 | 4 #13 + 3 #14 | 33050 | 2.0713 | 1.475 | 140.591 | 83.2798 | no | too full |
| A | 13 | 4 | 14 | 4 | 4 #13 + 4 #14 | 37160 | 2.3288 | 1.6611 | 140.591 | 111.04 | no | too full |
| A | 13 | 5 |   | 0 | 5 #13 | 25900 | 1.6232 | 1.1461 | 175.738 | 0 | no | too full |
| A | 13 | 5 | 14 | 1 | 5 #13 + 1 #14 | 30010 | 1.8807 | 1.3321 | 175.738 | 27.7599 | no | too full |
| A | 13 | 5 | 14 | 2 | 5 #13 + 2 #14 | 34120 | 2.1383 | 1.5182 | 175.738 | 55.5199 | no | too full |
| A | 13 | 5 | 14 | 3 | 5 #13 + 3 #14 | 38230 | 2.3959 | 1.7042 | 175.738 | 83.2798 | no | too full |
| A | 13 | 6 |   | 0 | 6 #13 | 31080 | 1.9478 | 1.3753 | 210.886 | 0 | no | too full |
| A | 13 | 6 | 14 | 1 | 6 #13 + 1 #14 | 35190 | 2.2054 | 1.5614 | 210.886 | 27.7599 | no | too full |
| A | 13 | 6 | 14 | 2 | 6 #13 + 2 #14 | 39300 | 2.4629 | 1.7474 | 210.886 | 55.5199 | no | too full |
| A | 13 | 7 |   | 0 | 7 #13 | 36260 | 2.2724 | 1.6045 | 246.034 | 0 | no | too full |
| A | 13 | 7 | 14 | 1 | 7 #13 + 1 #14 | 40370 | 2.53 | 1.7906 | 246.034 | 27.7599 | no | too full |
| A | 13 | 8 |   | 0 | 8 #13 | 41440 | 2.5971 | 1.8338 | 281.181 | 0 | no | too full |
| A | 14 | 1 |   | 0 | 1 #14 | 4110 | 0.2576 | 0.186 | 27.7599 | 0 | no | short of copper |
| A | 14 | 1 | 15 | 1 | 1 #14 + 1 #15 | 7370 | 0.4619 | 0.3344 | 27.7599 | 22.096 | no | short of copper |
| A | 14 | 1 | 15 | 2 | 1 #14 + 2 #15 | 10630 | 0.6662 | 0.4828 | 27.7599 | 44.192 | no | short of copper |
| A | 14 | 1 | 15 | 3 | 1 #14 + 3 #15 | 13890 | 0.8705 | 0.6311 | 27.7599 | 66.2881 | no | short of copper |
| A | 14 | 1 | 15 | 4 | 1 #14 + 4 #15 | 17150 | 1.0748 | 0.7795 | 27.7599 | 88.3841 | no | too full |
| A | 14 | 1 | 15 | 5 | 1 #14 + 5 #15 | 20410 | 1.2791 | 0.9278 | 27.7599 | 110.48 | no | too full |
| A | 14 | 1 | 15 | 6 | 1 #14 + 6 #15 | 23670 | 1.4834 | 1.0762 | 27.7599 | 132.576 | no | too full |
| A | 14 | 1 | 15 | 7 | 1 #14 + 7 #15 | 26930 | 1.6877 | 1.2245 | 27.7599 | 154.672 | no | too full |
| A | 14 | 2 |   | 0 | 2 #14 | 8220 | 0.5151 | 0.3721 | 55.5199 | 0 | no | short of copper |
| A | 14 | 2 | 15 | 1 | 2 #14 + 1 #15 | 11480 | 0.7195 | 0.5205 | 55.5199 | 22.096 | no | short of copper |
| A | 14 | 2 | 15 | 2 | 2 #14 + 2 #15 | 14740 | 0.9238 | 0.6688 | 55.5199 | 44.192 | no | short of copper |
| A | 14 | 2 | 15 | 3 | 2 #14 + 3 #15 | 18000 | 1.1281 | 0.8172 | 55.5199 | 66.2881 | no | too full |
| A | 14 | 2 | 15 | 4 | 2 #14 + 4 #15 | 21260 | 1.3324 | 0.9655 | 55.5199 | 88.3841 | no | too full |
| A | 14 | 2 | 15 | 5 | 2 #14 + 5 #15 | 24520 | 1.5367 | 1.1139 | 55.5199 | 110.48 | no | too full |
| A | 14 | 2 | 15 | 6 | 2 #14 + 6 #15 | 27780 | 1.741 | 1.2622 | 55.5199 | 132.576 | no | too full |
| A | 14 | 3 |   | 0 | 3 #14 | 12330 | 0.7727 | 0.5581 | 83.2798 | 0 | no | short of copper |
| A | 14 | 3 | 15 | 1 | 3 #14 + 1 #15 | 15590 | 0.977 | 0.7065 | 83.2798 | 22.096 | no | short of copper |
| A | 14 | 3 | 15 | 2 | 3 #14 + 2 #15 | 18850 | 1.1813 | 0.8549 | 83.2798 | 44.192 | no | too full |

… (394 more rows in the original file)

**Sheet: Resistance by temp**

| Line-to-line resistance to expect at the temperature you test |   |   |   |   |
|---|---|---|---|---|
| Copper at t °C = value at 25 °C × (234.5 + t) / 259.5 (guide App. A).  Accept within 5 % of record, three phases within 2 % of their average (guide sec 9.1) |   |   |   |   |
| Winding temp, °F | °C | Expected, Ω | Low limit, Ω | High limit, Ω |
| 55 | 12.7778 | 0.0545 | 0.0518 | 0.0572 |
| 60 | 15.5556 | 0.0551 | 0.0523 | 0.0578 |
| 65 | 18.3333 | 0.0557 | 0.0529 | 0.0585 |
| 68 | 20 | 0.0561 | 0.0533 | 0.0589 |
| 70 | 21.1111 | 0.0563 | 0.0535 | 0.0591 |
| 75 | 23.8889 | 0.0569 | 0.0541 | 0.0598 |
| 77 | 25 | 0.0572 | 0.0543 | 0.06 |
| 80 | 26.6667 | 0.0575 | 0.0547 | 0.0604 |
| 85 | 29.4444 | 0.0581 | 0.0552 | 0.0611 |
| 90 | 32.2222 | 0.0588 | 0.0558 | 0.0617 |

**Sheet: Winding record**

| Winding record |   |   |   |
|---|---|---|---|
| Form from guide CH-445 Table A-2. "To wind" comes from the calculation. Carl fills in the last column |   |   |   |
| Item | As found | To wind | As wound |
| Slots / poles / span | 72 / 4 / 1-15 | 72 / 4 / 1-15 |   |
| Groups | 12 groups of 6 | 12 groups of 6 |   |
| Turns per coil | 13 | 6 |   |
| Wires in hand and size | 1 #14 + 1 #15 heavy | 3 #16 + 4 #17 heavy, Class H, inverter grade |   |
| Connection | 4 parallel delta, 3 leads | 4 parallel wye, 3 leads |   |
| Core length | 10.6 in | 10.6 in |   |
| Coil extension, connection end | 5.1 in | 5.1 in maximum |   |
| Coil extension, other end | 4.9 in | 4.9 in maximum |   |
| Slot liner / separator | 0.015 in / not recorded | 0.020 in aramid / 0.015 in aramid |   |
| Copper weight removed / used, size A | not weighed | 52.4529 |   |
| Copper weight removed / used, size B | not weighed | 55.6094 |   |
| Resistance line to line, 25 °C | not recorded (guide 0.0894 Ω) | 0.0572 |   |
| No-load amps, 460 V 60 Hz | 46 A at 575 V (guide) | 57.5 |   |
| Core loss before / after burn-off | 2.1 W/lb | 2.52 W/lb maximum after |   |
| Wound by / date |   |   |   |
| Calculation checked by / date |   |   |   |

**Sheet: Wire data**

| Wire data and inverter-grade stock |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Bare area, diameter, weight and ohms: guide CH-445 Table 7-5. Stock: Stores list 11 Feb 2026, inverter grade only |   |   |   |   |   |   |   |
| AWG | Bare area, CM | Largest OD, in | Copper, lb per 1000 ft | Ohms per 1000 ft, 20 °C | Inverter grade free, lb | Stock no. | If not enough on the shelf |
| 13 | 5180 | 0.0757 | 15.7 | 2 | 0 | none | Inverter grade not listed. Standard only (WIR-1130), not allowed |
| 14 | 4110 | 0.0682 | 12.4 | 2.52 | 0 | WIR-2140 | 15 working days from order |
| 15 | 3260 | 0.0609 | 9.87 | 3.18 | 55 | WIR-2150 | 160 lb due 6 Mar |
| 16 | 2580 | 0.0545 | 7.81 | 4.02 | 64 | WIR-2160 |   |
| 17 | 2050 | 0.0488 | 6.21 | 5.05 | 60 | WIR-2170 | 70 on hand, 10 belong to WO 26-0148 |
| 18 | 1620 | 0.0437 | 4.92 | 6.39 | 22 | WIR-2180 |   |
| 19 | 1290 | 0.0391 | 3.9 | 8.05 | 0 | none | Not listed |
