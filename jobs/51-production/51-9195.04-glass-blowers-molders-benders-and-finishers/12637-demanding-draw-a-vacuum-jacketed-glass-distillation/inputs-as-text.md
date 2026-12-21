# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BPI\_sheet\_D\_blank.dxf

[Open the file](inputs/BPI_sheet_D_blank.dxf) · CAD drawing (DXF), 43 KB

```
Drawing with 44 objects on the layers 0, Defpoints, GLASS, GLASS_HIDDEN, CENTER, DIM, TEXT, HATCH, METAL, BORDER, TITLE
Text in the drawing:
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
TITLE
CHECKED BY / DATE
PROJECT / SO
MATERIAL
QA RELEASE / DATE
DRAWING NO.
SCALE
REV / SHEET
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
```

## CAR-24-031\_CD-15\_jacket\_cracks.pdf

[Open the file](inputs/CAR-24-031_CD-15_jacket_cracks.pdf) · PDF, 4 KB

```
CORRECTIVE ACTION REPORT CAR-24-031
Product: CD-15 column, vacuum jacket
Opened: June 3, 2024
Issued: June 21, 2024
Owner: G. Harris, QA
Glass shop: A. Wilson
Status: OPEN, effectiveness check due
June 2025
1. Problem
Four CD-15 columns have come back with the vacuum jacket cracked at an end seal, three of them since last
November. One (0402) imploded into its mesh guard. Nobody was hurt.
S/N
Returned
Jacket
Runs at full heat
Where it cracked
When
0361
Aug 2022
64 x 2.4, plain
2
Upper end seal, full ring
Heating
0388
Nov 2023
64 x 2.4, plain
4
Lower end seal, full ring
Heating
0402
Feb 2024
64 x 2.4, plain
not known
Upper end seal
Heating, pot
about 280 °C
0417
May 2024
64 x 2.4, 3-convolution bellows at
mid height
2
Lower end seal, full ring
Heating
2. What we checked
Remaining glass under the polariscope: no strain seen on any of the four. Oven charts for all four: normal program,
normal cool-down. Wall at the cracked seals: 2.1 to 2.6 mm, inside tolerance. Vacuum at seal-off: in spec. No
scratches or tool marks at the origin on 0388 or 0417. Columns were installed to the frame drawing, both clamps
torqued.
3. Probable root cause
Jacket tube too light for the service. Residual strain in the end seals, below what we can see on the polariscope, may
contribute. The bellows was tried on 0417 as a fix for thermal movement. It failed the same way in the same number
of runs, so thermal movement is ruled out and the bellows is an added risk and added cost.
4. Corrective action
Action
Owner
Done
Jackets on all CD-15 columns go to 64 x 3.2 tube
A. Wilson
6/21/24
Annealing soak doubled for jacketed columns
A. Wilson
6/21/24
Bellows withdrawn from CD-15 jackets. GSP-07 amended
G. Harris
6/21/24
Review returns after 12 months to see if it worked
G. Harris
5. Changes
Applies to every CD-15 variant until this CAR is closed. A drawing that departs from section 4 needs a deviation (QD
number) signed by QA before glass is cut. Ring me first, I would rather talk than send forms back and forth.
G. Harris, Quality, June 21, 2024        cc: A. Wilson, M. Coleman, L. Ellis
```

## CD-15C\_glass\_requirements\_revB.docx

[Open the file](inputs/CD-15C_glass_requirements_revB.docx) · Word document, 38 KB

#### CD-15C column glassware: what it has to do

Blackland Petroleum Instruments, Inc. \| SO 26-1187 \| Customer: Caprock Assay Laboratories, Midland, TX \| Rev B, November 12, 2026 \| M. Coleman

Rev B adds the numbers Chidi sent on the 10th and the temperatures Kyle logged on the test stand. Goes with my two sketches of November 6. Where the sketch and this sheet disagree, this sheet wins. Frame positions are on F-2207.

##### 1. Duty

Batch distillation of crude, 2 L charge in the 5 L pot (P-5). Starts at atmospheric, then cuts at 100, 10 and 2 torr. About three runs a week, each one cold start to full heat and back to room temperature overnight.

##### 2. Temperatures

Logged on a CD-15B on the test stand, hottest cut, October 21. K. Santiago. Lab at 22 °C.

| **Where**                                     | **°C**     |
|-----------------------------------------------|------------|
| Pot liquid                                    | 310        |
| Inner column wall, bottom of packing          | 300        |
| Inner column wall, middle                     | 262        |
| Inner column wall, top of packing             | 218        |
| Vapor at divider                              | 210        |
| Outside of vacuum jacket, average of 6 points | 50         |
| Coolant to condenser                          | -20 to +10 |

##### 3. Glass requirements

"Must" is in the contract. "Like" is what Chidi would like if we can do it.

| **No.** | **Item**         | **Requirement**                                                                                                                                                                                             |      |
|---------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------|
| 1       | Pot joint        | ST 45/50 inner to pot P-5, drip tip ending 15 to 25 mm below the ground zone                                                                                                                                | Must |
| 2       | Column tube      | 38 mm nominal bore, 36 to 39 is fine                                                                                                                                                                        | Must |
| 3       | Packed length    | 700 mm minimum, 4 mm protruded stainless packing, about 450 g, poured in from the top                                                                                                                       | Must |
| 4       | Packing support  | Fixed in the glass, at least half open. We drop a stainless gauze cone on it                                                                                                                                | Must |
| 5       | Vapor thermowell | For a 3.0 mm metal-sheathed Pt100. Sheath can be bent once, 15 mm inside radius or bigger. Tip on the column axis, 20 to 30 mm above the packing, and at least 25 mm down inside the vacuum-jacketed length | Must |
| 6       | Vacuum jacket    | Silvered, permanently sealed, 1 x 10-5 torr or better at seal-off. Covers all of the packing and the thermowell tip                                                                                         | Must |
| 7       | Sight strips     | 10 mm wide, unsilvered, front and back, full packed length                                                                                                                                                  | Must |
| 8       | Divider          | DV-3 rev D, with its solenoid SM-2. Insert comes out for cleaning                                                                                                                                           | Must |
| 9       | Column to head   | No joint anywhere between the packing and the divider housing                                                                                                                                               | Must |
| 10      | Product arm      | 12 mm tube, lands on the cooler inlet on F-2207                                                                                                                                                             | Must |
| 11      | Condenser        | Coil in 8 mm tube, coil at least 200 mm high, 10 mm hose connections. All vapor passes the coil before the vent                                                                                             | Must |
| 12      | Vent / vacuum    | S 18/9 ball, above the coil                                                                                                                                                                                 | Must |
| 13      | Vacuum tightness | Holds 2 torr, rise no more than 0.5 torr in 10 min, whole assembly                                                                                                                                          | Must |
| 14      | Glass            | Borosilicate 3.3 throughout                                                                                                                                                                                 | Must |
| 15      | One piece        | Pot joint to vent in a single piece of glass                                                                                                                                                                | Like |
| 16      | Jacketed head    | Vacuum jacket carried up round the divider housing                                                                                                                                                          | Like |
| 17      | Vent direction   | Straight up off the top of the condenser                                                                                                                                                                    | Like |

##### 4. Delivery

First set on the test stand December 18, ships the first week of January. One set plus one spare, same drawing.

## DV-3\_revD\_divider\_insert.pdf

[Open the file](inputs/DV-3_revD_divider_insert.pdf) · PDF, 274 KB

1 drawn or scanned page (274 KB).

## F-2207\_revC\_frame\_interface.dxf

[Open the file](inputs/F-2207_revC_frame_interface.dxf) · CAD drawing (DXF), 79 KB

```
Drawing with 208 objects on the layers 0, Defpoints, GLASS, GLASS_HIDDEN, CENTER, DIM, TEXT, HATCH, METAL, BORDER, TITLE
Text in the drawing:
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
L. Ellis  10/29/26
TITLE
CD-15C FRAME - GLASS INTERFACE
CHECKED BY / DATE
A. Wilson  11/2/26
PROJECT / SO
SO 26-1187
MATERIAL
see frame BOM
QA RELEASE / DATE
-
DRAWING NO.
F-2207
SCALE
1:5
REV / SHEET
C / 1 of 1
30°
FRONT (looking along +Y)
SIDE (looking along -X)
F
G
C
B
E
D
H
A
INTERFACE TABLE
REF
INTERFACE
X
Y
Z
REMARKS
A
Pot cradle (pot P-5, 5 L)
0
0
-
Spring loaded, holds pot up to column joint. Travel ±6. Drops 120 on jack.
B
Lower column clamp
0
0
+120 ±5
Split ring, cork faced, jaws 30 high, grips 60 to 76 dia
C
Upper column clamp
0
0
+620 ±5
Same as B
D
Product cooler inlet, S 18/9 socket
+165
0
+800
Sphere centre. Axis in XZ plane, rises 30° toward column
E
Divider solenoid SM-2
+X side
0
+920 to +980
Slotted bracket. Pole face reaches in to X +20
F
Vacuum hose end (from ceiling)
-190
+60
+1300
1/2 in hose, 400 slack, S 18/9 socket on hose
G
Coolant headers, rear
-150
+80
+1060 / +1320
3/8 in hose tails, 500 long
H
Underside of tie bar
across
-60 to +95
+1385
Welded. Passes over the column axis
NOTES
1. Datum: X=0, Y=0 on column axis. Z=0 is the top face of the pot centre-neck socket with the column joint home. Z is up.
2. Clamps B and C: bracket bolted hard to back plate, ring screws run down to 4 N·m on the cork once the glass is lined up.
3. Cooler D hangs on a spring bracket. It gives 2 in any direction but does not turn. Product runs down into it.
4. The condenser end has to come straight up and out past H without disturbing the rest of the glass. H and the hood above it are fixed.
5. Pot P-5 centre neck is ST 45/50 outer. Side necks point to front, not shown.
6. All positions ±1 unless given. Back plate front face at Y +95.
REV C 10/29/26: cooler moved from X +150 to X +165, tie bar raised 20 to +1385. LE
CLAMP B / C, PLAN
3 mm cork
ring screws, 2 pl
back plate
ITEM D, INLET SOCKET
30°
X +165, Z +800
toward column
```

## F-2207\_revC\_frame\_interface.pdf

[Open the file](inputs/F-2207_revC_frame_interface.pdf) · PDF, 508 KB

1 drawn or scanned page (508 KB).

## GSP-07\_rev6\_glass\_shop\_practice.docx

[Open the file](inputs/GSP-07_rev6_glass_shop_practice.docx) · Word document, 38 KB

#### GSP-07 Glass shop practice: drawings and limits

Blackland Petroleum Instruments, Inc. \| Rev 6, March 2, 2023, J. Crawford \| Amended June 21, 2024, G. Harris (section 6)

##### 1. What this is

The limits of our own benches, lathes and oven, and how we want drawings laid out. It does not try to teach anyone glass. All dimensions mm unless it says otherwise.

##### 2. Drawings

- Use the D-size blank, BPI_sheet_D_blank.dxf. Draw the glass full size in mm and scale the sheet round it. All sheets of one job go in one DXF, side by side, and print to one PDF.

- An assembly sheet first, then one sheet for each separate piece of glass. Put small features on a detail at 1:1 or bigger.

- Draw glass in section with the wall showing. Heights run from the Z datum of the frame drawing so bench and frame read the same numbers.

- Layers: GLASS, GLASS_HIDDEN, CENTER, DIM, TEXT, HATCH, METAL, BORDER, TITLE.

- Drawing numbers: G- then the SO number then a sheet number, so G-26-1187-1, -2 and so on. First issue is rev A. Leave CHECKED BY and QA RELEASE blank until they are signed.

- Whoever is on the bench should be able to build from the sheet without coming to find you. That means tube sizes, seal positions, joints, tolerances, order of work, heat treatment and finishing.

##### 3. Closest we will work

| **Between**                                                       | **Minimum**         |
|-------------------------------------------------------------------|---------------------|
| Any flame seal and the near edge of a ground zone (taper or ball) | 30                  |
| Two seals along the same side of the same tube                    | 25                  |
| Indents or packing support and a jacket end seal                  | 15                  |
| Glass coil and the end closure of its body                        | 10                  |
| Drip tip, past the ground zone                                    | 15, no more than 25 |
| Anything at all and the jaws of a clamp                           | 10                  |

Seal positions are measured to the center of the seal.

##### 4. Jackets

Radial gap between inner tube OD and jacket bore: 8 to 13. Under 8 the silver goes on patchy and the tubes touch in the end seals. Over 13 we cannot close the ends square.

Pump-out stem is 8 mm tube. After seal-off allow 20 standing proud of the jacket, with a guard over it. Keep it out of the clamps and off the sight strips.

##### 5. Tools and ovens

| **Item**                            | **Limit**                                                                                                                                                        |
|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Litton lathe, big                   | 1370 between chucks, 105 through the headstock, swing 320                                                                                                        |
| Litton lathe, small                 | 760 between chucks, 60 through                                                                                                                                   |
| Annealing oven no. 2 (the long one) | Inside 46 in long x 13 in x 13 in. Work lies straight along the V-blocks. Keep 15 mm off each end wall or the ends run cold                                      |
| Annealing oven no. 1                | Inside 24 in x 18 in x 18 in                                                                                                                                     |
| Silvering rack                      | Up to 1300 long                                                                                                                                                  |
| Bellows rolls                       | For 64 and 70 tube. Each convolution takes 14 of length, stands 8 proud of the tube all round and is good for 0.25 of travel. Leave 15 of plain tube at each end |
| Coil mandrels                       | For 8 tube: 30, 35, 40 and 45 outside diameter                                                                                                                   |

Finished glass is annealed whole. No flame annealing, and no doing one end and then the other, on anything that gets a vacuum jacket. The outside shops we have used are no longer than we are.

##### 6. Amendment, June 21, 2024 (G. Harris)

Per CAR-24-031: CD-15 column jackets are made in 3.2 wall and without bellows. The bellows rolls stay in service for the liquid nitrogen traps. Anyone who wants to depart from this needs a deviation (QD number) signed by QA before glass is cut.

##### 7. What we can hold

| **Feature**                     | **Tolerance**    |
|---------------------------------|------------------|
| Overall length, lathe work      | ±2               |
| Seal position along a tube      | ±1.5             |
| Ball center, set in a jig       | ±1 each way      |
| Angle of a side arm, in a jig   | ±1°              |
| Runout, joint to joint over 1 m | 1.5              |
| Free-hand bends and hooks       | ±2 (±1 in a jig) |
| Coil height                     | ±3               |

## Kealoha\_2026-11-10.eml

[Open the file](inputs/Kealoha_2026-11-10.eml) · email, 2 KB

```
From: Chidi Kealoha <ckealoha@caprockassaylab.com>
To: Michelle Coleman <mcoleman@blacklandpetroinst.com>
Date: Tue, 10 Nov 2026 15:42:00 -0600
Subject: Re: SO 26-1187 new column, what we need from the glass

Hi Michelle,

Thanks for the sketches. They look great, and it was good to have you out here.

You asked me to sort what I need from what I'd like, so here goes.

Need: 700 mm of packing, we don't make 15 plates without it. And no joint between the packing and the divider. Our old column has the head on a separate joint right above the packing. Under 2 torr it leaks, it gets cold there, and the vapor temperature wanders, so every cut point is arguable. Please seal that all up as one. I also need to see the packing from front and back so we can catch it flooding, and to lift the divider out to clean it. Crude tars it up about once a month.

Like: the whole thing in one piece right to the top. The vacuum jacket carried up round the head as well, for the same cold-spot reason. And the vent going straight up, because our hose comes down from the ceiling. If any of those can't be built, tell me why in plain words and I'll live with it. I'd much rather have a column that lasts. Two labs I talk to have had jackets crack on them, and a cracked column costs us a week.

If you do end up needing another joint somewhere, we have a drawer full of 45/50 clips, sleeves and stoppers, so that size would suit us.

We heat fast, by the way. Cold to boiling in about 40 minutes.

Best,
Chidi

Chidi Kealoha
Laboratory Supervisor, Caprock Assay Laboratories
Midland, TX

On Mon, Nov 9, 2026 at 10:15 AM Michelle Coleman wrote:
> Hi Chidi, sketches attached from our chat on Friday. Could you tell me which
> bits you can't do without and which are nice to have? Then I'll get our
> glass shop drawing it up properly.
> Michelle
```

## glass\_repair\_log\_2022-2026.xlsx

[Open the file](inputs/glass_repair_log_2022-2026.xlsx) · Excel workbook, 12 KB

**Sheet: Repairs**

| Glass shop repair log, July 2022 on |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| RO | Date in | Item | S/N | Customer | Came in for | Found on the bench | Done | Hours | By |
| R22-001 | 2022-07-05 | Pot P-5 | - | Nueces Terminal Lab, Corpus Christi | Star crack | Side neck cracked by stuck stopper | New side neck | 3.5 | JC |
| R22-002 | 2022-07-18 | Pot P-5 | - | Bayou Blend, Port Arthur | Star crack | Side neck cracked by stuck stopper | New side neck | 3 | AW |
| R22-003 | 2022-07-20 | Receiver, 100 mL | - | Caprock Assay Laboratories, Midland | Chipped | Lip chipped | Fire polished | 1 | OR |
| R22-004 | 2022-07-25 | LN2 trap | - | Bayou Blend, Port Arthur | Trap no longer holds cold | Jacket soft, silver browned at neck | New jacket with bellows | 4 | JC |
| R22-005 | 2022-07-28 | Dean-Stark trap | - | Bayou Blend, Port Arthur | Broken | Stopcock barrel frozen | New stopcock | 2.5 | JC |
| R22-006 | 2022-08-02 | Receiver, 100 mL | - | Magnolia Labs, Beaumont | Chipped | Lip chipped | Fire polished | 0.5 | JC |
| R22-007 | 2022-08-23 | CD-15A | 0361 | Gulf Coast Assay, Pasadena TX | Jacket lost vacuum, crack | Ring crack, upper jacket end seal, all the way round. Went while heating, 2nd hot run. No strain in the rest under polariscope | New jacket, same as before | 11.5 | JC |
| R22-008 | 2022-08-25 | Receiver, 100 mL | - | Pecos Valley College, petroleum lab | Chipped | Foot broken | New foot | 0.5 | JC |
| R22-009 | 2022-09-09 | LN2 trap | - | Caprock Assay Laboratories, Midland | Trap no longer holds cold | Pump stem nicked | Re-pumped and sealed | 3 | KS |
| R22-010 | 2022-09-13 | Condenser, Allihn | - | Red River Crude Testing, Wichita Falls | Leaks water into product | Pinhole at inner seal | Resealed and annealed | 2.5 | OR |
| R22-011 | 2022-10-10 | Pot P-5 | - | Magnolia Labs, Beaumont | Star crack | Scratched inside, star from stir bar | Patched, annealed | 2 | JC |
| R22-012 | 2022-10-13 | Condenser, Allihn | - | Nueces Terminal Lab, Corpus Christi | Leaks water into product | Pinhole at inner seal | Resealed and annealed | 2 | JC |
| R22-013 | 2022-10-13 | Viscometer bath jar | - | Caprock Assay Laboratories, Midland | Crack at rim | Clamp overtightened | Cut down 20 mm, polished | 1.5 | KS |
| R22-014 | 2022-10-20 | Pot P-5 | - | Bayou Blend, Port Arthur | Star crack | Star at bottom, heater hot spot | Scrapped | 3 | KS |
| R22-015 | 2022-11-04 | Dean-Stark trap | - | Bayou Blend, Port Arthur | Broken | Graduations worn off | Replaced from stores | 1 | JC |
| R22-016 | 2022-11-25 | Salt-in-crude extractor | - | Lampasas Fuels Lab | Siphon arm broken | Arm snapped in shipping | New arm | 2 | KS |
| R22-017 | 2022-11-28 | Pour point jar jacket | - | Nueces Terminal Lab, Corpus Christi | Cracked | Dropped | Replaced from stores | 0.5 | AW |
| R22-018 | 2022-12-26 | Pour point jar jacket | - | Gulf Coast Assay, Pasadena TX | Cracked | Cracked at rim | Rim cut down and polished | 0.5 | JC |
| R23-001 | 2023-01-17 | Viscometer bath jar | - | Arbuckle Assay, Ardmore OK | Crack at rim | Knocked | Scrapped | 1 | JC |
| R23-002 | 2023-01-20 | Viscometer bath jar | - | Sabine Petroleum Services, Longview | Crack at rim | Clamp overtightened | Cut down 20 mm, polished | 1.5 | JC |
| R23-003 | 2023-03-14 | CD-15B | 0374 | Pecos Valley College, petroleum lab | Vent ball chipped | Jacket is the one with the 3-convolution bellows. 9 months of weekly runs to 300, silver bright, vacuum good. Lives on their own stand: one ring at the bottom, wire loop round the top | New S 18/9 ball | 1.5 | AW |
| R23-004 | 2023-03-28 | Pour point jar jacket | - | Gulf Coast Assay, Pasadena TX | Cracked | Dropped | Replaced from stores | 0.5 | OR |
| R23-005 | 2023-05-23 | Pot P-5 | - | Permian Reference Lab, Odessa | Star crack | Side neck cracked by stuck stopper | New side neck | 3.5 | AW |
| R23-006 | 2023-06-21 | LN2 trap | - | In house, test stand | Trap no longer holds cold | Pump stem nicked | Re-pumped and sealed | 5.5 | OR |
| R23-007 | 2023-08-30 | LN2 trap | - | Magnolia Labs, Beaumont | Trap no longer holds cold | Pump stem nicked | Re-pumped and sealed | 2.5 | OR |
| R23-008 | 2023-09-27 | Adapter, vacuum take-off | - | Gulf Coast Assay, Pasadena TX | Joint stuck | Joint cracked getting it apart | New joint | 1 | OR |
| R23-009 | 2023-11-06 | CD-15B | 0388 | Red River Crude Testing, Wichita Falls | Jacket cracked, 4th heat-up | Ring crack, lower jacket end seal. Our frame. Plain jacket. Polariscope clear, oven chart normal | New jacket | 12 | AW |
| R24-001 | 2024-01-17 | Pot P-5 | 1670 | Bayou Blend, Port Arthur | Star crack | Scratched inside, star from stir bar | Patched, annealed | 3 | KS |
| R24-002 | 2024-01-18 | Adapter, vacuum take-off | - | Caprock Assay Laboratories, Midland | Joint stuck | 24/40 frozen, came free warm | Cleaned | 1.5 | AW |
| R24-003 | 2024-01-25 | LN2 trap | - | Gulf Coast Assay, Pasadena TX | Trap no longer holds cold | Pump stem nicked | Re-pumped and sealed | 4.5 | OR |
| R24-004 | 2024-02-06 | Pot P-5 | - | Caprock Assay Laboratories, Midland | Star crack | Side neck cracked by stuck stopper | New side neck | 2.5 | KS |
| R24-005 | 2024-02-14 | LN2 trap | - | Bayou Blend, Port Arthur | Trap no longer holds cold | Jacket soft, silver browned at neck | New jacket with bellows | 3.5 | AW |
| R24-006 | 2024-02-20 | CD-15B | 0402 | Magnolia Labs, Beaumont | Cracked and imploded into the mesh | Upper end seal, on the way up at about 280 in the pot. Our frame. Plain jacket | Scrapped, new column | 19 | AW |
| R24-007 | 2024-02-23 | Viscometer bath jar | 1178 | Caprock Assay Laboratories, Midland | Crack at rim | Knocked | Scrapped | 1 | AW |
| R24-008 | 2024-03-29 | Manifold, 4 port | - | Nueces Terminal Lab, Corpus Christi | Leaks | Stopcock 3 scored | Reground | 2 | AW |
| R24-009 | 2024-04-15 | Pot P-5 | - | Magnolia Labs, Beaumont | Star crack | Side neck cracked by stuck stopper | New side neck | 3 | AW |
| R24-010 | 2024-04-24 | Pot P-5 | - | Lampasas Fuels Lab | Star crack | Scratched inside, star from stir bar | Patched, annealed | 4 | OR |
| R24-011 | 2024-04-29 | Adapter, vacuum take-off | 1910 | Permian Reference Lab, Odessa | Joint stuck | 24/40 frozen, came free warm | Cleaned | 1 | OR |
| R24-012 | 2024-05-01 | Pour point jar jacket | - | Gulf Coast Assay, Pasadena TX | Cracked | Cracked at rim | Rim cut down and polished | 0.5 | KS |
| R24-013 | 2024-05-28 | CD-15B | 0417 | Sabine Petroleum Services, Longview | Cracked, 2nd hot run | Had the 3-convolution bellows, mid column. Ring crack at lower end seal. Bellows itself not marked. Our frame. Cork burnished onto the jacket at both rings | Sent to QA for the CAR. New plain jacket, 3.2 wall | 13 | KS |
| R24-014 | 2024-05-31 | Pour point jar jacket | 2342 | Bayou Blend, Port Arthur | Cracked | Dropped | Replaced from stores | 0.5 | KS |
| R24-015 | 2024-06-10 | Dean-Stark trap | - | Caprock Assay Laboratories, Midland | Broken | Stopcock barrel frozen | New stopcock | 2 | AW |
| R24-016 | 2024-07-30 | Pour point jar jacket | - | Pecos Valley College, petroleum lab | Cracked | Cracked at rim | Rim cut down and polished | 1 | AW |
| R24-017 | 2024-08-16 | Manifold, 4 port | - | Bayou Blend, Port Arthur | Leaks | Port 2 snapped at the bend | New port | 2 | AW |
| R24-018 | 2024-10-01 | CD-15B | 0402R | Magnolia Labs, Beaumont | Divider sticking | Tar on the pivot ears | Solvent soak | 2 | KS |
| R24-019 | 2024-10-01 | Manifold, 4 port | - | Arbuckle Assay, Ardmore OK | Leaks | Stopcock 3 scored | Reground | 2 | OR |
| R24-020 | 2024-10-01 | Adapter, vacuum take-off | - | Lampasas Fuels Lab | Joint stuck | Joint cracked getting it apart | New joint | 1 | AW |
| R24-021 | 2024-10-22 | LN2 trap | - | Nueces Terminal Lab, Corpus Christi | Trap no longer holds cold | Pump stem nicked | Re-pumped and sealed | 4 | KS |
| R24-022 | 2024-11-01 | Pour point jar jacket | - | In house, test stand | Cracked | Cracked at rim | Rim cut down and polished | 1 | OR |
| R24-023 | 2024-11-25 | Pour point jar jacket | - | Lampasas Fuels Lab | Cracked | Cracked at rim | Rim cut down and polished | 1 | KS |
| R24-024 | 2024-12-23 | Dean-Stark trap | - | Arbuckle Assay, Ardmore OK | Broken | Arm snapped at seal | New arm | 2 | KS |
| R25-001 | 2025-01-16 | Dean-Stark trap | - | Pecos Valley College, petroleum lab | Broken | Arm snapped at seal | New arm | 1.5 | AW |
| R25-002 | 2025-02-11 | CD-15B | 0374 | Pecos Valley College, petroleum lab | Thermowell broken by probe | Same bellows jacket, still holding, about 130 runs by their log. Same stand | New thermowell | 3 | KS |
| R25-003 | 2025-02-18 | Pour point jar jacket | - | Magnolia Labs, Beaumont | Cracked | Cracked at rim | Rim cut down and polished | 1 | KS |
| R25-004 | 2025-03-14 | Dean-Stark trap | - | In house, test stand | Broken | Stopcock barrel frozen | New stopcock | 2 | KS |
| R25-005 | 2025-03-18 | CD-15B | 0436 | Gulf Coast Assay, Pasadena TX | Jacket cracked, 3rd heat-up | 3.2 wall jacket, long soak, chart good. Ring crack, upper end seal. Nothing under polariscope. Our frame | New jacket, 3.2 wall | 12.5 | AW |
| R25-006 | 2025-03-20 | Receiver, 100 mL | 2149 | Pecos Valley College, petroleum lab | Chipped | Foot broken | New foot | 0.5 | KS |
| R25-007 | 2025-03-21 | Condenser, Allihn | 2608 | Nueces Terminal Lab, Corpus Christi | Leaks water into product | Barb broken off, crack runs into jacket | New barb | 3.5 | OR |

… (28 more rows in the original file)

## glass\_stores\_2026-11-16.xlsx

[Open the file](inputs/glass_stores_2026-11-16.xlsx) · Excel workbook, 8 KB

**Sheet: Tubing**

| Glass stores: tubing, borosilicate 3.3 |   |   |   |   |   | Counted 11/16/26 CJ |
|---|---|---|---|---|---|---|
| Bin | OD mm | Wall mm | Stick length mm | Sticks on hand | Lead time if out | Remarks |
| T01 | 6 | 1 | 1500 | 44 | 3 wk |   |
| T02 | 8 | 1 | 1500 | 61 | 3 wk | thermowells, coils, pump stems |
| T03 | 10 | 1 | 1500 | 38 | 3 wk |   |
| T04 | 12 | 1.2 | 1500 | 27 | 3 wk |   |
| T05 | 14 | 1.4 | 1500 | 16 | 3 wk |   |
| T06 | 16 | 1.5 | 1500 | 9 | 3 wk |   |
| T07 | 19 | 1.5 | 1500 | 14 | 3 wk |   |
| T08 | 22 | 1.5 | 1500 | 12 | 3 wk |   |
| T09 | 25 | 1.5 | 1500 | 18 | 3 wk |   |
| T10 | 28 | 1.5 | 1500 | 7 | 3 wk |   |
| T11 | 32 | 1.8 | 1500 | 8 | 3 wk |   |
| T12 | 35 | 2 | 1500 | 5 | 3 wk |   |
| T13 | 38 | 2 | 1500 | 9 | 3 wk |   |
| T14 | 41 | 2 | 1500 | 11 | 3 wk | CD-15 column tube |
| T15 | 45 | 2.3 | 1500 | 4 | 3 wk |   |
| T16 | 48 | 2.3 | 1500 | 6 | 3 wk |   |
| T17 | 51 | 2.3 | 1500 | 7 | 3 wk |   |
| T18 | 54 | 2.4 | 1500 | 3 | 3 wk | 1 stick chipped, use short |
| T19 | 57 | 2.4 | 1500 | 6 | 3 wk | matches 55/50 blank shanks |
| T20 | 60 | 2.4 | 1500 | 5 | 6 wk |   |
| T21 | 64 | 2.4 | 1500 | 8 | 6 wk | old CD-15 jacket size, also LN2 traps |
| T22 | 64 | 3.2 | 1500 | 10 | 6 wk | bought for CD-15 jackets after the CAR |
| T23 | 70 | 2.4 | 1500 | 6 | 6 wk |   |
| T24 | 75 | 2.4 | 1500 | 4 | 6 wk |   |
| T25 | 80 | 2.4 | 1500 | 5 | 6 wk |   |
| T26 | 85 | 2.4 | 1500 | 2 | 6 wk | last of the old lot |
| T27 | 90 | 2.4 | 1500 | 3 | 6 wk |   |
| T28 | 100 | 2.5 | 1500 | 4 | 6 wk |   |

**Sheet: Joints**

| Glass stores: joint blanks, borosilicate 3.3 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Bin | Type | Size | Inner / outer | Shank OD x wall mm | Shank length mm | On hand | Remarks |
| J01 | Standard taper | 10/30 | inner | 10 x 1.0 | 80 | 22 |   |
| J02 | Standard taper | 10/30 | outer | 13 x 1.2 | 80 | 25 |   |
| J03 | Standard taper | 14/35 | inner | 14 x 1.4 | 90 | 14 |   |
| J04 | Standard taper | 14/35 | outer | 17 x 1.5 | 90 | 12 |   |
| J05 | Standard taper | 24/40 | inner | 22 x 1.5 | 120 | 36 |   |
| J06 | Standard taper | 24/40 | outer | 28 x 1.5 | 120 | 40 |   |
| J07 | Standard taper | 29/42 | inner | 28 x 1.5 | 120 | 10 |   |
| J08 | Standard taper | 29/42 | outer | 32 x 1.8 | 120 | 9 |   |
| J09 | Standard taper | 34/45 | inner | 32 x 1.8 | 130 | 8 |   |
| J10 | Standard taper | 34/45 | outer | 38 x 2.0 | 130 | 8 |   |
| J11 | Standard taper | 45/50 | inner | 41 x 2.0 | 150 | 12 | pot joints |
| J12 | Standard taper | 45/50 | outer | 51 x 2.3 | 150 | 15 | plenty, also spare clips and stoppers |
| J13 | Standard taper | 55/50 | inner | 57 x 2.4 | 200 | 4 |   |
| J14 | Standard taper | 55/50 | outer | 57 x 2.4 | 200 | 5 | mouth flared at the ground zone |
| J15 | Standard taper | 60/50 | inner | 60 x 2.4 | 200 | 2 |   |
| J16 | Standard taper | 60/50 | outer | 64 x 2.4 | 200 | 2 |   |
| J17 | Spherical | 12/5 | ball | 8 x 1.0 | 100 | 18 |   |
| J18 | Spherical | 12/5 | socket | 8 x 1.0 | 100 | 18 |   |
| J19 | Spherical | 18/9 | ball | 12 x 1.2 | 120 | 24 | bore opens to 9 at the ball |
| J20 | Spherical | 18/9 | socket | 12 x 1.2 | 120 | 21 |   |
| J21 | Spherical | 28/15 | ball | 19 x 1.5 | 120 | 11 |   |
| J22 | Spherical | 28/15 | socket | 19 x 1.5 | 120 | 10 |   |
| J23 | Hose connection | 10 mm barb | - | 10 x 1.0 | 60 | 46 |   |
| J24 | Hose connection | 12 mm barb | - | 12 x 1.2 | 60 | 12 |   |
|   | PTFE sleeves on hand for 24/40, 45/50, 55/50. Good to 250 C. Nothing else in 50s, the 50/50 blanks went obsolete with our supplier. |   |   |   |   |   |   |

## sketch\_1\_column.jpg

[Open the file](inputs/sketch_1_column.jpg) · picture, 560 KB

Picture, 1578 x 2122 pixels (560 KB).

## sketch\_2\_head.jpg

[Open the file](inputs/sketch_2_head.jpg) · picture, 446 KB

Picture, 1668 x 1570 pixels (446 KB).
