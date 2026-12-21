# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IDF-2026-0118.docx

[Open the file](output/IDF-2026-0118.docx) · Word document, 828 KB

**Invention Disclosure Form**

#### 1. Reference

| **Disclosure no.**         | IDF-2026-0118                                                                                                                      |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Title**                  | MEMS Pirani gauge with one heated plate, a wide gap over the plate faces and a narrow sideways gap between interleaved edge fins   |
| **Business unit and site** | Vacuum Measurement business unit. Sensor Development, Austin, Texas                                                                |
| **Project no.**            | P-24117. The first notebook entries (October and November 2024) were made as exploratory work before the project number was opened |
| **Product(s) it is for**   | VG-320 (planned), which replaces VG-310C. The sensor die is called PDG2 in our records                                             |
| **Manager**                | Carl Barnes, Manager, Sensor Development                                                                                           |
| **Date of this form**      | 14 April 2026                                                                                                                      |

#### 2. People

##### 2A. Who thought of it

[TABLE]

All of these entries are witnessed by Pamela Kelley. TC-2024-017 records that Olga and Thomas agree the window is Thomas’s addition. His contributions sit in features 2, 8 and 9 of section 9, so counsel should recheck inventorship if those features are dropped or split off.

##### 2B. Who else worked on it

[TABLE]

#### 3. The problem, and how it is handled today

A Pirani gauge measures pressure by how quickly gas carries heat from a warm part to a cooler surface across a small gap. More gas carries more heat, but only up to a point. Once the molecules collide with each other many times on the way across, adding gas no longer adds heat flow and the reading goes flat. This is called saturation. The wider the gap, the lower the pressure at which it happens.

**Our product.** VG-310 has one heated plate and one gap size, 50 µm. In our tests it is usable to about 350 Torr. At 760 Torr, the 0.05% error in its heater power becomes an 11% error in pressure. VG-310C covers the top end by adding a second sensor, a PZ-12 piezo diaphragm, and handing over to it between 30 and 80 Torr. Customers see a step of up to 8% of reading at the handover, and load lock tools trip their pump sequences on it. The second sensor also needs its own calibration and feedthrough, and it drifts after corrosive purge.

**The obvious fix does not work.** Putting the whole plate at a 2 µm gap would move saturation well above atmosphere, but by calculation it would draw about 420 mW at 760 Torr. Our bridge can supply 40 mW.

**Others.** Norvik uses two separately heated membranes and blends their two signals between 10 and 40 Torr (R2). Hanabira uses one plate under a stepped lid, but its narrow gap is made by wafer bonding, is not recommended below 5 µm, and reaches about 400 Torr (R4). A published sideways-gap microbridge reads past atmosphere but loses its signal below 0.1 Torr, because the bridge is so small (R3).

#### 4. The invention in brief

A Pirani vacuum gauge with one heated silicon plate and two gap sizes. The plate faces look across 50 µm gaps. Fins on two plate edges interleave with fins on the surrounding frame, leaving sideways gaps of about 2 µm. One heater holds the plate at a fixed temperature, and its power gives the pressure.

In vacuum, heat loss depends on area, so the large faces supply the signal. Near atmosphere the faces have saturated but the narrow fin gaps have not, so the power still rises. The fins have only about 3% of the plate’s area, which keeps power under 40 mW.

Plate and fins are cut in one etch over a ready-made cavity, so the mask sets the narrow gap.

In nitrogen it was usable from 0.0003 Torr to at least 1000 Torr. Our single-gap VG-310 stopped at about 350 Torr.

#### 5. Full description

##### 5A. Figures

FIGS. 1 and 2 are drawn to scale from die layout 88-20455 rev B. Diagonal lines in the sections mark cut solid material. Dimensions are in µm.

(picture: Plan view of the sensor die with part numbers)

**FIG. 1.** Plan view of sensor die 100, seen from the cap side with cap 140 removed. Dashed lines show where the cap and its six gas ports 144 sit. A–A and C–C are the section lines for FIGS. 3 and 6.

(picture: Enlarged plan view of interleaved fins with dimensions)

**FIG. 2.** Enlarged plan view of the fins on one plate edge (circle in FIG. 1). B–B is the section line for FIGS. 4 and 6.

(picture: Cross-section through tethers, plate, cavity and cap)

**FIG. 3.** Section A–A, through two tethers and the plate. Not to scale. The gas ports 144 are dashed because they lie behind this plane. The pads are outside this plane and are not shown.

(picture: Cross-section across interleaved fins, to scale)

**FIG. 4.** Section B–B, across the overlapping fins, drawn to scale. Plate fins 114 and frame fins 116 have opposite hatching.

(picture: Block diagram of sensor, constant temperature bridge and pressure output)

**FIG. 5.** How the gauge is driven and read. T1, T2, F+, F−, S+ and S− are the six pads 136 in FIG. 1.

(picture: Process sequence in eight steps, two sections each)

**FIG. 6.** Process sequence. Left: across the fins. Right: across one tether. Not to scale, and distances between features are shortened. Steps (a) to (h) match the table in 5C.

(picture: Calculated heat conductance of plate faces, fins and total against pressure)

**FIG. 7.** Why two gaps work (calculated, drawn dimensions, nitrogen). The faces of plate 112 reach half their final heat flow at 3.6 Torr and the fins at 89 Torr. The heater sees the sum.

(picture: Calculated heater power and pressure error against area split)

**FIG. 8.** The area split window for a 2 µm fin gap (calculated, from TC-2024-017). Solid line, left axis: heater power at 1000 Torr. Dashed line, right axis: pressure error at 760 Torr.

(picture: Measured heater power against pressure for PDG2 and VG-310)

**FIG. 9.** Main test result: heater power against pressure in nitrogen, scaled to exactly 50 °C plate rise. Four PDG2 dies (solid, circles) and two VG-310 dies (dashed, squares). (a) Full range, every sixth reading marked. (b) 10 to 1000 Torr, every reading marked.

(picture: Measured sensitivity against pressure for PDG2 and VG-310)

**FIG. 10.** Sensitivity from the same data. Lines are the slopes of the fitted curves and markers are slopes between neighboring readings (every second one shown). The gauge is usable where the curve is above the dotted line.

(picture: Three variants: mixed fin gaps, fins in a slot, fins on four edges)

**FIG. 11.** Variants, none built. (a) Section across two fin groups 170 and 172 with different gaps. (b) Plan view with fins in a slot 174 in the plate, the fixed fins carried by a center post 176. (c) Plan view with fins on all four edges and tethers at the corners. Not to scale.

**Part numbers**

| **Part no.** | **Part**                                     | **Figure(s)**     |
|--------------|----------------------------------------------|-------------------|
| 100          | Sensor die                                   | 1, 5              |
| 102          | Handle wafer (silicon)                       | 3, 4, 6           |
| 104          | Cavity in the handle wafer, 50 µm deep       | 1, 3, 4, 6        |
| 106          | Oxide lining the cavity, 1 µm                | 3, 4, 6           |
| 108          | Device layer (silicon), 10 µm                | 3, 6              |
| 110          | Frame                                        | 1, 2, 3, 6, 11    |
| 112          | Plate (the heated part)                      | 1, 2, 3, 7, 11    |
| 114          | Plate fins (hot)                             | 1, 2, 4, 6, 7, 11 |
| 116          | Frame fins (cold)                            | 1, 2, 4, 6, 7, 11 |
| 118          | Fin gap, the narrow sideways gap             | 2, 4, 6           |
| 120          | Upper face gap, plate to cap                 | 3, 4, 6           |
| 122          | Lower face gap, plate to cavity floor        | 3, 4, 6           |
| 124          | Tethers (silicon nitride only), four         | 1, 3, 6, 7, 11    |
| 126          | Lower nitride layer, 1 µm                    | 3, 4, 6           |
| 128          | Heater (Ti/Pt) on the plate                  | 1, 3, 5, 7        |
| 130          | Heater leads (Ti/Pt), one across each tether | 1, 3, 6           |
| 132          | Frame temperature sensor (Pt)                | 1, 5              |
| 134          | Sealing nitride, 0.3 µm                      | 3, 4, 6           |
| 136          | Bond pads (Au), six                          | 1                 |
| 138          | Bond ring (Au-Sn)                            | 1, 3, 6           |
| 140          | Cap (silicon)                                | 1, 3, 4, 6        |
| 142          | Recess in the cap, 50 µm deep                | 3, 4              |
| 144          | Gas ports through the cap, six               | 1, 3, 6           |
| 146          | Cleared space under each tether              | 1, 3, 6           |
| 148          | Clearance at the fin tips                    | 2                 |
| 150          | Trench around the plate                      | 1, 6              |
| 152          | Spray-coated resist (removed later)          | 6                 |
| 154          | Window in the resist around a tether         | 6                 |
| 156          | TO-8 header                                  | 5                 |
| 158          | Wire bonds                                   | 5                 |
| 160          | Constant temperature bridge                  | 5                 |
| 162          | Conversion from power to pressure            | 5                 |
| 170, 172     | Fin groups with different gaps (variant)     | 11                |
| 174          | Slot in the plate (variant)                  | 11                |
| 176          | Center post (variant)                        | 11                |

##### 5B. Structure

**Plate and frame.** Sensor die 100 is built from a silicon device layer 108 sitting on a silicon handle wafer 102. A cavity 104 in the handle wafer lies under the whole moving area. The device layer is cut into a square plate 112 and a surrounding frame 110, separated by trench 150 (FIGS. 1 and 3).

**Wide gaps.** Cap 140 is bonded to the frame by ring 138. Its recess 142 leaves an upper face gap 120 above the plate. Cavity 104 leaves an equal lower face gap 122 below it. Both are 50 µm. Gas enters through ports 144, which sit over the tether areas and not over the plate.

**Narrow gap.** Two opposite edges of the plate carry plate fins 114. They reach into the spaces between frame fins 116, which stand out from the frame (FIGS. 2 and 4). The two sets overlap for 30 µm of their length and do not touch. Along the overlap, each plate fin faces a frame fin on both sides across fin gap 118, which is 2 µm as drawn. The frame fins also reach out over the cavity, so both sets have open space above and below. Clearance 148 at the tips is 10 µm, wide enough that the tips add little.

**Support.** The other two plate edges are held by four tethers 124. Each is a strip of silicon nitride with the silicon removed beneath it (space 146), so very little heat leaks from plate to frame through solid material.

**Heater and sensor.** Heater 128 is a thin-film platinum meander on the plate, sealed between nitride layers 126 and 134. Four leads 130, one across each tether, let the bridge supply current through one pair (F+, F−) and read the heater voltage through the other (S+, S−). A second platinum resistor 132 reads the frame temperature. All six connections end at pads 136. The same heater serves both the wide and the narrow gaps. There is no second heater or second sensor.

##### 5C. How it is made

The sequence is that of lot L2508 (traveler T-7730). Letters refer to FIG. 6.

| **Step** | **What is done**                                                                                                                                                                                                                                                                                  | **Why**                                                                                                                                                                                                      |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \(a\)    | Start with a cavity SOI (silicon-on-insulator) wafer, which is an SOI wafer bought with a cavity already formed inside it: 10 µm device layer 108 over a 50 µm deep cavity 104 lined with 1 µm thermal oxide 106.                                                                                 | The cavity is there before any fin is cut. It also becomes the lower face gap 122, so no etch from the back is needed.                                                                                       |
| \(b\)    | Deposit 1 µm of low-stress silicon nitride 126 by low-pressure chemical vapor deposition (LPCVD). Form heater 128, leads 130 and frame sensor 132 by lift-off of Ti/Pt, 10/100 nm. Deposit 0.3 µm of plasma-enhanced (PECVD) nitride 134. Open the pads, then add gold to the pads and bond ring. | Nitride 126 will be the tethers. Nitride 134 seals the metal.                                                                                                                                                |
| \(c\)    | Pattern the nitride. It stays on the plate, fins, tethers and frame, and is cleared in the fin gaps and around the plate.                                                                                                                                                                         | Exposes the silicon that is to be cut.                                                                                                                                                                       |
| \(d\)    | Deep reactive ion etch (DRIE), 10 µm, through the device layer. One mask cuts the plate outline and all the fins. The etch breaks through into cavity 104.                                                                                                                                        | The mask alone sets fin gap 118. There is no oxide under the fins to stop on, so no notching at the fin foot and no oxide left to bridge the gap. This is what failed in PDG1, the first design (section 7). |
| \(e\)    | Spray-coat resist 152 over the fins. Open windows 154 around the tethers only.                                                                                                                                                                                                                    | Protects the fin sidewalls in the next step.                                                                                                                                                                 |
| \(f\)    | Etch with XeF₂ gas until the silicon under the tethers is gone, about 10 µm in from each side of the 20 µm wide tether.                                                                                                                                                                           | Leaves nitride-only tethers, because XeF₂ attacks silicon but hardly touches nitride or oxide. Without the resist this etch would also widen the fin gaps.                                                   |
| \(g\)    | Strip the resist in an oxygen plasma.                                                                                                                                                                                                                                                             | The release is dry throughout, so no liquid pulls the fins together.                                                                                                                                         |
| \(h\)    | Bond cap 140 (50 µm recess, gas ports) with Au-Sn. Done by Collin Creek Microfab.                                                                                                                                                                                                                 | Forms the upper face gap 120.                                                                                                                                                                                |
| Last     | Laser dice, attach to TO-8 header 156, add wire bonds 158.                                                                                                                                                                                                                                        | Completes the sensor.                                                                                                                                                                                        |

**The order matters.** The fins have to be cut before the silicon under the tethers is cleared, and they have to be covered while it is being cleared.

**Still needed from the traveler.** Etch recipes (DRIE gas cycle, XeF₂ pressure and cycle count, resist thickness) are in T-7730, which was not among the records used here. One question for Svetlana Crawford goes with it: in step (f) the resist covers the fins from above, but XeF₂ can also reach the undersides of the plate and fins through the cavity. Our records do not say whether any thinning was seen there.

##### 5D. How it works

**Governing relation.** Bridge 160 holds plate 112 at a fixed temperature ΔT above frame 110. The heater power P needed to do this is the sum of the solid loss and the gas loss through each kind of gap:

> P = ΔT × \[ G_(solid) + G_(face) × p / (p + p_(face)) + G_(fin) × p / (p + p_(fin)) \] (1)

For each kind of gap, with facing area A and width d:

> G = kA / d p_(t) = k / (Λd) (2)

G is the heat conductance at full pressure. p_(t) is the pressure at which the gas loss is half of that (p_(face) and p_(fin) in equation 1). For nitrogen near room temperature k = 0.0262 W/m·K and Λ = 1.1 W/m²·K·Pa, the latter from VG-310 data. One Torr is 133.3 Pa.

| **As drawn**                                               | **Area A** | **Gap d** | **G**    | **p_(t)** |
|------------------------------------------------------------|------------|-----------|----------|-----------|
| Plate faces, both sides                                    | 0.72 mm²   | 50 µm     | 377 µW/K | 3.6 Torr  |
| Fins, facing sidewalls (40 fins × 2 sides × 30 µm × 10 µm) | 0.024 mm²  | 2 µm      | 314 µW/K | 89 Torr   |
| Tethers and radiation (G_(solid))                          |            |           | 3.4 µW/K |           |

**At low pressure** equation 1 reduces to a gas loss of ΛAp for each area. The gap drops out and only area counts, so the plate faces supply nearly all the signal and the fins neither help nor hurt. **At high pressure** the loss tends to kA/d. The faces have finished rising by a few hundred Torr. The fins have a p_(t) 25 times higher because their gap is 25 times smaller, so they are still rising at atmosphere (FIG. 7).

**Reading the pressure.** The power rises steadily with pressure with no flat stretch between the two parts, so each power has one pressure. Unit 162 converts one to the other with a calibration curve for that die, for example equation 1 with fitted constants. How well pressure can be read depends on the sensitivity S, the fractional change in power for a fractional change in pressure:

> S = d(ln P) / d(ln p) pressure error in % of reading = 0.05 / S (3)

The 0.05% is how closely the VG-3xx electronics hold heater power.

**Choosing the fin area.** The quantity that matters is the area split r, the fin facing area divided by the plate area counting both faces. With too little fin area, the fin signal is buried under the saturated faces. With too much, the heater runs out of power. For a 2 µm gap, a 40 mW limit at 1000 Torr and a target error of 1.5% at 760 Torr, r must lie between about 2% and 5% (FIG. 8). At r = 1% the error is 2.2%. At 5.5% the power is 42.8 mW. We built r = 3.3%.

**Why sideways.** The fin gap is fixed by the mask. If the plate bows or sags, the plate fins slide up or down past the frame fins and the gap stays the same. Only the facing height changes slightly. A gap under a lid or over a floor would change directly with bow.

**Check against measurement.** Fitting equation 1 to the four PDG2 sweeps gives p_(fin) of 79 to 82 Torr and G_(fin) of 277 to 288 µW/K. Those values correspond to fin gaps of 2.18 to 2.26 µm, within 0.01 µm of the SEM average on every die.

##### 5E. The version actually built

| **Item**                               | **Drawn**                                                                             | **Measured**                                                                                                         |
|----------------------------------------|---------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| Die size                               | 1.60 × 2.20 mm                                                                        | Not measured                                                                                                         |
| Plate 112, silicon                     | 600 × 600 × 10 µm                                                                     | Thickness 9.9 to 10.1 µm                                                                                             |
| Face gaps 120 and 122                  | 50 µm each                                                                            | Not measured directly. The curve fits agree with 50 µm                                                               |
| Plate fins 114                         | 40 (20 on each of two opposite edges), 8 µm wide, 40 µm long                          | Not measured                                                                                                         |
| Frame fins 116                         | 42 (21 per side), 8 µm wide, 40 µm long                                               | Not measured                                                                                                         |
| Fin gap 118                            | 2.0 µm                                                                                | **2.16 to 2.27 µm.** SEM at three places on each of five dies. Die averages 2.18 to 2.26 µm, overall average 2.22 µm |
| Fin overlap / tip clearance 148        | 30 µm / 10 µm                                                                         | Not measured                                                                                                         |
| Fin height to gap ratio                | 5 to 1                                                                                | About 4.5 to 1                                                                                                       |
| Fin facing area                        | 0.024 mm²                                                                             | 0.024 mm² (from the curve fits)                                                                                      |
| Area split r                           | 3.3%                                                                                  | 3.3% (from the two areas above)                                                                                      |
| Tethers 124, silicon nitride           | Four, 1 µm nitride 126 with 0.3 µm nitride 134 over the lead, 20 µm wide, 200 µm long | Not measured                                                                                                         |
| Heater 128, Ti/Pt 10/100 nm, four wire | About 1 kΩ                                                                            | 1001 to 1010 Ω at 25 °C (four dies). 1.15 times that at the set point                                                |
| Set point                              | Frame + 50 °C, 40 mW maximum                                                          | Plate rise 49.98 to 50.02 °C. 32.4 to 33.0 mW at 1000 Torr, about 6.2 V and 5.3 mA                                   |
| Frame sensor 132                       | Pt, same film as the heater                                                           | Frame at 24.9 to 25.1 °C in all sweeps                                                                               |
| Cap 140, silicon                       | 50 µm recess, six gas ports 60 µm across                                              | Not measured                                                                                                         |
| Bond ring 138, Au-Sn                   | 80 µm wide                                                                            | Not measured                                                                                                         |

All five measured PDG2 dies came out 0.16 to 0.27 µm wider in fin gap than drawn. Handle wafer and cap thicknesses are not given in our records and do not affect how the gauge works.

#### 6. Other ways to do it

[TABLE]

† Added or calculated while this form was being prepared, using the model in TC-2024-017. Not in the notebook. Olga Padilla and Thomas Cruz should confirm these entries, and counsel should settle who contributed them before relying on them.

#### 7. Results

**What was tested.** Four PDG2 dies from two wafers (W07, W09) of lot L2508 against two production VG-310 dies with the same plate size and tethers, all on the same type of TO-8 header. Test stand VTS-3, procedure TP-0417 rev C, November and December 2025. Nitrogen, 1 × 10⁻⁵ to 1000 Torr, increasing pressure, 65 readings per die, plate held 50 °C above the frame.

**Range criterion.** A pressure is in usable range if S is 0.01 or more, which is a pressure error of 5% of reading or better. The design target at 760 Torr was tighter, 1.5% of reading.

**How the numbers were worked out.** Power was divided by the plate-to-frame temperature difference, as TP-0417 asks. Equation 1 was fitted to each sweep (it follows the readings to about 0.01%), and S is the slope of the fit. Slopes taken directly between neighboring readings agree. They put the end of the VG-310 range at 345 to 375 Torr, against 350 Torr from the fit.

| **Measure**                                             | **Current practice**         | **Invention**                                          |
|---------------------------------------------------------|------------------------------|--------------------------------------------------------|
| Dies                                                    | 2 (VG-310, single 50 µm gap) | 4 (PDG2)                                               |
| **Usable range** (S ≥ 0.01)                             | 0.0003 to about 350 Torr     | **0.0003 to at least 1000 Torr,** the top of the stand |
| S at 100 Torr                                           | 0.034                        | 0.152 to 0.156                                         |
| S at 760 Torr                                           | 0.0046                       | 0.040 to 0.042                                         |
| **Pressure error at 760 Torr**                          | 10.8% of reading             | **1.20% to 1.26% of reading** (target 1.5%)            |
| S at 1000 Torr                                          | 0.0035                       | 0.031 to 0.033                                         |
| Pressure error at 1000 Torr                             | 14% of reading               | 1.5% to 1.6% of reading                                |
| Rise in power, 100 to 1000 Torr                         | 3%                           | 21% to 22%                                             |
| Heater power at 1 × 10⁻⁵ Torr                           | 0.169 to 0.171 mW            | 0.178 to 0.183 mW                                      |
| Heater power at 1000 Torr                               | 19.0 mW                      | 32.4 to 33.0 mW (limit 40 mW)                          |
| Mounting angle, 4 positions, 760 Torr, one die each     | Power within 0.03%           | Power within 0.03%                                     |
| 200 vent and pump cycles, 1 × 10⁻³ to 760 Torr, one die | Not tested                   | Power within 0.03% at both ends                        |

The vacuum end is the same on both designs, so the fins extended the top of the range at no cost to the bottom. Sensitivity at atmosphere is about nine times higher.

The comparison is with the single-gap VG-310. VG-310C, the two-sensor product that VG-320 would replace, was not tested side by side. Its step of up to 8% of reading at handover is from customer experience.

**What did not work**

- **PDG1 (lot L2502, March 2025).** Ordinary SOI, 3 µm fin gaps, release from the back. Six dies tested and all were thermally shorted, drawing 3 to 5 mW at 1 × 10⁻⁵ Torr where about 0.17 mW was expected. SEM of two dies showed notching at the foot of the fins where the etch landed on oxide, and strings of oxide left across many of the gaps. No usable pressure curve came from this lot.

- **One PDG2 die of the five (W09-R5C5)** had an open heater sense lead after cap bonding and was not swept.

- **The 1.5% target holds at 760 Torr but is just missed at 1000 Torr** (1.5% to 1.6%).

- **Dies are not interchangeable without calibration.** Power at 760 Torr varied by 1.6% across the four dies. At S = 0.04 that is far more than the error target, so each die needs its own calibration.

**Not yet tested:** above 1000 Torr, gases other than nitrogen, other ambient temperatures, corrosive gas, long-term drift, and any of the variants in FIG. 11. The fits suggest S would stay above 0.01 past 1000 Torr, but that is extrapolation.

#### 8. Closest known work

[TABLE]

**Closest: R4.** It is the only reference that already has our operating principle, two gaps on one heated plate read as one summed signal. That principle alone is therefore not new, although it is how the idea was first written down in OP-2024-041. What is new over R4 is where the narrow gap is (sideways, between interleaved fins), how it is made (by the mask), and how little area it needs.

**The combination to expect: R4 with R5,** since R5 shows our fin shape almost exactly. R4 with R3 is the next most likely. Technical points against both:

- R4 warns against narrow gaps below 5 µm and treats the narrow gap as a bonding problem. It does not look to the plate edge.

- R4’s design cannot simply be shrunk. With 30% of one face at 2 µm, a plate of our size would draw about 78 mW at 1000 Torr, twice our limit. The answer was a much smaller area as well as a smaller gap (estimate made for this form).

- R5’s fingers speed up cooling at one pressure. At R5’s spacing of 5 to 15 µm and our area split, the calculated error at 760 Torr would be about 3.5% to 9%, against our 1.5% target.

- R5 cuts its fingers in an SOI wafer and the passages we have mention no cavity made beforehand. When we tried ordinary SOI at 3 µm, every die tested was shorted (PDG1). Getting to 2 µm took a different starting wafer.

- R3 gives up the vacuum end. Nothing in the passages we have suggests adding a large plate with a wide gap.

**Limits.** This section works from the passages quoted in search report SR-26-0207 (A. Flores, 2 April 2026), not from the full documents. The search covered about 140 patent families, with patents and open literature to 27 March 2026. Applications not yet published cannot be seen. The search covered gauge structures. It was not aimed at the fabrication steps in features 5 and 6, so those should be searched before they are relied on. It also does not address whether we are free to sell. R2 is granted in Europe and R4 has entered Japan and Korea, all VG-320 markets.

#### 9. What we should protect

[TABLE]

**Whose features.** 1 and 3 to 7 come from Olga Padilla’s entries. 2, 8 and 9 come from Thomas Cruz’s.

**For counsel to weigh: fins or facing walls.** A narrow slit along the plate edges with no fins could supply the same facing area (section 6). Wording number 1 around facing sidewalls, with fins as the preferred form, would cover that. It would also move closer to R3 and R4 taken together, so number 1 is written here with fins.

**One invention or two.** The form asks for one invention. Structure (1 to 4, 7 to 9) and method (5, 6) are kept together because PDG2 needed both, but the method may have to be separated.

#### 10. Key dates

[TABLE]

#### 11. Outside the company

##### 11A. Disclosures, offers, sales and samples

| **Date**                                                         | **What and to whom**                                                                                                          | **Confidential?**                                               | **What it gave away**                                                                                                                                                                                     |
|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Between March and September 2025 (exact date not in our records) | Oulanka Silicon Oy. Cavity SOI wafers bought to our drawing 88-20417                                                          | Normal purchase terms. No NDA found. **To confirm**             | The starting wafer: 10 µm silicon over a 50 µm cavity. The drawing was not among our records, so whether it shows more is to be confirmed                                                                 |
| By 22 September 2025 (exact date not in our records)             | Collin Creek Microfab, Richardson, TX. Made the caps to our drawings and bonded them to PDG2 wafers W07 and W09               | Under MSA-2231. Confidentiality terms **to confirm**            | They handled the wafers before capping, when the plate, fins and tethers are visible under a microscope                                                                                                   |
| 12 November 2025                                                 | Ridgeline Process Systems, Chandler, AZ. Video call, four slides                                                              | Yes. NDA-2025-0311, mutual, effective 11 March 2025, five years | Block diagram, VG-310 and PDG2 response curves, target specifications, timing. No die pictures. That there are two gaps may have been said. How they are made was not                                     |
| **29 January 2026**                                              | Ridgeline. **Quote Q-26-00418**, 12 PDG2 evaluation sensors at \$1,450 each, \$17,400 in all                                  | Yes, same NDA                                                   | **First clear offer for sale**                                                                                                                                                                            |
| 5 February 2026                                                  | Ridgeline. PO 4500318872 received for all 12                                                                                  | Yes, same NDA                                                   | Sale agreed                                                                                                                                                                                               |
| 19 February 2026                                                 | Ridgeline. 12 sensors shipped (PS-88127) and invoiced                                                                         | Yes, same NDA. It bars reverse engineering and opening samples  | The parts themselves. The fins are under the bonded cap                                                                                                                                                   |
| 2 March 2026                                                     | Program committee of VSPC 2026 (Vacuum Sensing and Process Control Symposium). Abstract 137 submitted, accepted 27 March 2026 | Held in confidence until posted                                 | See next row                                                                                                                                                                                              |
| **Planned: 4 May 2026**                                          | VSPC 2026. **Abstract 137 posted on the public web site**                                                                     | **No. Public**                                                  | One heated plate, 50 µm face gaps, about 2 µm gaps between interleaved fins, one deep etch of a cavity SOI wafer, under 35 mW at 1000 Torr. Not the area split, the resist-protected etch or the variants |
| Planned: 9 June 2026, 10:40 AM                                   | VSPC 2026, Denver. Talk by Thomas Cruz, session T3                                                                            | No. Public                                                      | At least the abstract plus measured curves against a single-gap gauge                                                                                                                                     |
| Planned: after summer 2026                                       | Norbury Etch, Oregon. Asked for samples and was told after summer                                                             | No NDA mentioned. **Needs one first**                           | Nothing so far                                                                                                                                                                                            |
| Planned: Q2 2027                                                 | First VG-320 production shipments                                                                                             | No                                                              | Product on open sale                                                                                                                                                                                      |


… (the rest is in the original file)
