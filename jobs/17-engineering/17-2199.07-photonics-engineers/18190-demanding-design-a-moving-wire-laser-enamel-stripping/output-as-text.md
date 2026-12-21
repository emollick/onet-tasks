# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## design\_note.docx

[Open the file](output/design_note.docx) · Word document, 176 KB

**ST-030 enamel strip station: design note**

*For Carolyn Maldonado, Alejandra Harris, Laura and Lisa Stevens. For the Cell 4 concept freeze, April 23, 2026. Working: strip_station_design.xlsx. Drawing: ST-030_arrangement.*

#### 1 The design

**Two L500 lasers feed four scan heads set at 45° round the wire. The kit runs in 219 s against the 225 s limit, and the purchased equipment costs \$523,000 against \$540,000.** On paper the design meets every Must that can be shown on paper. Class 1 has to be measured, the four turning mirrors need a ruling under M11, and edge position (M3) depends on a trim at set-up. We lose S1, S2 and S4, and most of S3.

(picture)

*Four heads one after another along the wire, square to it, rolled 45° from vertical. Blue is laser A, purple is laser B. Full dimensions are on the drawing.*

- **Four heads.** Residue stays under 5 % only while the beam is within 55° of square to the surface. One head can therefore clean about 106° of the wire, and three cannot get round. Each of our heads does half a wide face, one corner and half a narrow face. The worst angle is 49°.

- **Settings.** 1.55 mJ at the laser (1.37 mJ at the wire), 320 kHz, 6.9 m/s, 0.19 mm spot, four passes. This clears the greatest build (0.115 flats, 0.140 corners) at 90 % energy. M1 holds down to 88 %. The margin is small both ways: the laser setting can only lie between 1.52 and 1.59 mJ, with too little stripping below and copper melting above.

- **F330 lens.** The wire does not stop, so each head must finish while the zone is in its field. The 220 mm field gives 0.49 s at 415 mm/s and the head needs 0.43 s.

- **Laser sharing.** Laser A serves the two top heads (H1, H3) and laser B the two bottom heads (H2, H4), each through a beam switch. The heads on one laser are 604 mm apart. At that spacing their zones arrive in turn for all the conductor lengths in the kit. I ran three kits back to back: all 2,448 head jobs finish, the closest with 0.04 s to spare.

- **Two feed speeds.** 415 mm/s for the U types and 160 mm/s for each run of 12 leads, 23 s at a time, which is inside the 60 s buffer. Both speeds avoid the band from 220 to 300 mm/s, where Roger's log shows the wire twisting by up to 3°.

| **Must**                  | **Result** | **Limit**     | **Must**                   | **Result** | **Limit**      |
|---------------------------|------------|---------------|----------------------------|------------|----------------|
| M1 depth reached / enamel | 1.07       | 1.05          | M4 rise in enamel left on  | 79 K       | 100 K          |
| M2 fluence on copper      | 9.8 J/cm²  | 10.1 (remelt) | M5 kit, three back to back | 219 s      | 225 s          |
| M3 taper                  | 0.20 mm    | 0.25 mm       | M6 M1 holds down to        | 88 %       | 90 %           |
| M3 edge against nominal   | 0.345 mm   | 0.35 mm       | M8 reach with 120 clear    | 624 mm     | 687 mm (guard) |
| M3 side to side           | 0.39 mm\*  | 0.40 mm       | M10 purchased equipment    | \$523,000  | \$540,000      |

\* M3 is the tightest Must. The lens leans the beam by up to 17° at the end of the field, so edges shift as a zone moves through. The recipe corrects each scan line for this. Most zones then hold 0.35 mm and lead zones 0.39 mm, adding every error straight. About 10 zones a kit, next to the lead runs, would reach 0.51 mm that way (0.39 mm as root sum of squares). Trimming the head positions on a first strip brings them to 0.33 mm. **That trim is part of the design, not an option.**

#### 2 What we give up, and what I turned down

| **Should**                  | **Why it goes**                                                                                     | **What it takes to get it back**                                                                                                                                                                  |
|-----------------------------|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S1 One wire speed           | Leads are 236 mm apart with 31 mm zones. The fastest single speed is 165 mm/s, about 478 s a kit.   | 352 mm/s throughout needs one laser per head, each about 1.3 times faster than an L500 in this job. AEL-07 has none.                                                                              |
| S2 Half rate, one laser out | Each laser strips half the way round, so with one out we make nothing.                              | A third L500 in place with selector switches: about \$111,000 more, \$634,000 in all. Short of that, **buy one spare L500 (\$86,400, spares budget)**. Without it a dead laser is a 12-week stop. |
| S3 Same parts as Line 1     | We keep the SH20. Four L200 would take about 370 s a kit. The F254 field is too short: about 265 s. | Relax M5 to those times.                                                                                                                                                                          |
| S4 176 s                    | We reach 219 s.                                                                                     | Four L500 (about \$671,000) still take about 195 s. It needs a second station or a faster laser.                                                                                                  |

- **Heads at 0, 90, 180 and 270°.** With F330 the side head needs 806 mm and the aisle gives 700. With F254 it needs 699, which leaves no room for a guard. One lens would also look straight up, and heads would face each other square on, as on Line 1.

- **L1000.** It stops at 100 kHz. At a safe fluence it puts only about 330 W on the wire for \$171,500.

- **CO2 (C400).** Never better than 7.4 % residue, and AEL-07 has no optics for it.

- **Dwight's trial settings as they stand.** His energies were at the workpiece in a 0.10 mm spot. Ours is 3.4 times the area, so his millijoules do not carry over. His fluence does.

##### What burned laser 2 on Line 1

I think it was head 1, not our copper and not the power on head 2. Both heads look square at bare copper, yet only laser 2 failed. Its shutter stood open while head 1 cut the 1.8 mm edges, and light passing the wire went straight into head 2. The change of shutter order in September is what stopped it. This is my reading of two work orders, not a proof. On ST-030 the pattern stays on the wire, facing heads are at least 320 mm apart along it, a stray beam has moved at most 228 mm by the time it reaches a facing lens plane, and the idle switch port is closed. Please keep the Line 1 shutter order as it is.

**Glass.** The bottom heads look up at 45°, not straight up, and stand 385 mm off. Suction sits directly under the bottom surfaces, so flakes fall into it and not onto the glass. I expect better than 2 shifts but cannot promise a figure. Watch H2 and H4.

#### 3 Laser safety: how the box stays Class 1 with wire running through

Inside is Class 4: two 500 W beams at 1064 nm, invisible. Outside must be Class 1 in normal running, doors shut.

- **Guard.** Full steel enclosure with no gaps. Four aisle doors and one rear panel, all with interlocks that cut both lasers. OD7 window. Beam tubes are closed, and a tool is needed to open them.

- **Wire openings.** Each port butts against the fixed guide of ST-020 or ST-040, so nobody can get an eye or a hand to the opening. The hole is about 7.0 x 3.8 mm round a 5.2 x 2.0 mm wire. The only straight way out is the 0.9 mm gap along the wire surface. I estimate 0.4 mW gets through, against a Class 1 limit of about 1.95 mW (IEC 60825-1). **An estimate with that little margin is not enough to sign on. It must be measured.**

- **No wire.** Without wire the beams miss and the port is an open hole. Switches at guides G1 and G3 hold the lasers off unless wire is present.

- **Stray beam.** Each head faces a dump plate turned 10° so it cannot reflect back. If a scan mirror stops or a card faults, both lasers trip.

- **Sign-off test.** Doors shut, ST-020 and ST-040 guards open, full power, wire running: 0.2 mW or less at every seam, window and port. If a port fails, it gets a longer labyrinth before the station runs.

For Lisa to settle: whether a laser product built for our own use needs an FDA report (21 CFR 1040.10), and who acts as laser safety officer for service with doors open.

#### 4 Fume: what is in it and how it is caught

The enamel is polyamide-imide, usually made from trimellitic anhydride and the isocyanate MDI. When it burns, expect:

- **Gases:** carbon monoxide, hydrogen cyanide, nitrogen oxides, benzene and other aromatics.

- **Sensitizers and toxics in small amounts:** MDI, its amine MDA (an OSHA-regulated carcinogen), trimellitic anhydride, leftover NMP solvent.

- **Dust:** very fine soot, brown enamel flakes, a little copper oxide. It can burn in the duct.

This list is from the general chemistry of PAI. Our datasheet does not give it, and nobody has sampled our wire. Get the supplier's safety data sheet and sample on the bench (test 5) before the plant air case is signed.

**How much:** 7.9 g a kit, about 130 g an hour. **How it is caught:** a nozzle 55 mm from the wire at each head, above it for the top heads and below it for the bottom ones. Each pulls 450 m³/h, about 4 m/s at the wire. Cross-jets keep smoke off the glass. The whole guard runs under suction, so ports and seams leak inward. The extractor has a spark trap, pre-filter, HEPA and carbon.

**What the filters do not catch:** carbon does nothing for carbon monoxide and holds hydrogen cyanide poorly. **So the air must go out through the roof duct and never back into the room.** Check whether the roof discharge needs an air permit.

**Interlock:** low flow stops the lasers. Doors stay locked for 35 s after the last pulse, about five air changes. This protects the product too, because Dwight's two runs with the hose off removed 12 and 20 % less. Filters and trays are changed with gloves and P100, by wet wipe or HEPA vacuum, and bagged.

#### 5 Prove on the bench before we cut metal

| **Test**                                                                                                                                                                                                         | **Why**                                                                                                                                                             | **Pass**                                                                                                                   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **1 Removal and copper at our settings.** Evaluation L500 with the x2.0 expander taken out and the F254 gives a 0.21 mm spot, close to ours. Scale energy and pitch to the spot. Wire at 45°, top-of-build coil. | Our pulses are closer together than any he tried for depth or for copper. If it needs five passes, M5 fails. **Do this before the lasers are ordered on April 24.** | Residue 5 % or less at 90 % energy in four passes. No remelt and 5 um or less at +3 %. Edge char no more than his 0.04 mm. |
| **2 Moving wire,** one head, F330, both zone lengths and speeds.                                                                                                                                                 | Nothing in PL-2603 ran on moving wire.                                                                                                                              | Taper 0.25 mm or less. Edges follow the recipe correction, with the right sign.                                            |
| **3 Edge heat,** 36 J/mm over 2.2 s.                                                                                                                                                                             | Same method as sheet 7.                                                                                                                                             | 100 K or less at 2 mm.                                                                                                     |
| **4 Feed log again,** guides 260 mm apart, 100 to 500 mm/s in steps of 20.                                                                                                                                       | The shaking band may move when the guides are closer.                                                                                                               | Shift 0.19 mm or less, twist 1.4° or less at 160 and 415 mm/s.                                                             |
| **5 Fume sample** in the bench duct.                                                                                                                                                                             | See section 4.                                                                                                                                                      | Lisa sets the limits.                                                                                                      |
| **6 Port mock-up** with wire in it.                                                                                                                                                                              | See section 3.                                                                                                                                                      | 0.2 mW or less outside.                                                                                                    |

#### 6 What I need from you, and what I assumed

- **Mirrors (Carolyn, Laura).** AEL-07 has no turning mirrors or beam tubes, and the switches are no use without them. I have treated them as made in house. If they count as purchased equipment, M11 needs your ruling. \$17,000 is left under M10.

- **Lead time (Alejandra).** The L500 is 12 weeks: ordered April 24, here about July 17. AEL-07 gives no lead time for anything else, so Purchasing needs to ask.

- **Sizes (Anthony).** AEL-07 gives no sizes for the mounts, nozzles, ports, glass drawers, encoder or camera. The drawing marks mine with an A. Get outline drawings before detailing them. The encoder wheels must be 38 mm or less to fit.

- **Controls (A. Cruz).** CS-0192 does not say which way z runs or whether one line position may have several rows. I took z as positive toward ST-040 and wrote one row per pass.

- **Cutter.** I assumed ST-040 cuts from our encoder. LY-0430 does not show where the shear is.

The full list of assumptions is on the Assumptions sheet of the workbook.

## scan\_recipe.csv

[Open the file](output/scan_recipe.csv) · CSV table, 52 KB

| # Recipe ST-030-001 | first load for ST-030 (Cell 4). Wire WD-20871 rev B | 5.00 x 1.80. Format CS-0192 issue 3. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # NOT YET PROVEN ON MOVING WIRE. Load for bench tests first; see the design note | section 5. |   |   |   |   |   |   |   |   |
| # pulse\_mj is the laser setting. It gives 1.37 mJ at the wire with clean glass (transmission 0.886) and 9.5 J/cm2 peak in a 0.192 mm spot. |   |   |   |   |   |   |   |   |   |
| # Set-up rule: measure the spot and the energy at the wire | then set pulse\_mj for 9.5 J/cm2. Do not go above 9.75 J/cm2. |   |   |   |   |   |   |   |   |
| # Every scan line is its own row and is fired once (passes = 1). Each part of the wire gets FOUR passes | written as four sets of rows. |   |   |   |   |   |   |   |   |
| # Sets 2 and 4 sit half a line pitch across from sets 1 and 3. The wire is done in three bands of 12 lines: band 2 | then 3 | then 1. |   |   |   |   |   |   |   |
| # z\_start and z\_end are moved by up to 0.2 mm from +/-9.00 and +/-15.50. This corrects the lean of the beam away from the field center. Every line is full zone length. |   |   |   |   |   |   |   |   |   |
| # z is taken as positive toward ST-040. Lens focus and field table are set 1.40 mm from the wire axis toward the head. |   |   |   |   |   |   |   |   |   |
| # Turn-back time used in the design: 0.428 ms per line (SH20 with F330 at 7.3 m/s | scan speed plus wire speed). |   |   |   |   |   |   |   |   |
| #HEAD | H1 | A | 140.0 | 45 |   |   |   |   |   |
| #HEAD | H2 | B | 424.0 | 135 |   |   |   |   |   |
| #HEAD | H3 | A | 744.0 | 315 |   |   |   |   |   |
| #HEAD | H4 | B | 1028.0 | 225 |   |   |   |   |   |
| #FEED | S18 | 415 |   |   |   |   |   |   |   |
| #FEED | S31 | 160 |   |   |   |   |   |   |   |
| head | zone\_type | line\_no | u\_mm | z\_start\_mm | z\_end\_mm | speed\_m\_s | prf\_khz | pulse\_mj | passes |
| H1 | S18 | 1 | -0.139 | -9.002 | 8.998 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 2 | -0.219 | 8.981 | -9.019 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 3 | -0.300 | -9.035 | 8.965 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 4 | -0.380 | 8.949 | -9.051 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 5 | -0.460 | -9.067 | 8.933 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 6 | -0.541 | 8.918 | -9.082 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 7 | -0.621 | -9.096 | 8.904 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 8 | -0.702 | 8.890 | -9.110 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 9 | -0.782 | -9.122 | 8.878 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 10 | -0.862 | 8.871 | -9.129 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 11 | -0.943 | -9.134 | 8.866 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 12 | -1.023 | 8.864 | -9.136 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 13 | -0.179 | -9.009 | 8.991 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 14 | -0.259 | 8.977 | -9.023 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 15 | -0.340 | -9.037 | 8.963 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 16 | -0.420 | 8.950 | -9.050 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 17 | -0.501 | -9.063 | 8.937 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 18 | -0.581 | 8.924 | -9.076 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 19 | -0.661 | -9.088 | 8.912 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 20 | -0.742 | 8.901 | -9.099 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 21 | -0.822 | -9.107 | 8.893 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 22 | -0.903 | 8.889 | -9.111 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 23 | -0.983 | -9.113 | 8.887 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 24 | -1.063 | 8.886 | -9.114 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 25 | -0.139 | -9.002 | 8.998 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 26 | -0.219 | 8.987 | -9.013 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 27 | -0.300 | -9.025 | 8.975 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 28 | -0.380 | 8.964 | -9.036 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 29 | -0.460 | -9.046 | 8.954 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 30 | -0.541 | 8.944 | -9.056 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 31 | -0.621 | -9.066 | 8.934 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 32 | -0.702 | 8.925 | -9.075 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 33 | -0.782 | -9.083 | 8.917 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 34 | -0.862 | 8.913 | -9.087 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 35 | -0.943 | -9.089 | 8.911 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 36 | -1.023 | 8.910 | -9.090 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 37 | -0.179 | -9.006 | 8.994 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 38 | -0.259 | 8.985 | -9.015 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 39 | -0.340 | -9.024 | 8.976 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 40 | -0.420 | 8.968 | -9.032 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 41 | -0.501 | -9.040 | 8.960 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 42 | -0.581 | 8.952 | -9.048 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 43 | -0.661 | -9.055 | 8.945 | 6.9 | 320 | 1.55 | 1 |
| H1 | S18 | 44 | -0.742 | 8.939 | -9.061 | 6.9 | 320 | 1.55 | 1 |

… (1,092 more rows in the original file)

## ST-030\_arrangement.dxf

[Open the file](output/ST-030_arrangement.dxf) · CAD drawing (DXF), 413 KB

```
Drawing with 1,389 objects on the layers 0, Defpoints, LY0430_WIRE_CL, LY0430_EXISTING, LY0430_STATION_SPACE, LY0430_BUILDING, LY0430_AISLE, LY0430_TEXT, LY0430_DIM, WIRE, HEAD_A, HEAD_B, HEAD_CLEAR_120, BEAM, BEAM_STRAY, BEAM_PATH, DUMP, FUME, GUIDE, CAMERA, FRAME, GUARD, DOOR, DIM, TEXT, TABLE, BORDER, COPPER, ENAMEL, COVER_H1, COVER_H2, COVER_H3, COVER_H4
Text in the drawing:
ST-020 STRAIGHTENER
OUTFEED GUIDE
ST-040 CUTTER
INFEED GUIDE
COLUMN C-14, 400 x 400
250 mm ROOF DUCT DROP ABOVE
AISLE LINE, FORK TRUCK ROUTE THIS SIDE
PLAN
DATUM x = 0, y = 0
FLOOR
ST-020
ST-040
CABLE TRAY, UNDERSIDE 2350
ELEVATION FROM AISLE
AISLE SIDE
LOOKING FROM ST-020 TO ST-040
WIRE FEED
COLUMN C-14
H1
roll 45
laser A
H1
roll 45
laser A
H1
x = 140
H2
roll 135
laser B
H2
roll 135
laser B
H2
x = 424
H3
roll 315
laser A
H3
roll 315
laser A
H3
x = 744
H4
roll 225
laser B
H4
roll 225
laser B
H4
x = 1028
guides G1, G2, G3 and wheel EN1
lens axes H1 to H4
guard outside face
BS2-A above wire, isolator and BE1.4 behind it
BS2-B below wire (dashed)
fume header A, out through rear guard to FX1
BD1 for H1 (below wire)
BD1 for H4 (above wire)
rear panel x 90 to 850, interlocked
G1
G2 and encoder wheels EN1
G3
WP1 wire port in, butts on ST-020 guide
WP1 wire port out, butts on ST-040 guide
VI1 camera ring, looks at x = 1149
4 service doors, interlocked, open to aisle for service only
LIMIT OF ST-030 SPACE
beam line A
beam line B
BS2-A 260 x 180 x 120
BS2-B 260 x 180 x 120
enclosed beam tube, one turning mirror at each head
fume header A
fume header B
FN1, mouth 55 above wire at H1, H3
FN1, mouth 55 below wire at H2, H4
flake tray under H1 and H3
guard top 2100 above floor
FR1 base, top at 200 above floor
post and rails, FR1
45°
45°
wide face level, 1150 above floor
isolator, BE1.4, BS2-A
BS2-B
duct to FX1
HM1 on rail (4 places)
BD1 dump, tilted 10° (4 places)
guard, door side
FN1 nozzles above and below wire
NOTES
1. Dimensions in mm. Full size in model space. Views and space taken from LY-0430 rev A.
    Plan is in LY-0430 coordinates: x from the datum at ST-020, y = 0 on the wire, + toward the column.
2. z is height from the wire centerline. Add 1150 for height above floor.
3. roll is as CS-0192: looking from ST-020 toward ST-040, 0 is straight above, clockwise positive.
4. Every lens axis is square to the wire and meets it at the x given. Lens focus is 1.4 from the wire
    axis toward the head, so the lens front is 385.4 from the wire axis.
5. Dashed outline is the LY-0430 limit. Guard outside faces are 10 inside it on the aisle,
    70 inside on the column side, 2 inside at each end.
6. Sizes marked L in the table are from AEL-07. Sizes marked A are not on AEL-07 and are my envelope.
    Get the maker's outline drawing before detailing anything marked A.
7. Turning mirrors, beam tubes, flake trays, brackets: made in house. They are not on AEL-07.
8. Set the working field of all four cards to 220. Nothing but the wire may sit inside the field lines.
9. With no wire in place, light at the ends of the field reaches the guide and port edges before the dumps.
    Wire-present switch at G1 and G3 must hold the lasers off. Shield guide edges with anodized plate.
10. Laser racks, chiller and extractor stand behind column C-14 and are not shown (LY-0430 note 3).
11. First issue for concept freeze. Not checked. Not for manufacture.
PLACEMENT TABLE, SHEET 1 AND 2
Tag
Item
x
y
z
Set to
Size
Source
H1
F330 lens, front face center
140
-272.5
272.5
roll 45
dia 120 x 92
L
H1
SH20 body center
140
-411.8
411.8
roll 45
125 along x, 150, 210
L
H2
F330 lens, front face center
424
-272.5
-272.5
roll 135
dia 120 x 92
L
H2
SH20 body center
424
-411.8
-411.8
roll 135
125 along x, 150, 210
L
H3
F330 lens, front face center
744
272.5
272.5
roll 315
dia 120 x 92
L
H3
SH20 body center
744
411.8
411.8
roll 315
125 along x, 150, 210
L
H4
F330 lens, front face center
1028
272.5
-272.5
roll 225
dia 120 x 92
L
H4
SH20 body center
1028
411.8
-411.8
roll 225
125 along x, 150, 210
L
H1
CX1 glass drawer center
140
-259.8
259.8
roll 45
140 x 130 x 34
A
H2
CX1 glass drawer center
424
-259.8
-259.8
roll 135
140 x 130 x 34
A
H3
CX1 glass drawer center
744
259.8
259.8
roll 315
140 x 130 x 34
A
H4
CX1 glass drawer center
1028
259.8
-259.8
roll 225
140 x 130 x 34
A
H1
HM1 mount center
140
-486.1
337.6
roll 45
125 x 60 x 180
A
H2
HM1 mount center
424
-486.1
-337.6
roll 135
125 x 60 x 180
A
H3
HM1 mount center
744
486.1
337.6
roll 315
125 x 60 x 180
A
H4
HM1 mount center
1028
486.1
-337.6
roll 225
125 x 60 x 180
A
H1
BD1 dump plate center
152
53.7
-82
faces roll 55
300 along x, 200 x 12
L
H2
BD1 dump plate center
424
53.7
82
faces roll 145
300 along x, 200 x 12
L
H3
BD1 dump plate center
738
-53.7
-82
faces roll 305
300 along x, 200 x 12
L
H4
BD1 dump plate center
1028
-103.2
32.5
faces roll 215
300 along x, 200 x 12
L
H1
FN1 nozzle, mouth center
140
0
55
faces wire
210 along x, 60
A
H2
FN1 nozzle, mouth center
424
0
-55
faces wire
210 along x, 60
A
H3
FN1 nozzle, mouth center
744
0
55
faces wire
210 along x, 60
A
H4
FN1 nozzle, mouth center
1028
0
-55
faces wire
210 along x, 60
A
G1
GC1 guide center
282
0
0
-
60 along x, 90 x 90
L, A
G2
GC1 guide center
566
0
0
-
60 along x, 90 x 90
L, A
G3
GC1 guide center
886
0
0
-
60 along x, 90 x 90
L, A
EN1
encoder wheels, contact point
615
0
0
top, bottom
dia 38 max, 8 wide
A
WP1
wire port in, center
14
0
0
-
24 along x, 80 x 80
A
WP1
wire port out, center
1168
0
0
-
20 along x, 80 x 80
A
BS2-A
beam switch center
442
0
823.6
-
260 x 180 x 120
L
BE-A
BE1.4 expander center
442
130
823.6
beam along y
60 x 80 x 60
A
L500-A
isolator center
442
295
823.6
beam along y
90 x 250 x 90
A
BS2-B
beam switch center
726
0
-823.6
-
260 x 180 x 120
L
BE-B
BE1.4 expander center
726
130
-823.6
beam along y
60 x 80 x 60
A
L500-B
isolator center
726
295
-823.6
beam along y
90 x 250 x 90
A
M-H1
turning mirror center
140
0
823.6
-
50 cube
A
M-H2
turning mirror center
424
0
-823.6
-
50 cube
A
M-H3
turning mirror center
744
0
823.6
-
50 cube
A
M-H4
turning mirror center
1028
0
-823.6
-
50 cube
A
VI1-1
camera center, aims at x 1149
1158
-11.3
129.5
roll 5
34 x 36 x 60
A
VI1-2
camera center, aims at x 1149
1158
-123.6
-40.2
roll 108
34 x 36 x 60
A
VI1-3
camera center, aims at x 1149
1158
44.5
-122.2
roll 200
34 x 36 x 60
A
VI1-4
camera center, aims at x 1149
1158
122.2
44.5
roll 290
34 x 36 x 60
A
TR1
flake tray center
140
0
-205
-
220 x 200 x 20
A
TR2
flake tray center
744
0
-205
-
220 x 200 x 20
A
HDR-A
fume header axis, leaves at x 442
442
0
420
along x
dia 150
A
HDR-B
fume header axis, leaves at x 726
726
0
-420
along x
dia 150
A
FR1
head rail center
590
-537.3
286.4
along x
60 x 60 x 1040
A
FR1
head rail center
590
537.3
286.4
along x
60 x 60 x 1040
A
FR1
head rail center
590
-537.3
-286.4
along x
60 x 60 x 1040
A
FR1
head rail center
590
537.3
-286.4
along x
60 x 60 x 1040
A
FR1
base center
590
0
-1050
-
1160 x 1340 x 200
A
EC1
guard outside, center
590
0
-100
-
1176 x 1380 x 2100
A
LINE KEY
Heads, lenses, glass drawers on laser A (H1, H3)
Heads, lenses, glass drawers on laser B (H2, H4)
120 clear behind each head
Limits of the 220 field, lens to wire
Same rays past the wire, to the dump (only if the wire is missing)
Beam switch, expander, isolator, beam tube, turning mirror
Beam dumps
Fume nozzles, ducts, flake trays
Wire guides and encoder wheels
Fluorescence camera
Frame, rails, head mounts
Guard and wire ports
Space limit from LY-0430
In plan, dashed outlines are below the wire. In elevation, dashed outlines are behind the wire.
KESSLING DRIVE SYSTEMS
Central Manufacturing Engineering, Columbia, SC
Plan, elevation and end view
Enamel strip station ST-030, Cell 4
Scale 1:10 at A1 unless noted
Space from LY-0430 rev A. Requirements ES-4417 rev C.
ST-030 arrangement
Drawing no.:                      Rev: first issue
Drawn:
Checked:
April 2026
Sheet 1 of 2
KESSLING DRIVE SYSTEMS
Central Manufacturing Engineering, Columbia, SC
Wire coverage and sections at each head
Enamel strip station ST-030, Cell 4
Scale 1:10 at A1 unless noted
Space from LY-0430 rev A. Requirements ES-4417 rev C.
ST-030 arrangement
Drawing no.:                      Rev: first issue
Drawn:
Checked:
April 2026
Sheet 2 of 2
WIRE SECTION, WHAT EACH BEAM COVERS
Looking from ST-020 toward ST-040. Drawn at 400 times full size (40:1 on the A1 plot). Dimensions are true size in mm.
H1, roll 45
x = 140, laser A
H2, roll 135
x = 424, laser B
H3, roll 315
x = 744, laser A
H4, roll 225
x = 1028, laser B
enamel on flats 0.115 (greatest)
0.140 at corner (greatest), R 0.60
aisle side
column side
Colored bands show the part of the surface each head strips. Bands overlap at the middle of every face so that the worst measured wire movement cannot open a gap.
Beam angle to the surface is 45° on all flats and 0° to 45° round the corners. With twist, set-up error and field angle the most is 49°. Residue stays under 5 % up to 55°.
WHAT EACH HEAD DOES
Head
Roll
x
Laser
Covers, seen from ST-020 to ST-040
u from
u to
Lines
Passes
H1
45
140
A
aisle half of top face, top aisle corner, upper half of aisle edge
-1.988
0.826
36
4
H2
135
424
B
aisle half of bottom face, bottom aisle corner, lower half of aisle edge
-0.826
1.988
36
4
H3
315
744
A
column half of top face, top column corner, upper half of column edge
-0.826
1.988
36
4
H4
225
1028
B
column half of bottom face, bottom column corner, lower half of column edge
-1.988
0.826
36
4
u is as CS-0192. Passes 2 and 4 use 35 lines set half a pitch across. Line pitch 0.0804, spot 0.192 at focus.
ALONG THE WIRE
Along the wire
from x
to x
Room
What is there
ST-030 end to H1 field
0
30
30
WP1 wire port, 24 long
H1 field
30
250
220
wire only
gap 1
250
314
64
G1, 252 to 312
H2 field
314
534
220
wire only
gap 2
534
634
100
G2, 536 to 596; encoder wheels touch at 615
H3 field
634
854
220
wire only
gap 3
854
918
64
G3, 856 to 916
H4 field
918
1138
220
wire only
H4 field to ST-040 end
1138
1180
42
camera line at 1149, WP1 wire port 1158 to 1178
Longest wire span between guides is 260. The feed log was taken at 480.
SECTIONS AT THE LENS AXIS OF EACH HEAD, NEAR THE WIRE
Looking from ST-020 toward ST-040. Drawn at 4 times full size (1:2.5 on the A1 plot). Dimensions are true size in mm.
SECTION AT H1, x = 140
H1, lens front at 385
BD1
BD1 plate center y 53.7, z -82.0, x 2 to 302, turned 10° from square so it cannot reflect into H1
FN1
Dashed square is the guide envelope beyond the field.
SECTION AT H2, x = 424
H2, lens front at 385
BD1
BD1 plate center y 53.7, z 82.0, x 274 to 574, turned 10° from square so it cannot reflect into H2
FN1
Dashed square is the guide envelope beyond the field.
SECTION AT H3, x = 744
H3, lens front at 385
BD1
BD1 plate center y -53.7, z -82.0, x 588 to 888, turned 10° from square so it cannot reflect into H3
FN1
Dashed square is the guide envelope beyond the field.
SECTION AT H4, x = 1028
H4, lens front at 385
BD1
BD1 plate center y -103.2, z 32.5, x 878 to 1178, turned 10° from square so it cannot reflect into H4
FN1
Dashed square is the guide envelope beyond the field.
```

## ST-030\_arrangement.pdf

[Open the file](output/ST-030_arrangement.pdf) · PDF, 5.6 MB

2 drawn or scanned pages (5,718 KB).

## strip\_station\_design.xlsx

[Open the file](output/strip_station_design.xlsx) · Excel workbook, 674 KB

**Sheet: Summary**

| ST-030 enamel strip station, design working |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All numbers on this page are live. Change the yellow cells on the Inputs sheet (enamel build, pulse energy, feed speed and so on) and read the result here. |   |   |   |   |   |   |
| No. | Must | Result | Limit | Margin | Status | How it is met |
| M1 | Residue 5 % or less all round, greatest build: depth reached / enamel | 1.0731 | 1.045 | 0.0269 | MEETS | Four heads at 45°. Worst beam angle 49° against 55°. Figures are at the M6 energy |
| M2 | No remelt, loss 5 um or less: highest fluence (J/cm2) | 9.8086 | 10.0634 | 0.0253 | MEETS | Copper loss 0.6 um in 10 passes below the ceiling |
| M3 | Edge taper (mm) | 0.2048 | 0.25 | 0.1809 | MEETS | 0.19 mm spot |
| M3 | Edge against nominal (mm) | 0.3454 | 0.35 | 0.013 | MEETS | Encoder at mid-station. Straight sum |
| M3 | Edges on different sides (mm), usual and lead zones | 0.3892 | 0.4 | 0.0269 | MEETS | Straight sum |
| M3 | Same, about 10 zones a kit next to a lead run | 0.3872 | 0.4 | 0.0319 | MEETS, with trim | Root sum of squares. The straight sum is over 0.40 until the heads are trimmed along the wire on a first strip. Tightest Must |
| M4 | Rise in the enamel that stays (K) | 78.6267 | 100 | 0.2137 | MEETS | 36 J/mm delivered, none wasted off the side |
| M5 | Kit of 204 (s), worst of three back to back | 218.928 | 225 | 0.027 | MEETS | Two feed speeds. Every one of 2,448 head jobs finishes in the field |
| M5 | Head jobs that do not finish inside the field, three kits | 0 | 0 |   | MEETS | Wire does not wait for the laser, so one late job is a scrapped zone. If this is not 0 the kit time above does not count |
| M6 | Energy left at which M1 is just held | 0.883 | 0.9 | 0.0189 | MEETS | Passes are set at 90 % energy |
| M7 | Wire never stops: lowest feed (mm/s) | 160 | 100 | 0.6 | MEETS |   |
| M8 | Fits LY-0430: reach from wire axis with 120 clear (mm) | 623.951 | 687 | 0.0918 | MEETS | Guard face 10 mm inside the aisle limit |
| M9 | Class 1 with doors shut |   |   |   | PART: to measure | By guard, interlocks and ports. Cannot be proved on paper. See design note section 3 |
| M10 | Purchased equipment (USD) | 523000 | 540000 | 0.0315 | MEETS | Parts list |
| M11 | AEL-07 items only | 19 items | all |   | PART: ruling | All 19 are on the list. Four turning mirrors and the beam tubes are not, and are treated as made in house |
| No. | Should | Result | Wanted |   | Status | Why, and what it takes to get it back |
| S1 | Same wire speed all through | two: 415 and 160 | one |   | NOT MET | The leads are 236 mm apart with 31 mm zones. One speed means about 478 s a kit. Needs one laser per head, each about 1.3 times faster than an L500 in this use. Not on AEL-07 |
| S2 | Half rate with one laser out | none | half |   | NOT MET | Each laser does half the way round the wire. A third L500 in place with selector switches: about 111,000 more, 634,000 in all. A spare on the shelf (86,400, spares budget) cuts a 12-week stop to a laser change |
| S3 | Common with Line 1 | SH20 only | L200, SH20, F254 |   | PART | L200 gives about 370 s a kit at best, F254 about 265 s. Needs M5 relaxed to that |
| S4 | Kit in 176 s or less | 218.928 | 176 |   | NOT MET | Even four L500 (about 671,000) only reach about 195 s. Needs a second station or a faster laser |
|   | Main settings | Value | Unit |   |   |   |
|   | Enamel build used, flats / corner | 0.115 / 0.140 | mm |   |   |   |
|   | Spot at focus | 191.597 | um |   |   |   |
|   | Pulse energy, laser / wire | 1.55 / 1.37 | mJ |   |   |   |
|   | Pulse rate | 320 | kHz |   |   |   |
|   | Scan speed | 6.9 | m/s |   |   |   |
|   | Pulse pitch / line pitch | 21.6 / 80.4 | um |   |   |   |
|   | Passes (recipe file has 4) | 4 |   |   |   |   |
|   | Time per head, 18 mm / 31 mm zone | 0.434 / 0.701 | s |   |   |   |
|   | Least time to spare on any job | 0.0407 | s |   |   |   |
|   | Laser busy | 0.8673 |   |   |   |   |
|   | Time at lead speed, each run | 22.9563 | s |   |   |   |
|   | Laser setting may lie between | 1.52 and 1.59 | mJ |   |   |   |
|   | Copper: passes on bare metal at overlaps, at most | 8 |   |   |   |   |
|   | If passes here is not 4, the recipe file no longer matches and must be written again. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow = meant to be changed. Orange = my assumption, not given in any document. White = taken from the document named. |   |   |   |
| Input | Value | Unit | Source or note |
| Change these first |   |   |   |
| Enamel build on flats, greatest | 0.115 | mm | WD-20871 rev B note 2: 0.105 + 0.010 |
| Enamel build at corner, 45°, greatest | 0.14 | mm | WD-20871 rev B note 3: 0.120 + 0.020. Greatest of the 80 corner readings on sheet 2 is also 0.140 |
| Pulse energy, laser setting | 1.55 | mJ | pulse\_mj in the recipe. L500 can give 2 mJ |
| Energy left before glass is cleaned | 0.9 | of set | ES-4417 M6 |
| Pulse rate wanted | 320 | kHz | prf\_khz in the recipe. Falls by itself if energy x rate would pass the rated power |
| Scan speed at that pulse rate | 6.9 | m/s | speed\_m\_s in the recipe. Slowed with the pulse rate so pulse pitch stays the same |
| Line pitch | 0.0804 | mm | From the recipe |
| Number of passes, forced |   |   | Leave empty and the workbook uses the number it needs. The recipe file has 4 |
| Wire speed, 18 mm zones | 415 | mm/s | #FEED,S18 in the recipe |
| Wire speed, lead runs (31 mm zones) | 160 | mm/s | #FEED,S31 in the recipe. Keep at 180 or less: the wire shakes badly from 220 to 300 |
| Laser and beam path (AEL-07 issue 11) |   |   |   |
| L500 rated mean power | 500 | W | AEL-07 Lasers |
| L500 greatest pulse energy | 2 | mJ | AEL-07 Lasers |
| L500 lowest rate for full power | 250 | kHz | AEL-07 Lasers, note |
| L500 beam quality M2 | 3 |   | AEL-07 (max). Crater fit on the Trial fits sheet gives the same spot, so 3 is what the evaluation unit had |
| L500 beam at output, 1/e2 | 5 | mm | AEL-07 Lasers |
| Wavelength | 1.064 | um | AEL-07 Lasers |
| Pulse energy stability | 0.03 | +/- | AEL-07 Lasers |
| Expander | 1.4 | x | BE1.4 |
| Lens focal length | 330 | mm | F330 |
| Field along the wire | 220 | mm | F330 usable field |
| Beam angle at edge of field | 17 | deg | AEL-07 Lenses |
| Transmission, expander | 0.985 |   | AEL-07 Beam path |
| Transmission, BS2 | 0.97 |   | AEL-07 Beam path |
| Transmission, turning mirror and tube windows | 0.99 |   | ASSUMED. Not on AEL-07. One mirror per head |
| Transmission, scan mirrors | 0.97 |   | AEL-07 Beam path |
| Transmission, lens | 0.98 |   | AEL-07 Beam path |
| Transmission, cover glass | 0.985 |   | AEL-07 Beam path |
| Changeover time, BS2 | 0.012 | s | AEL-07 Beam path |
| Extra time for a jump that is not one line pitch | 0.0003 | s | ASSUMED. 11 jumps per zone between passes and bands |
| Wire and how it moves |   |   |   |
| Wire width, copper | 5 | mm | WD-20871 |
| Wire thickness, copper | 1.8 | mm | WD-20871 |
| Corner radius, copper | 0.6 | mm | WD-20871 |
| Sideways shift of the pattern, wide-face end | 0.137 | mm | Worst reading at 380 to 450 mm/s, side, height and twist combined at 45°. At 180 and below it is 0.110 |
| Sideways shift of the pattern, narrow-face end | 0.162 | mm | Same log |
| Set-up error of a head across the wire | 0.05 | mm | ASSUMED. HM1 is pinned |
| Twist, worst reading | 1.4 | deg | Feed log, 340 to 450 mm/s |
| Set-up error of head roll | 0.5 | deg | ASSUMED |
| Focus error allowed | 1.2 | mm | Flatness 0.6 + half of the 1.0 heat shift (other half set out at set-up) + wire height 0.1 |
| Surface depth either side of focus | 0.76 | mm | 45° view of the wire from mid wide face to corner |
| Pattern past mid wide face | 0.19 | mm | From the recipe. Must be at least shift + set-up error |
| Pattern past mid narrow face | 0.22 | mm | From the recipe. Same rule |
| Heads, feed and field |   |   |   |
| H1 lens axis, x | 140 | mm | Roll 45. Laser A |
| H2 lens axis, x | 424 | mm | Roll 135. Laser B |
| H3 lens axis, x | 744 | mm | Roll 315. Laser A |
| H4 lens axis, x | 1028 | mm | Roll 225. Laser B |
| Encoder contact point, x | 615 | mm | Between G2 and H3 |
| Encoder error | 0.0003 | of travel | AEL-07 EN1: +/- 0.03 % |
| Feed acceleration and braking | 3000 | mm/s2 | ES-4417 section 4 |
| Longest spell at another speed the buffer evens out | 60 | s | ES-4417 section 4 |
| Recipe correction, start position assumed for 18 mm zones | -76 | mm | Set between the usual start (-101) and the latest, so that all zones stay in limits |
| Recipe correction, wire speed assumed for 18 mm zones | 300 | mm/s | Between the two feed speeds, so that both stay in limits |
| Limits |   |   |   |
| Residue-safe beam angle | 55 | deg | PL-2603 sheet 3: 3.3 to 3.6 % at 55°, 9.7 % and up at 60° |

… (29 more rows in the original file)

**Sheet: Spot and pulse**

| Spot and pulse settings |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| Beam into the scan head | 7 | mm | 5 mm x 1.4. SH20 aperture is 20 |
| Spot at focus, 1/e2 | 191.597 | um | 4 M2 lambda f / (pi D) |
| Focus depth (Rayleigh range) | 9.0324 | mm | pi w² / (M2 lambda) |
| Spot area growth at worst focus error | 1.0471 | x | Focus error plus depth of the surface |
| Transmission, laser to wire | 0.8857 |   | Expander, switch, turning mirror, scan mirrors, lens, glass |
| Pulse energy at the wire | 1.3728 | mJ | Clean glass |
| Peak fluence at the wire | 9.5229 | J/cm2 | 2E / (pi w²), beam square to surface, at focus |
| Highest pulse, +3 % | 9.8086 | J/cm2 | Must stay under the bare copper ceiling |
| Bare copper ceiling | 10.0634 | J/cm2 | Trial fits |
| Copper check | MEETS |   | M2 |
| Pulse energy within laser limit? | MEETS |   |   |
| Pulse rate used | 320 | kHz | Held to rated power |
| Mean power at laser | 496 | W | BS2 carries up to 600 W |
| Mean power through head and lens, beam on | 439.298 | W | SH20 carries up to 750 W |
| Scan speed used | 6.9 | m/s | Pitch held |
| Scan mirror rate, with wire speed added | 22.1667 | rad/s | SH20 limit 30 |
| Pulse pitch | 21.5625 | um |   |
| Pulse pitch / spot | 0.1125 |   | At least 0.10 (black edge below) |
| Line pitch / spot | 0.4196 |   | At most 0.50 (stripes above) |
| Pitch check | MEETS |   |   |
| Edge taper from the spot | 0.1623 | mm | 0.83 um per um of spot, at worst focus |
| Why not a smaller spot: the surface seen at 45° is 1.5 mm deep, and more lines mean more turn-back time. |   |   |   |
| Why not a bigger one: at 1.2x the L500 would need more than its 2 mJ to reach the same fluence. |   |   |   |
| Trial settings are not carried over. The 0.28 to 0.48 mJ in PL-2603 were at the workpiece in a 0.103 mm spot. This design has 3.4 times the spot area. |   |   |   |

**Sheet: Removal**

| Enamel removal round the wire |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One head covers a quarter of the wire: half a wide face, a corner, half a narrow face. Angles are from the head axis, which sits at 45°. Energy at the M6 level. |   |   |   |   |   |   |   |   |   |
| Angle of surface from wide face (deg) | Enamel (mm) | Beam angle, nominal (deg) | Worst, with twist and set-up (deg) | Worst at edge of field (deg) | Fluence on surface (J/cm2) | Depth per pass (um) | Passes needed | Depth from passes used (um) | Depth / enamel |
| 0 | 0.115 | 45 | 46.9 | 49.2002 | 5.5111 | 30.8525 | 4 | 123.41 | 1.0731 |
| 5 | 0.1178 | 40 | 41.9 | 44.6194 | 6.0034 | 34.6134 | 4 | 138.453 | 1.1755 |
| 10 | 0.1206 | 35 | 36.9 | 40.1159 | 6.45 | 37.9341 | 4 | 151.736 | 1.2586 |
| 15 | 0.1233 | 30 | 31.9 | 35.7204 | 6.8475 | 40.818 | 4 | 163.272 | 1.3238 |
| 20 | 0.1261 | 25 | 26.9 | 31.4792 | 7.1929 | 43.2702 | 4 | 173.081 | 1.3724 |
| 25 | 0.1289 | 20 | 21.9 | 27.4648 | 7.4836 | 45.2962 | 3 | 181.185 | 1.4057 |
| 30 | 0.1317 | 15 | 16.9 | 23.7935 | 7.7173 | 46.901 | 3 | 187.604 | 1.4248 |
| 35 | 0.1344 | 10 | 11.9 | 20.6499 | 7.8923 | 48.0885 | 3 | 192.354 | 1.4307 |
| 40 | 0.1372 | 5 | 6.9 | 18.3086 | 8.0072 | 48.8621 | 3 | 195.448 | 1.4243 |
| 45 | 0.14 | 0 | 1.9 | 17.1027 | 8.0612 | 49.2237 | 3 | 196.895 | 1.4064 |
| 50 | 0.1372 | 5 | 6.9 | 18.3086 | 8.0072 | 48.8621 | 3 | 195.448 | 1.4243 |
| 55 | 0.1344 | 10 | 11.9 | 20.6499 | 7.8923 | 48.0885 | 3 | 192.354 | 1.4307 |
| 60 | 0.1317 | 15 | 16.9 | 23.7935 | 7.7173 | 46.901 | 3 | 187.604 | 1.4248 |
| 65 | 0.1289 | 20 | 21.9 | 27.4648 | 7.4836 | 45.2962 | 3 | 181.185 | 1.4057 |
| 70 | 0.1261 | 25 | 26.9 | 31.4792 | 7.1929 | 43.2702 | 4 | 173.081 | 1.3724 |
| 75 | 0.1233 | 30 | 31.9 | 35.7204 | 6.8475 | 40.818 | 4 | 163.272 | 1.3238 |
| 80 | 0.1206 | 35 | 36.9 | 40.1159 | 6.45 | 37.9341 | 4 | 151.736 | 1.2586 |
| 85 | 0.1178 | 40 | 41.9 | 44.6194 | 6.0034 | 34.6134 | 4 | 138.453 | 1.1755 |
| 90 | 0.115 | 45 | 46.9 | 49.2002 | 5.5111 | 30.8525 | 4 | 123.41 | 1.0731 |
| Passes needed, worst place |   |   | 4 | Includes 4.5 % for uneven depth across lines |   |   |   |   |   |
| Passes used |   |   | 4 | Recipe file has 4 |   |   |   |   |   |
| Lowest depth / enamel |   |   | 1.0731 | Must be at least 1 + uneven depth |   |   |   |   |   |
| M1 removal check |   |   | MEETS |   |   |   |   |   |   |
| Energy left at which M1 is just held |   |   | 0.883 | On flats, which are the worst place |   |   |   |   |   |
| Worst beam angle anywhere |   |   | 49.2002 | Limit 55 |   |   |   |   |   |
| Beam angle check |   |   | MEETS | Past 55° more passes do not help |   |   |   |   |   |
| Pattern overlap check |   |   | MEETS | Pattern runs past mid-face by more than the wire can shift |   |   |   |   |   |
| Most passes on bare copper |   |   | 8 | Where two heads overlap. Tested to 10 |   |   |   |   |   |
| Line-by-line check done outside this workbook (every recipe line, both heads at the overlaps, worst shift, twist and focus together): lowest depth / enamel 1.05 at 90 % energy, 1.21 at full energy, 1.00 at 87 %. |   |   |   |   |   |   |   |   |   |

**Sheet: Time per head**

| Time per head and heat |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| Pattern width across the beam | 2.8142 | mm | Mid wide face to mid narrow face at 45°, plus overlap |
| Lines, passes 1 and 3 | 36 |   |   |
| Lines, passes 2 and 4 | 35 |   | Half a pitch across |
| Lines fired per zone per head | 142 |   | Rows per head and zone type in the recipe |
| Turn-back time per line | 0.0004 | s | AEL-07 table at scan speed plus wire speed |
| Time per head, 18 mm zone | 0.4339 | s | Lines x (line time + turn-back) + jumps |
| of which beam on | 0.3704 | s |   |
| Time per head, 31 mm zone | 0.7014 | s | Lines x (line time + turn-back) + jumps |
| of which beam on | 0.638 | s |   |
| Time an 18 mm zone is wholly in the field | 0.4867 | s |   |
| Time a 31 mm zone is wholly in the field | 1.1812 | s |   |
| Energy delivered, all heads | 36.1625 | J/mm | At the wire, at the full set energy. The pattern stays on the wire, so nothing runs off the side |
| Temperature rise 2 mm from the edge | 78.6267 | K | Trial fits, sheet 7. A zone passes all four heads in 2.1 s or more; the trials took about 2 s |
| M4 check | MEETS |   |   |
| Fastest feed the 18 mm window allows | 465.547 | mm/s | One head alone |
| Fastest feed two heads on one laser allow, U-A run | 439.562 | mm/s | 392 mm between zones |
| Fastest feed two heads on one laser allow, lead run | 165.397 | mm/s | 236 mm between zones |

**Sheet: Zones**

| Every zone in three kits back to back |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Positions are feed distance in mm. A zone is the trailing strip of one conductor plus the leading strip of the next. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone | Seq | Kit | Piece | Length (mm) | Trailing strip | Next leading strip | Zone length | Cut at | Zone center | Center at H1 | Center at H3 | Center at H2 | Center at H4 | Lead run no. | Lead runs ended |
| 1 | 1 | 1 | U-A-01 | 392 | 9 | 9 | 18 | 392 | 392 | 532 | 1136 | 816 | 1420 | 0 | 0 |
| 2 | 2 | 1 | U-A-02 | 392 | 9 | 9 | 18 | 784 | 784 | 924 | 1528 | 1208 | 1812 | 0 | 0 |
| 3 | 3 | 1 | U-A-03 | 392 | 9 | 9 | 18 | 1176 | 1176 | 1316 | 1920 | 1600 | 2204 | 0 | 0 |
| 4 | 4 | 1 | U-A-04 | 392 | 9 | 9 | 18 | 1568 | 1568 | 1708 | 2312 | 1992 | 2596 | 0 | 0 |
| 5 | 5 | 1 | U-A-05 | 392 | 9 | 9 | 18 | 1960 | 1960 | 2100 | 2704 | 2384 | 2988 | 0 | 0 |
| 6 | 6 | 1 | U-A-06 | 392 | 9 | 9 | 18 | 2352 | 2352 | 2492 | 3096 | 2776 | 3380 | 0 | 0 |
| 7 | 7 | 1 | U-A-07 | 392 | 9 | 9 | 18 | 2744 | 2744 | 2884 | 3488 | 3168 | 3772 | 0 | 0 |
| 8 | 8 | 1 | U-A-08 | 392 | 9 | 9 | 18 | 3136 | 3136 | 3276 | 3880 | 3560 | 4164 | 0 | 0 |
| 9 | 9 | 1 | U-A-09 | 392 | 9 | 9 | 18 | 3528 | 3528 | 3668 | 4272 | 3952 | 4556 | 0 | 0 |
| 10 | 10 | 1 | U-A-10 | 392 | 9 | 9 | 18 | 3920 | 3920 | 4060 | 4664 | 4344 | 4948 | 0 | 0 |
| 11 | 11 | 1 | U-A-11 | 392 | 9 | 9 | 18 | 4312 | 4312 | 4452 | 5056 | 4736 | 5340 | 0 | 0 |
| 12 | 12 | 1 | U-A-12 | 392 | 9 | 9 | 18 | 4704 | 4704 | 4844 | 5448 | 5128 | 5732 | 0 | 0 |
| 13 | 13 | 1 | U-A-13 | 392 | 9 | 9 | 18 | 5096 | 5096 | 5236 | 5840 | 5520 | 6124 | 0 | 0 |
| 14 | 14 | 1 | U-A-14 | 392 | 9 | 9 | 18 | 5488 | 5488 | 5628 | 6232 | 5912 | 6516 | 0 | 0 |
| 15 | 15 | 1 | U-A-15 | 392 | 9 | 9 | 18 | 5880 | 5880 | 6020 | 6624 | 6304 | 6908 | 0 | 0 |
| 16 | 16 | 1 | U-A-16 | 392 | 9 | 9 | 18 | 6272 | 6272 | 6412 | 7016 | 6696 | 7300 | 0 | 0 |
| 17 | 17 | 1 | U-A-17 | 392 | 9 | 9 | 18 | 6664 | 6664 | 6804 | 7408 | 7088 | 7692 | 0 | 0 |
| 18 | 18 | 1 | U-A-18 | 392 | 9 | 9 | 18 | 7056 | 7056 | 7196 | 7800 | 7480 | 8084 | 0 | 0 |
| 19 | 19 | 1 | U-A-19 | 392 | 9 | 9 | 18 | 7448 | 7448 | 7588 | 8192 | 7872 | 8476 | 0 | 0 |
| 20 | 20 | 1 | U-A-20 | 392 | 9 | 9 | 18 | 7840 | 7840 | 7980 | 8584 | 8264 | 8868 | 0 | 0 |
| 21 | 21 | 1 | U-A-21 | 392 | 9 | 9 | 18 | 8232 | 8232 | 8372 | 8976 | 8656 | 9260 | 0 | 0 |
| 22 | 22 | 1 | U-A-22 | 392 | 9 | 9 | 18 | 8624 | 8624 | 8764 | 9368 | 9048 | 9652 | 0 | 0 |
| 23 | 23 | 1 | U-A-23 | 392 | 9 | 9 | 18 | 9016 | 9016 | 9156 | 9760 | 9440 | 10044 | 0 | 0 |
| 24 | 24 | 1 | U-A-24 | 392 | 9 | 9 | 18 | 9408 | 9408 | 9548 | 10152 | 9832 | 10436 | 0 | 0 |
| 25 | 25 | 1 | U-A-25 | 392 | 9 | 9 | 18 | 9800 | 9800 | 9940 | 10544 | 10224 | 10828 | 0 | 0 |
| 26 | 26 | 1 | U-A-26 | 392 | 9 | 9 | 18 | 10192 | 10192 | 10332 | 10936 | 10616 | 11220 | 0 | 0 |
| 27 | 27 | 1 | U-A-27 | 392 | 9 | 9 | 18 | 10584 | 10584 | 10724 | 11328 | 11008 | 11612 | 0 | 0 |
| 28 | 28 | 1 | U-A-28 | 392 | 9 | 9 | 18 | 10976 | 10976 | 11116 | 11720 | 11400 | 12004 | 0 | 0 |
| 29 | 29 | 1 | U-A-29 | 392 | 9 | 9 | 18 | 11368 | 11368 | 11508 | 12112 | 11792 | 12396 | 0 | 0 |
| 30 | 30 | 1 | U-A-30 | 392 | 9 | 9 | 18 | 11760 | 11760 | 11900 | 12504 | 12184 | 12788 | 0 | 0 |
| 31 | 31 | 1 | U-A-31 | 392 | 9 | 9 | 18 | 12152 | 12152 | 12292 | 12896 | 12576 | 13180 | 0 | 0 |
| 32 | 32 | 1 | U-A-32 | 392 | 9 | 9 | 18 | 12544 | 12544 | 12684 | 13288 | 12968 | 13572 | 0 | 0 |
| 33 | 33 | 1 | U-A-33 | 392 | 9 | 9 | 18 | 12936 | 12936 | 13076 | 13680 | 13360 | 13964 | 0 | 0 |
| 34 | 34 | 1 | U-A-34 | 392 | 9 | 9 | 18 | 13328 | 13328 | 13468 | 14072 | 13752 | 14356 | 0 | 0 |
| 35 | 35 | 1 | U-A-35 | 392 | 9 | 9 | 18 | 13720 | 13720 | 13860 | 14464 | 14144 | 14748 | 0 | 0 |
| 36 | 36 | 1 | U-A-36 | 392 | 9 | 9 | 18 | 14112 | 14112 | 14252 | 14856 | 14536 | 15140 | 0 | 0 |
| 37 | 37 | 1 | U-A-37 | 392 | 9 | 9 | 18 | 14504 | 14504 | 14644 | 15248 | 14928 | 15532 | 0 | 0 |
| 38 | 38 | 1 | U-A-38 | 392 | 9 | 9 | 18 | 14896 | 14896 | 15036 | 15640 | 15320 | 15924 | 0 | 0 |
| 39 | 39 | 1 | U-A-39 | 392 | 9 | 9 | 18 | 15288 | 15288 | 15428 | 16032 | 15712 | 16316 | 0 | 0 |
| 40 | 40 | 1 | U-A-40 | 392 | 9 | 9 | 18 | 15680 | 15680 | 15820 | 16424 | 16104 | 16708 | 0 | 0 |
| 41 | 41 | 1 | U-A-41 | 392 | 9 | 9 | 18 | 16072 | 16072 | 16212 | 16816 | 16496 | 17100 | 0 | 0 |
| 42 | 42 | 1 | U-A-42 | 392 | 9 | 9 | 18 | 16464 | 16464 | 16604 | 17208 | 16888 | 17492 | 0 | 0 |
| 43 | 43 | 1 | U-A-43 | 392 | 9 | 9 | 18 | 16856 | 16856 | 16996 | 17600 | 17280 | 17884 | 0 | 0 |
| 44 | 44 | 1 | U-A-44 | 392 | 9 | 9 | 18 | 17248 | 17248 | 17388 | 17992 | 17672 | 18276 | 0 | 0 |
| 45 | 45 | 1 | U-A-45 | 392 | 9 | 9 | 18 | 17640 | 17640 | 17780 | 18384 | 18064 | 18668 | 0 | 0 |
| 46 | 46 | 1 | U-B-01 | 408 | 9 | 9 | 18 | 18048 | 18048 | 18188 | 18792 | 18472 | 19076 | 0 | 0 |
| 47 | 47 | 1 | U-B-02 | 408 | 9 | 9 | 18 | 18456 | 18456 | 18596 | 19200 | 18880 | 19484 | 0 | 0 |
| 48 | 48 | 1 | U-B-03 | 408 | 9 | 9 | 18 | 18864 | 18864 | 19004 | 19608 | 19288 | 19892 | 0 | 0 |
| 49 | 49 | 1 | U-B-04 | 408 | 9 | 9 | 18 | 19272 | 19272 | 19412 | 20016 | 19696 | 20300 | 0 | 0 |
| 50 | 50 | 1 | U-B-05 | 408 | 9 | 9 | 18 | 19680 | 19680 | 19820 | 20424 | 20104 | 20708 | 0 | 0 |
| 51 | 51 | 1 | U-B-06 | 408 | 9 | 9 | 18 | 20088 | 20088 | 20228 | 20832 | 20512 | 21116 | 0 | 0 |
| 52 | 52 | 1 | U-B-07 | 408 | 9 | 9 | 18 | 20496 | 20496 | 20636 | 21240 | 20920 | 21524 | 0 | 0 |
| 53 | 53 | 1 | U-B-08 | 408 | 9 | 9 | 18 | 20904 | 20904 | 21044 | 21648 | 21328 | 21932 | 0 | 0 |
| 54 | 54 | 1 | U-B-09 | 408 | 9 | 9 | 18 | 21312 | 21312 | 21452 | 22056 | 21736 | 22340 | 0 | 0 |
| 55 | 55 | 1 | U-B-10 | 408 | 9 | 9 | 18 | 21720 | 21720 | 21860 | 22464 | 22144 | 22748 | 0 | 0 |
| 56 | 56 | 1 | U-B-11 | 408 | 9 | 9 | 18 | 22128 | 22128 | 22268 | 22872 | 22552 | 23156 | 0 | 0 |
| 57 | 57 | 1 | U-B-12 | 408 | 9 | 9 | 18 | 22536 | 22536 | 22676 | 23280 | 22960 | 23564 | 0 | 0 |

… (555 more rows in the original file)

**Sheet: Feed**

| Feed speed against wire position |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The wire slows before the first 31 mm zone of a lead run reaches the field of H1 and speeds up once the last one has left the field of H4. |   |   |   |   |   |   |   |   |
| Lead run | First zone center | Last zone center | Slow from (feed mm) | Slow to (feed mm) | Ramp distance (mm) | 24.4375 |   |   |
| 1 | 23766.5 | 26362.5 | 23812 | 27485 | Ramp time (s) | 0.085 |   |   |
| 2 | 76278.5 | 78874.5 | 76324 | 79997 | Time at lead speed, each run (s) | 22.9563 |   |   |
| 3 | 102870 | 105466 | 102916 | 106589 | Buffer check | MEETS |   |   |
| 4 | 155382 | 157978 | 155428 | 159101 | Feed within 100 to 500 mm/s | MEETS |   |   |
| 5 | 181974 | 184570 | 182020 | 185693 | Clear of the shaking band 200 to 320 | MEETS |   |   |
| 6 | 234486 | 237082 | 234532 | 238205 |   |   |   |   |
|   |   |   |   |   | Kit time, counted at the ST-040 guide (x = 1180) |   |   |   |
| Break point | Feed (mm) | Time (s) |   |   | Kit | Start (s) | End (s) | Kit time (s) |
| start | -2000 | -4.8193 |   |   | 1 | 2.8434 | 221.771 | 218.928 |
| run 1 slow down | 23787.6 | 57.3194 |   |   | 2 | 221.771 | 440.699 | 218.928 |
| run 1 at lead speed | 23812 | 57.4044 |   |   | 3 | 440.699 | 659.627 | 218.928 |
| run 1 speed up | 27485 | 80.3607 |   |   | Worst kit |   |   | 218.928 |
| run 1 at full speed | 27509.4 | 80.4457 |   |   |   |   |   |   |
| run 2 slow down | 76299.6 | 198.012 |   |   |   |   |   |   |
| run 2 at lead speed | 76324 | 198.097 |   |   |   |   |   |   |
| run 2 speed up | 79997 | 221.054 |   |   |   |   |   |   |
| run 2 at full speed | 80021.4 | 221.138 |   |   |   |   |   |   |
| run 3 slow down | 102892 | 276.247 |   |   |   |   |   |   |
| run 3 at lead speed | 102916 | 276.332 |   |   |   |   |   |   |
| run 3 speed up | 106589 | 299.288 |   |   |   |   |   |   |
| run 3 at full speed | 106613 | 299.373 |   |   |   |   |   |   |
| run 4 slow down | 155404 | 416.94 |   |   |   |   |   |   |
| run 4 at lead speed | 155428 | 417.025 |   |   |   |   |   |   |
| run 4 speed up | 159101 | 439.981 |   |   |   |   |   |   |
| run 4 at full speed | 159125 | 440.066 |   |   |   |   |   |   |
| run 5 slow down | 181996 | 495.175 |   |   |   |   |   |   |
| run 5 at lead speed | 182020 | 495.26 |   |   |   |   |   |   |
| run 5 speed up | 185693 | 518.216 |   |   |   |   |   |   |
| run 5 at full speed | 185717 | 518.301 |   |   |   |   |   |   |
| run 6 slow down | 234508 | 635.868 |   |   |   |   |   |   |
| run 6 at lead speed | 234532 | 635.953 |   |   |   |   |   |   |
| run 6 speed up | 238205 | 658.909 |   |   |   |   |   |   |
| run 6 at full speed | 238229 | 658.994 |   |   |   |   |   |   |
| end | 242312 | 668.832 |   |   |   |   |   |   |

**Sheet: Laser A**

| Laser A: every job in three kits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 and H3 share this laser through BS2-A. Each job starts when the zone is wholly in the field and the laser is free, and must end before the zone starts to leave. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Feed at center (mm) | Head | Zone | Zone length | Half window (mm) | Opens (s) | Closes (s) | Starts (s) | Ends (s) | To spare (s) | Zone in field at start (mm) |   |   | Least time to spare (s) | 0.0407 |
| 1 | 532 | H1 | 1 | 18 | 101 | 1.0386 | 1.5253 | 1.0386 | 1.4725 | 0.0528 | -101 | 1 | 1 | Jobs that do not finish | 0 |
| 2 | 924 | H1 | 2 | 18 | 101 | 1.9831 | 2.4699 | 1.9831 | 2.417 | 0.0528 | -101 | 1 | 1 | Laser busy | 0.8673 |
| 3 | 1136 | H3 | 1 | 18 | 101 | 2.494 | 2.9807 | 2.494 | 2.9279 | 0.0528 | -101 | 1 | 1 | Latest start, 18 mm zone (mm in field) | 2.1495 |
| 4 | 1316 | H1 | 3 | 18 | 101 | 2.9277 | 3.4145 | 2.9399 | 3.3738 | 0.0407 | -95.9522 | 1 | 1 | Latest start, 31 mm zone (mm in field) | -60.1563 |
| 5 | 1528 | H3 | 2 | 18 | 101 | 3.4386 | 3.9253 | 3.4386 | 3.8725 | 0.0528 | -101 | 1 | 1 | Middle start, 18 mm zone (mm in field) | -101 |
| 6 | 1708 | H1 | 4 | 18 | 101 | 3.8723 | 4.359 | 3.8845 | 4.3184 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 7 | 1920 | H3 | 3 | 18 | 101 | 4.3831 | 4.8699 | 4.3831 | 4.817 | 0.0528 | -101 | 1 | 1 |   |   |
| 8 | 2100 | H1 | 5 | 18 | 101 | 4.8169 | 5.3036 | 4.829 | 5.2629 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 9 | 2312 | H3 | 4 | 18 | 101 | 5.3277 | 5.8145 | 5.3277 | 5.7616 | 0.0528 | -101 | 1 | 1 |   |   |
| 10 | 2492 | H1 | 6 | 18 | 101 | 5.7614 | 6.2482 | 5.7736 | 6.2075 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 11 | 2704 | H3 | 5 | 18 | 101 | 6.2723 | 6.759 | 6.2723 | 6.7062 | 0.0528 | -101 | 1 | 1 |   |   |
| 12 | 2884 | H1 | 7 | 18 | 101 | 6.706 | 7.1928 | 6.7182 | 7.1521 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 13 | 3096 | H3 | 6 | 18 | 101 | 7.2169 | 7.7036 | 7.2169 | 7.6508 | 0.0528 | -101 | 1 | 1 |   |   |
| 14 | 3276 | H1 | 8 | 18 | 101 | 7.6506 | 8.1373 | 7.6628 | 8.0967 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 15 | 3488 | H3 | 7 | 18 | 101 | 8.1614 | 8.6482 | 8.1614 | 8.5953 | 0.0528 | -101 | 1 | 1 |   |   |
| 16 | 3668 | H1 | 9 | 18 | 101 | 8.5952 | 9.0819 | 8.6073 | 9.0412 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 17 | 3880 | H3 | 8 | 18 | 101 | 9.106 | 9.5928 | 9.106 | 9.5399 | 0.0528 | -101 | 1 | 1 |   |   |
| 18 | 4060 | H1 | 10 | 18 | 101 | 9.5398 | 10.0265 | 9.5519 | 9.9858 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 19 | 4272 | H3 | 9 | 18 | 101 | 10.0506 | 10.5373 | 10.0506 | 10.4845 | 0.0528 | -101 | 1 | 1 |   |   |
| 20 | 4452 | H1 | 11 | 18 | 101 | 10.4843 | 10.9711 | 10.4965 | 10.9304 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 21 | 4664 | H3 | 10 | 18 | 101 | 10.9952 | 11.4819 | 10.9952 | 11.4291 | 0.0528 | -101 | 1 | 1 |   |   |
| 22 | 4844 | H1 | 12 | 18 | 101 | 11.4289 | 11.9157 | 11.4411 | 11.875 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 23 | 5056 | H3 | 11 | 18 | 101 | 11.9398 | 12.4265 | 11.9398 | 12.3737 | 0.0528 | -101 | 1 | 1 |   |   |
| 24 | 5236 | H1 | 13 | 18 | 101 | 12.3735 | 12.8602 | 12.3857 | 12.8196 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 25 | 5448 | H3 | 12 | 18 | 101 | 12.8843 | 13.3711 | 12.8843 | 13.3182 | 0.0528 | -101 | 1 | 1 |   |   |
| 26 | 5628 | H1 | 14 | 18 | 101 | 13.3181 | 13.8048 | 13.3302 | 13.7641 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 27 | 5840 | H3 | 13 | 18 | 101 | 13.8289 | 14.3157 | 13.8289 | 14.2628 | 0.0528 | -101 | 1 | 1 |   |   |
| 28 | 6020 | H1 | 15 | 18 | 101 | 14.2627 | 14.7494 | 14.2748 | 14.7087 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 29 | 6232 | H3 | 14 | 18 | 101 | 14.7735 | 15.2602 | 14.7735 | 15.2074 | 0.0528 | -101 | 1 | 1 |   |   |
| 30 | 6412 | H1 | 16 | 18 | 101 | 15.2072 | 15.694 | 15.2194 | 15.6533 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 31 | 6624 | H3 | 15 | 18 | 101 | 15.7181 | 16.2048 | 15.7181 | 16.152 | 0.0528 | -101 | 1 | 1 |   |   |
| 32 | 6804 | H1 | 17 | 18 | 101 | 16.1518 | 16.6386 | 16.164 | 16.5979 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 33 | 7016 | H3 | 16 | 18 | 101 | 16.6627 | 17.1494 | 16.6627 | 17.0965 | 0.0528 | -101 | 1 | 1 |   |   |
| 34 | 7196 | H1 | 18 | 18 | 101 | 17.0964 | 17.5831 | 17.1085 | 17.5424 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 35 | 7408 | H3 | 17 | 18 | 101 | 17.6072 | 18.094 | 17.6072 | 18.0411 | 0.0528 | -101 | 1 | 1 |   |   |
| 36 | 7588 | H1 | 19 | 18 | 101 | 18.041 | 18.5277 | 18.0531 | 18.487 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 37 | 7800 | H3 | 18 | 18 | 101 | 18.5518 | 19.0386 | 18.5518 | 18.9857 | 0.0528 | -101 | 1 | 1 |   |   |
| 38 | 7980 | H1 | 20 | 18 | 101 | 18.9855 | 19.4723 | 18.9977 | 19.4316 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 39 | 8192 | H3 | 19 | 18 | 101 | 19.4964 | 19.9831 | 19.4964 | 19.9303 | 0.0528 | -101 | 1 | 1 |   |   |
| 40 | 8372 | H1 | 21 | 18 | 101 | 19.9301 | 20.4169 | 19.9423 | 20.3762 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 41 | 8584 | H3 | 20 | 18 | 101 | 20.441 | 20.9277 | 20.441 | 20.8749 | 0.0528 | -101 | 1 | 1 |   |   |
| 42 | 8764 | H1 | 22 | 18 | 101 | 20.8747 | 21.3614 | 20.8869 | 21.3208 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 43 | 8976 | H3 | 21 | 18 | 101 | 21.3855 | 21.8723 | 21.3855 | 21.8194 | 0.0528 | -101 | 1 | 1 |   |   |
| 44 | 9156 | H1 | 23 | 18 | 101 | 21.8193 | 22.306 | 21.8314 | 22.2653 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 45 | 9368 | H3 | 22 | 18 | 101 | 22.3301 | 22.8169 | 22.3301 | 22.764 | 0.0528 | -101 | 1 | 1 |   |   |
| 46 | 9548 | H1 | 24 | 18 | 101 | 22.7639 | 23.2506 | 22.776 | 23.2099 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 47 | 9760 | H3 | 23 | 18 | 101 | 23.2747 | 23.7614 | 23.2747 | 23.7086 | 0.0528 | -101 | 1 | 1 |   |   |
| 48 | 9940 | H1 | 25 | 18 | 101 | 23.7084 | 24.1952 | 23.7206 | 24.1545 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 49 | 10152 | H3 | 24 | 18 | 101 | 24.2193 | 24.706 | 24.2193 | 24.6532 | 0.0528 | -101 | 1 | 1 |   |   |
| 50 | 10332 | H1 | 26 | 18 | 101 | 24.653 | 25.1398 | 24.6652 | 25.0991 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 51 | 10544 | H3 | 25 | 18 | 101 | 25.1639 | 25.6506 | 25.1639 | 25.5978 | 0.0528 | -101 | 1 | 1 |   |   |
| 52 | 10724 | H1 | 27 | 18 | 101 | 25.5976 | 26.0843 | 25.6098 | 26.0437 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 53 | 10936 | H3 | 26 | 18 | 101 | 26.1084 | 26.5952 | 26.1084 | 26.5423 | 0.0528 | -101 | 1 | 1 |   |   |
| 54 | 11116 | H1 | 28 | 18 | 101 | 26.5422 | 27.0289 | 26.5543 | 26.9882 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 55 | 11328 | H3 | 27 | 18 | 101 | 27.053 | 27.5398 | 27.053 | 27.4869 | 0.0528 | -101 | 1 | 1 |   |   |
| 56 | 11508 | H1 | 29 | 18 | 101 | 27.4867 | 27.9735 | 27.4989 | 27.9328 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 57 | 11720 | H3 | 28 | 18 | 101 | 27.9976 | 28.4843 | 27.9976 | 28.4315 | 0.0528 | -101 | 1 | 1 |   |   |

… (1,167 more rows in the original file)

**Sheet: Laser B**

| Laser B: every job in three kits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H2 and H4 share this laser through BS2-B. Each job starts when the zone is wholly in the field and the laser is free, and must end before the zone starts to leave. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Feed at center (mm) | Head | Zone | Zone length | Half window (mm) | Opens (s) | Closes (s) | Starts (s) | Ends (s) | To spare (s) | Zone in field at start (mm) |   |   | Least time to spare (s) | 0.0407 |
| 1 | 816 | H2 | 1 | 18 | 101 | 1.7229 | 2.2096 | 1.7229 | 2.1568 | 0.0528 | -101 | 1 | 1 | Jobs that do not finish | 0 |
| 2 | 1208 | H2 | 2 | 18 | 101 | 2.6675 | 3.1542 | 2.6675 | 3.1014 | 0.0528 | -101 | 1 | 1 | Laser busy | 0.8673 |
| 3 | 1420 | H4 | 1 | 18 | 101 | 3.1783 | 3.6651 | 3.1783 | 3.6122 | 0.0528 | -101 | 1 | 1 | Latest start, 18 mm zone (mm in field) | 7.8868 |
| 4 | 1600 | H2 | 3 | 18 | 101 | 3.612 | 4.0988 | 3.6242 | 4.0581 | 0.0407 | -95.9522 | 1 | 1 | Latest start, 31 mm zone (mm in field) | -60.1563 |
| 5 | 1812 | H4 | 2 | 18 | 101 | 4.1229 | 4.6096 | 4.1229 | 4.5568 | 0.0528 | -101 | 1 | 1 | Middle start, 18 mm zone (mm in field) | -101 |
| 6 | 1992 | H2 | 4 | 18 | 101 | 4.5566 | 5.0434 | 4.5688 | 5.0027 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 7 | 2204 | H4 | 3 | 18 | 101 | 5.0675 | 5.5542 | 5.0675 | 5.5014 | 0.0528 | -101 | 1 | 1 |   |   |
| 8 | 2384 | H2 | 5 | 18 | 101 | 5.5012 | 5.988 | 5.5134 | 5.9473 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 9 | 2596 | H4 | 4 | 18 | 101 | 6.012 | 6.4988 | 6.012 | 6.4459 | 0.0528 | -101 | 1 | 1 |   |   |
| 10 | 2776 | H2 | 6 | 18 | 101 | 6.4458 | 6.9325 | 6.4579 | 6.8918 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 11 | 2988 | H4 | 5 | 18 | 101 | 6.9566 | 7.4434 | 6.9566 | 7.3905 | 0.0528 | -101 | 1 | 1 |   |   |
| 12 | 3168 | H2 | 7 | 18 | 101 | 7.3904 | 7.8771 | 7.4025 | 7.8364 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 13 | 3380 | H4 | 6 | 18 | 101 | 7.9012 | 8.388 | 7.9012 | 8.3351 | 0.0528 | -101 | 1 | 1 |   |   |
| 14 | 3560 | H2 | 8 | 18 | 101 | 8.3349 | 8.8217 | 8.3471 | 8.781 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 15 | 3772 | H4 | 7 | 18 | 101 | 8.8458 | 9.3325 | 8.8458 | 9.2797 | 0.0528 | -101 | 1 | 1 |   |   |
| 16 | 3952 | H2 | 9 | 18 | 101 | 9.2795 | 9.7663 | 9.2917 | 9.7256 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 17 | 4164 | H4 | 8 | 18 | 101 | 9.7904 | 10.2771 | 9.7904 | 10.2243 | 0.0528 | -101 | 1 | 1 |   |   |
| 18 | 4344 | H2 | 10 | 18 | 101 | 10.2241 | 10.7108 | 10.2363 | 10.6702 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 19 | 4556 | H4 | 9 | 18 | 101 | 10.7349 | 11.2217 | 10.7349 | 11.1688 | 0.0528 | -101 | 1 | 1 |   |   |
| 20 | 4736 | H2 | 11 | 18 | 101 | 11.1687 | 11.6554 | 11.1808 | 11.6147 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 21 | 4948 | H4 | 10 | 18 | 101 | 11.6795 | 12.1663 | 11.6795 | 12.1134 | 0.0528 | -101 | 1 | 1 |   |   |
| 22 | 5128 | H2 | 12 | 18 | 101 | 12.1133 | 12.6 | 12.1254 | 12.5593 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 23 | 5340 | H4 | 11 | 18 | 101 | 12.6241 | 13.1108 | 12.6241 | 13.058 | 0.0528 | -101 | 1 | 1 |   |   |
| 24 | 5520 | H2 | 13 | 18 | 101 | 13.0578 | 13.5446 | 13.07 | 13.5039 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 25 | 5732 | H4 | 12 | 18 | 101 | 13.5687 | 14.0554 | 13.5687 | 14.0026 | 0.0528 | -101 | 1 | 1 |   |   |
| 26 | 5912 | H2 | 14 | 18 | 101 | 14.0024 | 14.4892 | 14.0146 | 14.4485 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 27 | 6124 | H4 | 13 | 18 | 101 | 14.5133 | 15 | 14.5133 | 14.9472 | 0.0528 | -101 | 1 | 1 |   |   |
| 28 | 6304 | H2 | 15 | 18 | 101 | 14.947 | 15.4337 | 14.9592 | 15.393 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 29 | 6516 | H4 | 14 | 18 | 101 | 15.4578 | 15.9446 | 15.4578 | 15.8917 | 0.0528 | -101 | 1 | 1 |   |   |
| 30 | 6696 | H2 | 16 | 18 | 101 | 15.8916 | 16.3783 | 15.9037 | 16.3376 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 31 | 6908 | H4 | 15 | 18 | 101 | 16.4024 | 16.8892 | 16.4024 | 16.8363 | 0.0528 | -101 | 1 | 1 |   |   |
| 32 | 7088 | H2 | 17 | 18 | 101 | 16.8361 | 17.3229 | 16.8483 | 17.2822 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 33 | 7300 | H4 | 16 | 18 | 101 | 17.347 | 17.8337 | 17.347 | 17.7809 | 0.0528 | -101 | 1 | 1 |   |   |
| 34 | 7480 | H2 | 18 | 18 | 101 | 17.7807 | 18.2675 | 17.7929 | 18.2268 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 35 | 7692 | H4 | 17 | 18 | 101 | 18.2916 | 18.7783 | 18.2916 | 18.7255 | 0.0528 | -101 | 1 | 1 |   |   |
| 36 | 7872 | H2 | 19 | 18 | 101 | 18.7253 | 19.212 | 18.7375 | 19.1714 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 37 | 8084 | H4 | 18 | 18 | 101 | 19.2361 | 19.7229 | 19.2361 | 19.67 | 0.0528 | -101 | 1 | 1 |   |   |
| 38 | 8264 | H2 | 20 | 18 | 101 | 19.6699 | 20.1566 | 19.682 | 20.1159 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 39 | 8476 | H4 | 19 | 18 | 101 | 20.1807 | 20.6675 | 20.1807 | 20.6146 | 0.0528 | -101 | 1 | 1 |   |   |
| 40 | 8656 | H2 | 21 | 18 | 101 | 20.6145 | 21.1012 | 20.6266 | 21.0605 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 41 | 8868 | H4 | 20 | 18 | 101 | 21.1253 | 21.612 | 21.1253 | 21.5592 | 0.0528 | -101 | 1 | 1 |   |   |
| 42 | 9048 | H2 | 22 | 18 | 101 | 21.559 | 22.0458 | 21.5712 | 22.0051 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 43 | 9260 | H4 | 21 | 18 | 101 | 22.0699 | 22.5566 | 22.0699 | 22.5038 | 0.0528 | -101 | 1 | 1 |   |   |
| 44 | 9440 | H2 | 23 | 18 | 101 | 22.5036 | 22.9904 | 22.5158 | 22.9497 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 45 | 9652 | H4 | 22 | 18 | 101 | 23.0145 | 23.5012 | 23.0145 | 23.4484 | 0.0528 | -101 | 1 | 1 |   |   |
| 46 | 9832 | H2 | 24 | 18 | 101 | 23.4482 | 23.9349 | 23.4604 | 23.8943 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 47 | 10044 | H4 | 23 | 18 | 101 | 23.959 | 24.4458 | 23.959 | 24.3929 | 0.0528 | -101 | 1 | 1 |   |   |
| 48 | 10224 | H2 | 25 | 18 | 101 | 24.3928 | 24.8795 | 24.4049 | 24.8388 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 49 | 10436 | H4 | 24 | 18 | 101 | 24.9036 | 25.3904 | 24.9036 | 25.3375 | 0.0528 | -101 | 1 | 1 |   |   |
| 50 | 10616 | H2 | 26 | 18 | 101 | 25.3373 | 25.8241 | 25.3495 | 25.7834 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 51 | 10828 | H4 | 25 | 18 | 101 | 25.8482 | 26.3349 | 25.8482 | 26.2821 | 0.0528 | -101 | 1 | 1 |   |   |
| 52 | 11008 | H2 | 27 | 18 | 101 | 26.2819 | 26.7687 | 26.2941 | 26.728 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 53 | 11220 | H4 | 26 | 18 | 101 | 26.7928 | 27.2795 | 26.7928 | 27.2267 | 0.0528 | -101 | 1 | 1 |   |   |
| 54 | 11400 | H2 | 28 | 18 | 101 | 27.2265 | 27.7133 | 27.2387 | 27.6726 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 55 | 11612 | H4 | 27 | 18 | 101 | 27.7373 | 28.2241 | 27.7373 | 28.1712 | 0.0528 | -101 | 1 | 1 |   |   |
| 56 | 11792 | H2 | 29 | 18 | 101 | 28.1711 | 28.6578 | 28.1832 | 28.6171 | 0.0407 | -95.9522 | 1 | 1 |   |   |
| 57 | 12004 | H4 | 28 | 18 | 101 | 28.6819 | 29.1687 | 28.6819 | 29.1158 | 0.0528 | -101 | 1 | 1 |   |   |

… (1,167 more rows in the original file)

**Sheet: Edges**

| Where the strip edge lands (M3) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The F330 is not telecentric: the beam leans up to 17° along the wire at the end of the field. Seen at 45°, the wire surface is up to 0.76 mm nearer or farther than the focus plane, so an edge moves as the zone crosses the field. The recipe moves each line to cancel this for the usual start … |   |   |   |   |   |   |   |   |   |   |
| Line | Across beam, from mid wide face side (mm) | Surface above focus plane (mm) | Fired at (share of zone time) | 18 mm: field position the recipe assumes | 18 mm: usual zone | 18 mm: lead speed, no wait | 18 mm: lead speed, latest start | 31 mm: earliest start | 31 mm: latest start | Recipe correction, 18 mm (mm) |
| 1 | -0.8264 | -0.763 | 0.8333 | 32.4746 | 0.0352 | -0.1604 | 0.0705 | -0.017 | 0.0559 | -0.0689 |
| 2 | -0.746 | -0.763 | 0.8333 | 32.4746 | 0.0352 | -0.1604 | 0.0705 | -0.017 | 0.0559 | -0.0689 |
| 3 | -0.6656 | -0.763 | 0.8333 | 32.4746 | 0.0352 | -0.1604 | 0.0705 | -0.017 | 0.0559 | -0.0689 |
| 4 | -0.5852 | -0.712 | 0.8333 | 32.4746 | 0.0328 | -0.1496 | 0.0658 | -0.0158 | 0.0521 | -0.0643 |
| 5 | -0.5048 | -0.632 | 0.8333 | 32.4746 | 0.0291 | -0.1328 | 0.0584 | -0.0141 | 0.0463 | -0.057 |
| 6 | -0.4244 | -0.551 | 0.8333 | 32.4746 | 0.0254 | -0.1158 | 0.0509 | -0.0123 | 0.0403 | -0.0497 |
| 7 | -0.344 | -0.471 | 0.8333 | 32.4746 | 0.0217 | -0.099 | 0.0435 | -0.0105 | 0.0345 | -0.0425 |
| 8 | -0.2636 | -0.39 | 0.8333 | 32.4746 | 0.018 | -0.082 | 0.0361 | -0.0087 | 0.0286 | -0.0352 |
| 9 | -0.1832 | -0.31 | 0.8333 | 32.4746 | 0.0143 | -0.0652 | 0.0287 | -0.0069 | 0.0227 | -0.028 |
| 10 | -0.1028 | -0.23 | 0.8333 | 32.4746 | 0.0106 | -0.0483 | 0.0213 | -0.0051 | 0.0168 | -0.0208 |
| 11 | -0.0224 | -0.149 | 0.8333 | 32.4746 | 0.0069 | -0.0313 | 0.0138 | -0.0033 | 0.0109 | -0.0134 |
| 12 | 0.058 | -0.069 | 0.8333 | 32.4746 | 0.0032 | -0.0145 | 0.0064 | -0.0015 | 0.0051 | -0.0062 |
| 13 | 0.1384 | 0.012 | 0.1667 | -54.3051 | 0.0006 | 0.0012 | -0.0025 | 0.0003 | -0.0009 | -0.0018 |
| 14 | 0.2188 | 0.092 | 0.1667 | -54.3051 | 0.0043 | 0.009 | -0.0189 | 0.002 | -0.0067 | -0.0139 |
| 15 | 0.2992 | 0.172 | 0.1667 | -54.3051 | 0.008 | 0.0168 | -0.0353 | 0.0038 | -0.0126 | -0.026 |
| 16 | 0.3796 | 0.253 | 0.1667 | -54.3051 | 0.0117 | 0.0247 | -0.0519 | 0.0056 | -0.0185 | -0.0382 |
| 17 | 0.46 | 0.333 | 0.1667 | -54.3051 | 0.0154 | 0.0325 | -0.0683 | 0.0074 | -0.0244 | -0.0503 |
| 18 | 0.5404 | 0.414 | 0.1667 | -54.3051 | 0.0192 | 0.0404 | -0.0849 | 0.0092 | -0.0303 | -0.0625 |
| 19 | 0.6208 | 0.494 | 0.1667 | -54.3051 | 0.0229 | 0.0482 | -0.1013 | 0.011 | -0.0362 | -0.0746 |
| 20 | 0.7012 | 0.574 | 0.1667 | -54.3051 | 0.0266 | 0.056 | -0.1177 | 0.0128 | -0.042 | -0.0866 |
| 21 | 0.7816 | 0.643 | 0.1667 | -54.3051 | 0.0298 | 0.0628 | -0.1318 | 0.0143 | -0.0471 | -0.0971 |
| 22 | 0.862 | 0.692 | 0.1667 | -54.3051 | 0.0321 | 0.0676 | -0.1419 | 0.0154 | -0.0507 | -0.1044 |
| 23 | 0.9424 | 0.725 | 0.1667 | -54.3051 | 0.0336 | 0.0708 | -0.1486 | 0.0161 | -0.0531 | -0.1094 |
| 24 | 1.0228 | 0.746 | 0.1667 | -54.3051 | 0.0346 | 0.0728 | -0.1529 | 0.0166 | -0.0546 | -0.1126 |
| 25 | 1.1032 | 0.755 | 0.5 | -10.9153 | 0.0001 | 0.1162 | -0.1123 | 0.0168 | -0.0553 | -0.0229 |
| 26 | 1.1836 | 0.753 | 0.5 | -10.9153 | 0.0001 | 0.1159 | -0.112 | 0.0167 | -0.0551 | -0.0228 |
| 27 | 1.264 | 0.741 | 0.5 | -10.9153 | 0.0001 | 0.114 | -0.1102 | 0.0165 | -0.0543 | -0.0225 |
| 28 | 1.3444 | 0.716 | 0.5 | -10.9153 | 0.0001 | 0.1102 | -0.1065 | 0.0159 | -0.0524 | -0.0217 |
| 29 | 1.4248 | 0.679 | 0.5 | -10.9153 | 0.0001 | 0.1045 | -0.101 | 0.0151 | -0.0497 | -0.0206 |
| 30 | 1.5052 | 0.625 | 0.5 | -10.9153 | 0.0001 | 0.0962 | -0.093 | 0.0139 | -0.0458 | -0.019 |
| 31 | 1.5856 | 0.55 | 0.5 | -10.9153 | 0.0001 | 0.0846 | -0.0818 | 0.0122 | -0.0403 | -0.0167 |
| 32 | 1.666 | 0.469 | 0.5 | -10.9153 | 0.0001 | 0.0722 | -0.0698 | 0.0104 | -0.0343 | -0.0142 |
| 33 | 1.7464 | 0.389 | 0.5 | -10.9153 | 0.0001 | 0.0599 | -0.0579 | 0.0086 | -0.0285 | -0.0118 |
| 34 | 1.8268 | 0.368 | 0.5 | -10.9153 | 0.0001 | 0.0566 | -0.0547 | 0.0082 | -0.0269 | -0.0112 |
| 35 | 1.9072 | 0.368 | 0.5 | -10.9153 | 0.0001 | 0.0566 | -0.0547 | 0.0082 | -0.0269 | -0.0112 |
| 36 | 1.9876 | 0.368 | 0.5 | -10.9153 | 0.0001 | 0.0566 | -0.0547 | 0.0082 | -0.0269 | -0.0112 |
| Spread |   |   |   |   | 0.0351 | 0.2766 | 0.2235 | 0.0338 | 0.1111 |   |
| Field depth per unit of lean (mm) |   |   |   |   |   | 359.794 | 110 mm / tan 17° |   |   |   |
| Encoder: H1 against H4 |   |   |   |   |   | 0.2664 | +/- 0.03 % of the travel between them |   |   |   |
| Encoder: farthest head from the wheel |   |   |   |   |   | 0.1425 | Edge against nominal, nominal taken at the wheel |   |   |   |
| H1 from the wheel |   |   |   |   |   | 0.1425 |   |   |   |   |
| H4 from the wheel |   |   |   |   |   | 0.1239 |   |   |   |   |
| Other: wire height in the leaned beam, head x set-up |   |   |   |   |   | 0.05 | ASSUMED |   |   |   |
| Side to side, usual 18 mm zone, straight sum |   |   |   |   |   | 0.3515 | H1 edges against H4 edges, encoder error either way |   |   |   |
| Side to side, 31 mm zone, straight sum |   |   |   |   |   | 0.3892 | Late start at H1, none at H4 |   |   |   |
| Side to side, 18 mm zone just before or after a lead run, root sum of squares |   |   |   |   |   | 0.3872 | About 10 zones in a kit of 204 |   |   |   |
| Same zones, straight sum |   |   |   |   |   | 0.5119 | Over 0.40 until the heads are trimmed |   |   |   |
| Same zones, straight sum, after the heads are trimmed along x on a first strip |   |   |   |   |   | 0.3266 | Trim takes out the fixed part of the encoder error |   |   |   |
| Edge against nominal, worst |   |   |   |   |   | 0.3454 | Straight sum |   |   |   |
| Edge taper with smear |   |   |   |   |   | 0.2048 | Spot taper plus drift of the edge while one band gets its passes |   |   |   |
| M3 check |   |   |   |   |   | MEETS | Lead-run neighbors judged on root sum of squares |   |   |   |

**Sheet: Space**

| Space and stray beam checks (M8) |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| Lens front from wire axis | 385.4 | mm | F330 front to focus 384; focus plane 1.4 off the axis |
| Lens + SH20 + 120 clear | 422 | mm | AEL-07, M8 |
| Half depth of SH20 body | 75 | mm | AEL-07 |
| Farthest corner from the wire, across or up | 623.951 | mm | All four heads at 45° |
| Limit, aisle side | 700 | mm | LY-0430 |
| Guard outside face | 690 | mm | Drawing |
| Clear inside the guard | 63.049 | mm | 3 mm skin |
| Top of guard above floor | 2100 | mm | Limit 2200 on LY-0430 |
| H1 field starts at x | 30 | mm | Port takes 2 to 26 |
| H4 field ends at x | 1138 | mm | Camera line 1149, port 1158 to 1178 |
| Gap H1 to H2 fields | 64 | mm | GC1 needs 60 |
| Gap H2 to H3 fields | 100 | mm | GC1 60 plus encoder wheels |
| Gap H3 to H4 fields | 64 | mm | GC1 needs 60 |
| Longest free wire span | 260 | mm | G2 to G3. Feed log taken at 480 |
| M8 check | MEETS |   |   |
| Rolls at 0/90/180/270 instead: reach to aisle | 806 | mm | Over 700 with F330. With F254 it is 289+80+210+120 = 699, which leaves 1 mm for the guard |
| Can one head shine into another? |   |   |   |
| Beam offset along the wire by the time it reaches a facing lens | 227.829 | mm | From the very end of the field |
| H2 and H3 face each other. Nearest edge of the other lens | 260 | mm | H2 135°, H3 315° |
| H1 and H4 face each other. Nearest edge of the other lens | 828 | mm | H1 45°, H4 225° |
| Facing heads check | MEETS |   | 5 mm for beam width |
| Light mirrored off a wide or narrow face goes to the head 90° round | 224 | mm | Touches only the rim of the neighbor's lens housing, from the last few mm of the field, leaning away. The recipe cuts the narrow face within about 40 mm of mid-field, so it does not get there |
| Every box on the drawing was checked against every other, and the four beams against every box. No clash. Closest: H1 cable space to a frame post, 7 mm; camera 1 to the H4 dump, 3 mm. |   |   |   |

**Sheet: Safety and fume**

| Laser safety, fume and services |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| Light out of the wire ports, first estimate |   |   |   |
| Power on the wire, one head | 439.298 | W |   |
| Share scattered in all directions | 0.2 |   | ASSUMED. Bare copper sends most of it off as from a mirror, away from the ports |
| Nearest beam to the far end of the guide outside the port | 90 | mm | 30 mm to the port end of the field, plus the 60 mm ST-020 guide |
| Gap round the wire in the port | 0.9 | mm | ASSUMED. Port opening about 7.0 x 3.8 |
| Light straight out through the gap, both faces | 0.435 | mW | Scatter x sine of the grazing angle x solid angle of the gap |
| Class 1 limit, 1064 nm, long view | 1.95 | mW | IEC 60825-1, 3.9e-4 W x C4 (5) x C7 (1), small source. EHS to confirm edition |
| Limit / estimate | 4.4824 | x | Too thin to rely on without measuring. Set the pass mark at a tenth of the limit |
| What burns |   |   |   |
| Enamel section, nominal build | 1.3879 | mm2 |   |
| Stripped length per kit | 3984 | mm | Kit file |
| Enamel density | 1.42 | g/cm3 | ASSUMED, typical PAI |
| Enamel removed per kit | 7.8516 | g |   |
| Enamel removed per hour | 129.11 | g/h |   |
| Airflow, FX1 | 1800 | m3/h | AEL-07 |
| All of it as dust or gas in the duct | 71.7278 | mg/m3 | Before the filters |
| HCN if 2 % of the enamel mass becomes HCN | 1.3041 | ppm | ASSUMED yield. For scale only: NIOSH ceiling 4.7 ppm. Measure on our wire |
| CO if 20 % becomes CO | 12.4744 | ppm | ASSUMED yield. OSHA limit 50 ppm, 8 h |
| Air speed at each nozzle mouth | 9.9206 | m/s | 210 x 60 mouth |
| Air speed at the wire, 55 mm off | 4.1625 | m/s | Flanged slot rule V = Q / (2.6 L X) |
| Services |   |   |   |
| Heat to chiller, two L500 | 2.8 | kW | Input less light. CH1 is 5 kW |
| Electrical load, about | 12.3 | kW | Lasers, chiller 3, extractor 4, rest 1.5. Last three ASSUMED. Supply 480 V 60 A, about 50 kVA |
| Compressed air, most per head | 150 | L/min | 600 available. CX1 use is not on AEL-07: get it from the maker |

… (5 more sheets in the original file: Parts list, Options, Assumptions, Trial fits, Kit file)
