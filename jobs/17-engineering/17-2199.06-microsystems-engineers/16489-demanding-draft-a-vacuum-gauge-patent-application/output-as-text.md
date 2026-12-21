# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SR220\_application.docx

[Open the file](output/SR220_application.docx) · Word document, 53 KB

**DUAL-GAP THERMAL CONDUCTIVITY VACUUM GAUGE AND METHOD OF MAKING THE SAME**

#### **CROSS-REFERENCE TO RELATED APPLICATIONS**

**\[0001\]** This application claims the benefit of U.S. Provisional Patent Application No. 63/999,418, filed September 26, 2025.

#### **STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH OR DEVELOPMENT**

**\[0002\]** This invention was made with government support under Award Number DE-SC0099417 awarded by the U.S. Department of Energy. The government has certain rights in the invention.

#### **STATEMENT REGARDING PRIOR DISCLOSURES BY THE INVENTOR OR A JOINT INVENTOR**

**\[0003\]** An abstract titled “Keeping the slope level: a MEMS Pirani gauge with matched patches” was posted on the website of the Southeast Vacuum & Thin Film Symposium 2025 on November 10, 2025, and a talk on the same subject was given at the symposium in Knoxville, Tennessee on November 12, 2025. The abstract lists L. Romero, S. Estrada and P. Goldberg as authors and credits A. Price with the area-over-gap analysis.

#### **BACKGROUND**

##### *Technical Field*

**\[0004\]** This disclosure relates to micromachined vacuum gauges that determine gas pressure from heat lost by a heated plate through a gas, and to methods of making such gauges.

##### *Description of Related Art*

**\[0005\]** Thermal conductivity gauges, often called Pirani gauges, infer gas pressure from the heat that a warm element loses through the surrounding gas to a nearby heat sink. At low pressure the loss is proportional to pressure. At higher pressure the loss levels off and the gauge stops responding. The pressure at which the loss levels off rises as the distance between the warm element and the heat sink is reduced.

**\[0006\]** A micromachined gauge with a single gap reads well over one band of pressure. A small gap works at high pressure, but its low-pressure slope is small compared with its high-pressure swing. A large gap works at lower pressure and levels off early. Instrument makers have dealt with this by using two gauges, or by changing amplifier gain part way through a pump-down. Either approach can leave a seam in the reading. Users of vacuum furnaces that are backfilled with nitrogen, for example, want one reading from a few torr to atmosphere without a seam.

**\[0007\]** U.S. Patent Application Publication No. 2019/0999714 describes a sensor with a continuous membrane, free of apertures, over a heat sink having a mesa and a surrounding trench. International Publication No. WO 2008/199412 describes a hotplate held at a uniform spacing above a flat substrate and pierced by a regular grid of apertures over its whole face so that the plate can be released quickly.

#### **BRIEF SUMMARY**

**\[0008\]** In one aspect, a vacuum gauge has a single heated plate suspended over a cavity of two depths. A first region of the plate faces a pedestal across a first gap. A second region of the plate faces a recess around the pedestal across a larger second gap. A band of through-openings in the plate follows the edge of the pedestal. Each opening lies across the pedestal edge, and bridges of the plate between the openings hold the first and second regions at one temperature. The first and second regions are otherwise free of through-openings. The areas of the two regions are then set by the pattern of the plate and not by where the etched edge of the pedestal happens to fall.

**\[0009\]** In another aspect, the areas of the two regions are chosen in proportion to their gaps. The area of the first region divided by the first gap, divided by the area of the second region divided by the second gap, is a quotient Q. The gaps are those measured after the plate is released, not the etched depths. When Q is near 1 the two regions make similar contributions to the pressure response, at two different pressures, and the slope of conductance against the logarithm of pressure stays near its maximum over a wider span than when one region dominates.

**\[0010\]** In another aspect, a method of making such a gauge includes measuring a released gap on a monitor die, finding from that measurement the gaps to be expected in the gauge, and selecting the plan dimension of the pedestal so that Q, calculated with the expected released gaps, lies in a chosen range.

#### **BRIEF DESCRIPTION OF THE DRAWINGS**

**\[0011\]** FIG. 1 is a plan view of a sensor die of a vacuum gauge.

**\[0012\]** FIG. 2 is an enlarged plan view of a central portion of the sensing plate of FIG. 1, with the edge of the underlying pedestal shown in broken lines.

**\[0013\]** FIG. 3 is a sectional view of the sensing plate taken along line 3-3 of FIG. 1, not to scale.

**\[0014\]** FIG. 4 is a sectional view of the reference plate taken along line 4-4 of FIG. 1, not to scale.

**\[0015\]** FIG. 5A is an enlarged sectional view at the edge of the pedestal before the plate is released, and FIG. 5B is the same view after release, both not to scale.

**\[0016\]** FIG. 6 is a schematic diagram of a circuit for the gauge.

**\[0017\]** FIGS. 7A to 7F are sectional views showing steps in making the sensor die, not to scale.

**\[0018\]** FIG. 8 is a graph of measured conductance against nitrogen pressure for three dies.

**\[0019\]** FIG. 9 is a graph of normalized slope against nitrogen pressure for four dies.

**\[0020\]** FIG. 10 is a graph of measured flat span against the quotient Q.

**\[0021\]** FIG. 11 is a flow chart of a method of making the gauge.

#### **DETAILED DESCRIPTION**

##### *Overview and definitions*

**\[0022\]** Referring to FIGS. 1 to 3, a vacuum gauge includes a sensor die 10 having a base 12 of silicon. A cavity 14 is formed in the base 12. The floor of the cavity 14 has two levels. A pedestal 52 stands within the cavity 14, and a recess 54, deeper than the pedestal 52, surrounds the pedestal 52. A sensing plate 20 is suspended over the cavity 14 by tethers 22. A heater 24 on the plate 20 warms the whole plate and also serves as its thermometer.

**\[0023\]** The plate 20 has a first region 26 that faces the top of the pedestal 52 across a first gap g₁, and a second region 28 that faces the floor of the recess 54 across a second gap g₂. The second gap is larger than the first gap. Gas in both gaps carries heat from the one plate 20 to the one base 12 in parallel.

**\[0024\]** As used here, the “pedestal edge” 56 is the transition between the top of the pedestal 52 and the floor of the recess 54. It includes any sloping wall between them.

**\[0025\]** The gaps g₁ and g₂ are “released gaps.” A released gap is the distance from the underside of the plate to the cavity floor directly below it, measured with the plate released, at 25 °C, with the heater unpowered. Where a single value is given for a region it is the arithmetic mean of measurements at points spread over that region. In the examples, the mean for the first region was taken over five points (the center and four points toward the corners) and the mean for the second region over eight points. The measurements were made with a white-light interferometer with a correction applied for viewing through the silicon plate. A released gap generally differs from the corresponding etched depth, as explained below.

**\[0026\]** The area A₁ is the plan area of the first region 26, and the area A₂ is the plan area of the second region 28. Each excludes the through-openings 32. The bridges 34 between openings belong to neither region and are not counted in A₁ or A₂. Where a plate has no openings at the pedestal edge, A₁ is the plan area of the plate over the pedestal and A₂ is the plan area of the plate over the recess, both taken from the drawn pedestal dimension.

**\[0027\]** The quotient Q is defined as:

Q = (A₁ / g₁) / (A₂ / g₂)

##### *Sensor die*

**\[0028\]** FIG. 1 shows an example layout, called Rev C in the tables below. The sensing plate 20 is a square 600 µm on a side, cut from a layer of single-crystal silicon about 3 µm thick. The cavity 14 is 760 µm on a side. Four tethers 22, each about 12 µm wide and about 640 µm long along its center line, run alongside the plate 20 and join it to the surrounding frame of the base 12. The long, narrow shape of the tethers limits heat loss through them. In the tested dies the conductance at 0.01 Torr, which is mostly conduction along the tethers, was 37 to 40 µW/K. Bond pads 18 provide electrical connection. Leads from the heater along the tethers are not shown.

**\[0029\]** The heater 24 is a meandering titanium/platinum trace on a silicon nitride film 38 (FIG. 3) on the upper face of the plate 20. A resistance of about 900 ohms at 25 °C suits common bridge circuits. As shown in FIG. 2, the trace crosses one bridge 34 from the second region 28 to the first region 26, follows a path over the first region 26, and returns across another bridge 34.

**\[0030\]** In Rev C the pedestal 52 is drawn as a square 138 µm on a side centered under the plate 20. The pedestal may instead be round or have another outline, and it need not be at the center of the plate.

##### *Band of through-openings*

**\[0031\]** Referring to FIG. 2, a band 30 of through-openings 32 is cut in the plate 20 directly over the pedestal edge 56 and follows the pedestal edge around the pedestal. Each opening 32 lies across the pedestal edge 56 in plan view, with one side over the top of the pedestal and the other side over the recess. Neighboring openings are separated by the bridges 34. The bridges hold the first region 26 and the second region 28 at substantially one temperature and carry the heater trace.

**\[0032\]** An etched pedestal edge does not fall exactly where it is drawn. Etch bias moves it, and the wall is not vertical. The part of a plate over the sloping wall is at neither the first gap nor the second gap, so its contribution is not well known. When the pedestal is small, the uncertain strip is a large fraction of the first region. As shown in FIG. 5B, the openings 32 are made wider across the pedestal edge than the width w of the zone within which the pedestal edge 56, with its sloping wall, can fall. At each opening, the plate is then absent over the whole transition. The inner sides of the openings 32 set the boundary of the first region 26, and the outer sides set the boundary of the second region 28. Movement of the pedestal edge within the band has little effect on either area.

**\[0033\]** The openings are confined to the band 30. Apart from the band, the first region 26 and the second region 28 are solid, that is, free of through-openings. Openings elsewhere would remove area that is useful for sensing and would add edges whose effect is uncertain. Spaces between the outer periphery of the plate 20 and the tethers 22 or the frame are not through-openings in the plate.

**\[0034\]** In Rev C the openings 32 are 12 µm wide across the pedestal edge, extending 6 µm to each side of the drawn edge, and are up to 22 µm long along the edge. The bridges 34 are 6 µm wide. The first region 26 is therefore a square 126 µm on a side, and A₁ is 15,876 µm². The outer side of the band is a square 150 µm on a side, and A₂ is 337,500 µm². At each corner of the band, two openings meet to form an L-shaped opening 33, so that the band has sixteen separate openings and sixteen bridges. Outside each L-shaped opening a small solid corner portion 36, 8 µm by 12 µm, is joined to the second region 28. The openings lie over about 77 percent of the length of the drawn pedestal edge. The rest of the edge lies under the bridges and the corner portions. If the parts of the bridges and corner portions over the pedestal were counted in A₁, Q for Rev C would rise by about 4 percent. They are not counted in the values given here.

**\[0035\]** More generally the openings may be from 4 to 20 µm across the band and from 10 to 50 µm along it, with bridges 4 to 10 µm wide. The band may follow a square, round or other pedestal outline.

**\[0036\]** The effect of the band was measured on two groups of eight dies from the same wafers, all with a pedestal drawn 118 µm on a side and measuring from 114 to 122 µm after etching. The conductance of the first region was found at 1000 Torr after subtracting the contribution of the second region and normalizing out gap differences. Without the band, the mean was 189 µW/K with a standard deviation of 6.8 percent. With a band of openings 12 µm wide, the mean was 153 µW/K with a standard deviation of 1.5 percent. The lower mean reflects the smaller first region inside the band.

##### *Reference plate*

**\[0037\]** Referring to FIGS. 1 and 4, a reference plate 40 is formed beside the sensing plate 20. It is cut from the same silicon layer, carries the same films, has a reference heater 46 matching the heater 24, and has a band 48 of openings like the band 30. It lies over a second cavity 44 matching the cavity 14. Unlike the sensing plate, the reference plate 40 is joined to the base 12 by links 42 that are shorter and wider than the tethers 22, so that its temperature follows that of the base and changes much less with pressure than that of the sensing plate.

**\[0038\]** In Rev C there are four links 42, each 80 µm long and 150 µm wide. Taking the thermal conductivity of silicon as 148 W/(m·K), the calculated conductance of the four links is about 3.3 mW/K. This is more than eighty times the conductance measured at 0.01 Torr for the tethered sensing plate. The broken lines in FIG. 4 mark the ends of the links.

**\[0039\]** Because the reference plate sees the same film stress and carries the same kind of trace as the sensing plate, it is a closer match to the sensing plate than a resistor placed on the bulk of the base would be.

##### *Circuit and operation*

**\[0040\]** FIG. 6 shows one circuit 60. A bridge circuit 62 has a first branch with a fixed resistor 64 in series with the heater 24, joined at a node A, and a second branch with a fixed resistor 66 in series with the reference heater 46 and an offset resistor 68, joined at a node B. The output of the bridge circuit is the voltage between the nodes A and B. The heater 24 and the reference heater 46 are on the same side of their branches. A fractional resistance change common to both, such as one caused by a change in the temperature of the base, moves the nodes A and B together and largely cancels at the bridge output.

**\[0041\]** An amplifier 70 senses the voltage between the nodes A and B and drives the top of the bridge circuit 62. When the sensing plate is too cool, the resistance of the heater 24 is low, node A falls below node B, and the amplifier raises the drive. With the fixed resistors 64 and 66 equal, the circuit settles where the resistance of the heater 24 exceeds that of the reference heater 46 by the value of the offset resistor 68, which holds the plate 20 at a constant temperature above the base 12, for example 40 K. A converter 72 receives the bridge drive voltage and the voltage at the node A, from which it finds the current in and the power of the heater 24. The power divided by the temperature difference is the total conductance G. The converter 72 finds the pressure P from G using a stored calibration and provides it as an output.

**\[0042\]** Other circuits may be used, including digital control loops and constant-current operation, so long as an output representing pressure is obtained from the heat lost by the plate.

##### *Choice of areas*

**\[0043\]** The total conductance can be written as the sum of a fixed part G_(S) for the tethers and radiation and one term for each region:

G(P) = G_(S) + Σ_(i=1,2) k (A_(i) / g_(i)) / \[1 + c / (P g_(i))\]

**\[0044\]** where k is the thermal conductivity of the gas and c is a constant for the gas and surfaces. A least-squares fit of this expression to 35 nitrogen sweeps described below gave k = 0.0260 W/(m·K) and c = 195 Torr·µm, with a root-mean-square residual of 0.23 percent of G. This expression is offered to explain the observed behavior and to assist design. The claims are not limited by it.

**\[0045\]** At high pressure each region approaches its limiting conductance k A_(i)/g_(i). On a logarithmic pressure axis, the slope of each term is a single hump centered at P = c/g_(i), with a height proportional to A_(i)/g_(i). For g₁ = 1.4 µm and g₂ = 30.4 µm the two humps are centered near 140 Torr and 6.4 Torr.

**\[0046\]** If A₁/g₁ is much larger than A₂/g₂, the hump of the first region is so much taller that the hump of the second region is lost and the gauge behaves much like a gauge with one small gap. This is the case when the two areas are equal, because the first gap is much smaller than the second. If A₁/g₁ is much smaller than A₂/g₂, the second region dominates instead. If the two values are similar, so that Q is near 1, the humps have similar heights, stand side by side, and add to a slope that is near its maximum over a wide range of pressure. Making Q near 1 means making the ratio of areas A₁/A₂ close to the ratio of gaps g₁/g₂, so the first region is much smaller than the second.

**\[0047\]** The distance between the humps in decades of pressure is log₁₀(g₂/g₁). If g₂/g₁ is too small the humps overlap and little span is gained. If it is too large a dip can form between them. The gap ratio therefore has an effect, but it does not by itself give a wide span. Designs A, B and C described below were etched to the same depths of 1.0 µm and 30 µm, yet gave spans from 1.35 to 2.13 decades.

##### *Released gap and lift*

**\[0048\]** Referring to FIG. 5A, the shallow and deep etches give etched depths d₁ over the pedestal and d₂ over the recess. When the plate is released (FIG. 5B), stress in its films and tethers lifts it by an amount L, shown from the broken line that marks the unreleased position of its underside. In the tested dies, apart from one die with a tilted plate described below, the lift ranged from about 0.2 to 1.0 µm, and the lift over the pedestal and the lift over the recess on one die agreed within 0.04 µm. To a good approximation g₁ = d₁ + L and g₂ = d₂ + L.

**\[0049\]** The lift matters much more to the first gap than to the second. With d₁ = 1.0 µm and d₂ = 30 µm, a lift of 0.45 µm raises g₁ by 45 percent and g₂ by 1.5 percent. If Q is worked out from etched depths, the first region will be drawn too small. For a 600 µm plate with a 12 µm band and Q = 1, the first region is about 107 µm on a side using 1.0 µm and 30 µm, but about 126 µm on a side using 1.45 µm and 30.45 µm. The second value was used for Rev C. The lift depends on the films and the process. The film processing differed between lots, and the lift differed with it. The gauge can be made with any lift that is known, by drawing the pedestal and openings for the gaps that will actually result.

##### *Making the gauge*

**\[0050\]** FIGS. 7A to 7F show one way to make the sensor die 10. The cavity 14 and the second cavity 44 are formed together, and the cavity 14 is shown. In FIG. 7A, a shallow cavity 92 is etched to the depth d₁ in a silicon handle wafer 80 by reactive ion etching. In FIG. 7B, the recess 54 is etched by deep reactive ion etching through a second mask 90 that protects the pedestal 52. The second mask is then removed. In FIG. 7C, a silicon-on-insulator wafer 82, having a handle 84, a buried oxide 86 and a device layer 88, is fusion bonded with its device layer facing the cavity. In FIG. 7D, the handle 84 and the buried oxide 86 have been removed, leaving the device layer 88 over the cavity. In FIG. 7E, the silicon nitride film 38 is deposited and a titanium/platinum layer is patterned on it to form the heater 24 and the reference heater 46. In FIG. 7F, the outline of the plate 20, the tethers 22 and the openings 32 are cut together by deep reactive ion etching. This also frees the plate, which lifts. The reference plate 40 and its links 42 are cut in the same step.

**\[0051\]** FIG. 11 shows a method of selecting the dimensions. In step 102, etched depths d₁ and d₂ are selected. In step 104, a monitor die is made by the fabrication process to be used for the gauge, and its plate is released. In step 106, the released gap between the plate and the cavity floor of the monitor die is measured, for example at several points in each region, and the lift L is found as the difference between the released gap and the etched depth. In step 108, the expected released gaps of the gauge are found by adding L to d₁ and d₂. In step 110, the plan dimensions of the pedestal 52 and, where used, of the openings 32 are selected so that Q, calculated with the expected released gaps, falls in the chosen range. In step 112, the gauge is made by the same process with the selected dimensions. The etched depths of the monitor die need not be those of the gauge, because the lift is added to whatever depths are chosen.

##### *Measurements*

**\[0052\]** Dies were tested in dry nitrogen from 0.01 to 1000 Torr (about 1.3 Pa to 133 kPa) at eight pressures per decade, with the plate held 40 K above a base at 25 °C and a wait of 60 seconds at each point. Capacitance manometers of 10 Torr and 1000 Torr full scale were the pressure reference. G was the heater power divided by 40 K. No measurements below 0.01 Torr are reported here.

**\[0053\]** The slope at each point i was calculated as:

S(i) = \[G(i+1) − G(i−1)\] / \[log₁₀ P(i+1) − log₁₀ P(i−1)\]

**\[0054\]** The “flat span” is found by starting at the largest S and moving outward in both directions until S falls below 60 percent of that largest value, interpolating linearly between points for each crossing. The flat span is the distance between the two crossings in decades of pressure. Over the flat span, readout electronics can work at one gain setting.

**\[0055\]** Table 1 lists the designs. Every sensing plate was 600 µm square. Dies with the band had openings 12 µm wide centered on the drawn pedestal edge, so that A₁ = (s − 12)² and A₂ = 600² − (s + 12)² in µm², where s is the drawn side of the pedestal in µm. Dies without the band had solid plates, with A₁ = s² and A₂ = 600² − s². Design S1 is a control with a single gap.

**Table 1. Designs (drawn dimensions)**

| **Design** | **Pedestal side s (µm)** | **Etched depth d₁ (µm)** | **Etched depth d₂ (µm)** |
|------------|--------------------------|--------------------------|--------------------------|
| S1         | none                     | 1.0                      | none                     |
| A          | 424                      | 1.0                      | 30                       |
| B          | 260                      | 1.0                      | 30                       |
| C          | 118                      | 1.0                      | 30                       |
| D          | 150                      | 1.0                      | 30                       |
| E          | 188                      | 1.5                      | 30                       |
| F          | 160                      | 1.0                      | 20                       |
| G          | 130                      | 1.0                      | 40                       |
| H          | 182                      | 1.0                      | 30                       |
| J          | 108                      | 1.0                      | 30                       |
| K          | 215                      | 1.0                      | 30                       |
| Rev C      | 138                      | 1.0                      | 30                       |

**\[0056\]** Table 2 gives the result for every die of the first four lots that was mounted and swept, together with four Rev C dies of a fifth lot. The areas are drawn areas and the gaps are measured released gaps.

**Table 2. Measured dies (nitrogen, 40 K)**

| **Die** | **Design** | **Band** | **A₁ (µm²)** | **A₂ (µm²)** | **g₁ (µm)** | **g₂ (µm)** | **g₂/g₁** | **Q** | **Flat span (decades)** |
|---------|------------|----------|--------------|--------------|-------------|-------------|-----------|-------|-------------------------|
| L1-01   | S1         | N        | 360,000      | –            | 1.93        | –           | –         | –     | 1.31                    |
| L1-02   | A          | N        | 179,776      | 180,224      | 1.97        | 31.0        | 15.7      | 15.66 | 1.35                    |
| L1-03   | A          | N        | 179,776      | 180,224      | 1.87        | 30.9        | 16.5      | 16.44 | 1.35                    |
| L1-04   | B          | N        | 67,600       | 292,400      | 1.90        | 30.9        | 16.2      | 3.75  | 1.54                    |
| L1-05   | B          | N        | 67,600       | 292,400      | 2.01        | 31.0        | 15.4      | 3.56  | 1.56                    |
| L1-06   | C          | N        | 13,924       | 346,076      | 1.90        | 30.9        | 16.2      | 0.65  | 2.10                    |
| L1-07   | C          | N        | 13,924       | 346,076      | 1.99        | 31.0        | 15.6      | 0.63  | 2.07                    |
| L2-01   | B          | Y        | 61,504       | 286,016      | 1.72        | 30.7        | 17.9      | 3.85  | 1.51                    |
| L2-02   | B          | Y        | 61,504       | 286,016      | 1.81        | 30.8        | 17.0      | 3.67  | 1.54                    |
| L2-03   | C          | Y        | 11,236       | 343,100      | 1.71        | 30.7        | 17.9      | 0.59  | 2.07                    |
| L2-04   | C          | Y        | 11,236       | 343,100      | 1.79        | 30.8        | 17.2      | 0.56  | 2.03                    |
| L2-05   | C          | Y        | 11,236       | 343,100      | 1.63        | 30.6        | 18.7      | 0.61  | 2.13                    |
| L2-06   | E          | Y        | 30,976       | 320,000      | 2.28        | 30.8        | 13.5      | 1.31  | 2.08                    |
| L2-07   | E          | Y        | 30,976       | 320,000      | 2.20        | 30.7        | 13.9      | 1.35  | 2.09                    |
| L3-01   | C          | Y        | 11,236       | 343,100      | 1.65        | 30.7        | 18.6      | 0.61  | 2.11                    |
| L3-02   | D          | Y        | 19,044       | 333,756      | 1.69        | 30.7        | 18.1      | 1.03  | 2.34                    |
| L3-03   | D          | Y        | 19,044       | 333,756      | 1.57        | 30.6        | 19.5      | 1.11  | 2.36                    |
| L3-04   | F          | Y        | 21,904       | 330,416      | 1.01        | 20.6        | 20.4      | 1.35  | see text                |
| L3-05   | G          | Y        | 13,924       | 339,836      | 1.70        | 40.7        | 23.9      | 0.98  | 2.52                    |
| L3-06   | H          | Y        | 28,900       | 322,364      | 1.60        | 30.6        | 19.1      | 1.71  | 2.10                    |
| L3-07   | H          | Y        | 28,900       | 322,364      | 1.73        | 30.7        | 17.8      | 1.60  | 2.11                    |
| L3-08   | J          | Y        | 9,216        | 345,600      | 1.67        | 30.6        | 18.4      | 0.49  | 1.95                    |
| L3-09   | F          | Y        | 21,904       | 330,416      | 1.75        | 20.8        | 11.8      | 0.78  | 2.01                    |
| L3-10   | K          | Y        | 41,209       | 308,471      | 1.65        | 30.6        | 18.6      | 2.49  | 1.76                    |
| L4-01   | Rev C      | Y        | 15,876       | 337,500      | 1.40        | 30.4        | 21.7      | 1.02  | 2.47                    |
| L4-02   | Rev C      | Y        | 15,876       | 337,500      | 1.46        | 30.5        | 20.8      | 0.98  | 2.44                    |
| L4-03   | D          | Y        | 19,044       | 333,756      | 1.40        | 30.4        | 21.7      | 1.24  | 2.37                    |
| L4-04   | D          | Y        | 19,044       | 333,756      | 1.49        | 30.5        | 20.5      | 1.17  | 2.37                    |
| L4-05   | F          | Y        | 21,904       | 330,416      | 1.44        | 20.4        | 14.2      | 0.94  | 2.18                    |
| L4-06   | G          | Y        | 13,924       | 339,836      | 1.38        | 40.4        | 29.3      | 1.20  | 2.55                    |
| L4-07   | H          | Y        | 28,900       | 322,364      | 1.45        | 30.4        | 20.9      | 1.88  | 2.05                    |
| L4-08   | J          | Y        | 9,216        | 345,600      | 1.43        | 30.4        | 21.3      | 0.57  | 2.12                    |
| P5-01   | Rev C      | Y        | 15,876       | 337,500      | 1.43        | 30.4        | 21.4      | 1.00  | 2.46                    |
| P5-08   | Rev C      | Y        | 15,876       | 337,500      | 1.21        | 30.2        | 24.9      | 1.17  | 2.49                    |
| P5-10   | Rev C      | Y        | 15,876       | 337,500      | 1.74        | 30.7        | 17.7      | 0.83  | 2.27                    |
| P5-13   | Rev C      | Y        | 15,876       | 337,500      | 1.40        | 30.4        | 21.7      | 1.02  | 2.47                    |

**\[0057\]** FIG. 8 shows the measured conductance of die L1-02 (curve 120, design A, Q = 15.7), die L1-04 (curve 122, design B, Q = 3.75) and die L4-01 (curve 124, Rev C, Q = 1.02). FIG. 9 shows the slope, divided by its maximum, of die L1-02 (curve 120), die L3-10 (curve 126, design K, Q = 2.49), die L4-01 (curve 124) and the single-gap die L1-01 (curve 128). With equal areas (curve 120) the slope is nearly that of the single-gap die. With Q near 1 (curve 124) the slope has two humps of similar height, and the flat span runs from about 1.8 Torr to about 520 Torr.

**\[0058\]** FIG. 10 plots flat span against Q for the 35 dies of Table 2 that have two gaps. Filled circles are dies with the band, open squares are dies without it, and the cross 130 is die L3-04. Line 136 marks a flat span of 2.0 decades. Lines 132 and 134 mark Q = 0.6 and Q = 1.4. Setting die L3-04 aside, all 26 dies with Q from 0.56 to 1.88 had a flat span of at least 2.0 decades. The die with Q = 0.49 gave 1.95 decades, the die with Q = 2.49 gave 1.76 decades, and dies with Q above 3.5 gave 1.35 to 1.56 decades. The single-gap control gave 1.31 decades. All 20 dies with Q from 0.6 to 1.4 gave 2.01 to 2.55 decades, and the 16 of these with g₂/g₁ of at least 15 gave 2.07 to 2.55 decades.

**\[0059\]** In die L3-04, one corner of the first region rested on the pedestal. The gap measured near that corner was 0.05 µm and that near the opposite corner was 2.06 µm. The mean of the five points gives Q = 1.35, but the plate was neither parallel to nor clear of the pedestal. Its slope was still above 60 percent of its maximum at the upper end of the sweep, so a flat span could not be found. The slope had stayed above that level for about 1.75 decades when the data ended. This die shows that a mean gap is meaningful for a plate that is suspended clear of the cavity floor. In the other dies, the points measured in the first region differed from one another by no more than about 5 percent of their mean.

**\[0060\]** Table 3 gives flat spans calculated, not measured, from the expression and fitted constants above for g₁ = 1.4 µm. For each measured die, the calculated flat span is within 0.02 decade of the measured value.

**Table 3. Calculated flat span (decades)**

| **g₂/g₁** | **Q = 0.5** | **Q = 0.6** | **Q = 0.8** | **Q = 1** | **Q = 1.25** | **Q = 1.4** | **Q = 1.9** |
|-----------|-------------|-------------|-------------|-----------|--------------|-------------|-------------|
| 10        | 1.76        | 1.84        | 1.93        | 1.95      | 1.93         | 1.90        | 1.78        |
| 15        | 1.90        | 2.01        | 2.16        | 2.23      | 2.16         | 2.11        | 1.93        |
| 20        | 1.98        | 2.14        | 2.32        | 2.42      | 2.32         | 2.25        | 2.03        |
| 30        | 2.05        | 2.30        | 2.53        | 2.66      | 2.54         | 2.46        | 2.14        |
| 40        | 1.94        | 2.42        | 2.68        | 2.82      | 2.68         | 2.59        | 2.18        |

**\[0061\]** Suitable ranges for Q include 0.55 to 1.9, 0.6 to 1.4, and 0.8 to 1.25. The gap ratio g₂/g₁ may be from 10 to 40, and in some examples is from 15 to 40, for which the calculated flat span is at least 2.0 decades for every Q from 0.6 to 1.4. The first gap may be from 1.0 to 2.5 µm and the second gap from 20 to 45 µm. The area A₁ may be from 3 to 10 percent of the area A₂. Any of the values in Table 2 may serve as an end point of a range.

**\[0062\]** Table 4 lists fourteen Rev C dies from one lot, whose released gaps were mapped. Q ranged from 0.83 to 1.17 and the gap ratio from 17.7 to 24.9. Four of these dies were swept and gave flat spans of 2.27 to 2.49 decades.

**Table 4. Rev C dies of one lot**

| **Die** | **g₁ (µm)** | **g₂ (µm)** | **g₂/g₁** | **Q** | **Flat span (decades)** |
|---------|-------------|-------------|-----------|-------|-------------------------|
| P5-01   | 1.43        | 30.4        | 21.4      | 1.00  | 2.46                    |
| P5-02   | 1.36        | 30.4        | 22.3      | 1.05  | not swept               |
| P5-03   | 1.52        | 30.5        | 20.1      | 0.95  | not swept               |
| P5-04   | 1.28        | 30.3        | 23.7      | 1.11  | not swept               |
| P5-05   | 1.47        | 30.5        | 20.7      | 0.97  | not swept               |
| P5-06   | 1.60        | 30.6        | 19.1      | 0.90  | not swept               |
| P5-07   | 1.40        | 30.4        | 21.7      | 1.02  | not swept               |
| P5-08   | 1.21        | 30.2        | 24.9      | 1.17  | 2.49                    |
| P5-09   | 1.55        | 30.6        | 19.8      | 0.93  | not swept               |
| P5-10   | 1.74        | 30.7        | 17.7      | 0.83  | 2.27                    |
| P5-11   | 1.33        | 30.3        | 22.8      | 1.07  | not swept               |
| P5-12   | 1.45        | 30.4        | 21.0      | 0.99  | not swept               |
| P5-13   | 1.40        | 30.4        | 21.7      | 1.02  | 2.47                    |
| P5-14   | 1.66        | 30.7        | 18.5      | 0.87  | not swept               |

**\[0063\]** The measurements reported here are in nitrogen. For other gases the conductance is expected to scale at high pressure with the thermal conductivity of the gas. Calculated from bulk conductivity, the conductance in argon is expected to be about 0.68 times, and in helium about 5.8 times, that in nitrogen. The pressures at which the two regions level off are also expected to shift, notably in helium. A calibration for each gas can be stored in the converter 72.

##### *Variations*

**\[0064\]** The band 30 and the choice of Q may be used together, as in Rev C, or separately. Designs with and without the band reached a flat span above 2.0 decades when Q was suitable, and the band fixes the areas of the two regions whatever value of Q is chosen. The reference plate may be used with either or both.

**\[0065\]** The base and plate may be made of other materials suited to micromachining, and the heater may be another metal with a known temperature coefficient of resistance. A separate thermometer trace may be used with the heater. The sensor die may be mounted in a gauge head having a vacuum flange, for example a KF16 flange.

**\[0066\]** Features described with one example may be combined with those of another unless they conflict. The examples are illustrative, and the scope of protection is defined by the claims. “From X to Y” includes the end points.

#### **CLAIMS**

What is claimed is:

1\. A thermal conductivity vacuum gauge comprising:

> a base having a cavity, the cavity including a pedestal and a recess that surrounds the pedestal and is deeper than the pedestal, a pedestal edge lying between a top of the pedestal and a floor of the recess;
>
> a plate suspended over the cavity by tethers, the plate having a first region that faces the pedestal across a first gap and a second region that faces the recess across a second gap larger than the first gap;
>
> a heater carried by the plate and arranged to heat the first region and the second region together;
>
> a band of through-openings in the plate, the band following the pedestal edge around the pedestal, each of the through-openings lying across the pedestal edge in plan view, and neighboring ones of the through-openings being separated by bridges of the plate that join the first region to the second region,
>
> wherein, apart from the band, the first region and the second region are free of through-openings; and
>
> a circuit connected to the heater and configured to produce an output representing gas pressure from heat lost by the plate.

2\. The vacuum gauge of claim 1, wherein the pedestal edge includes a sloping wall, and wherein, at each of the through-openings, the sloping wall lies wholly between an inner side of the through-opening that bounds the first region and an outer side of the through-opening that bounds the second region.

3\. The vacuum gauge of claim 1, wherein each of the through-openings is from 4 µm to 20 µm wide across the pedestal edge, and each of the bridges is from 4 µm to 10 µm wide.

4\. The vacuum gauge of claim 1, wherein the heater comprises a metal trace that crosses from the second region to the first region on one of the bridges.

5\. The vacuum gauge of claim 1, further comprising a reference plate suspended over a second cavity in the base and carrying a reference heater, the reference plate being joined to the base by links that are shorter and wider than the tethers,

> wherein the circuit comprises a bridge circuit in which the heater and the reference heater are connected such that a resistance change common to the heater and the reference heater cancels at an output of the bridge circuit.

6\. The vacuum gauge of claim 1, wherein a ratio of the second gap to the first gap is from 10 to 40.

7\. The vacuum gauge of claim 1, wherein the circuit is configured to hold the plate at a constant temperature difference above the base and to determine the gas pressure from a power of the heater divided by the temperature difference.

8\. A thermal conductivity vacuum gauge comprising:

> a base having a cavity, the cavity including a pedestal and a recess that surrounds the pedestal and is deeper than the pedestal;
>
> a plate suspended over the cavity clear of the pedestal and of the recess, the plate having a first region of plan area A₁ that faces the pedestal across a first gap g₁ and a second region of plan area A₂ that faces the recess across a second gap g₂;
>
> a heater carried by the plate and arranged to heat the first region and the second region together; and
>
> a circuit connected to the heater and configured to produce an output representing gas pressure from heat lost by the plate;
>
> wherein g₁ is a mean distance between the plate and the pedestal over the first region, and g₂ is a mean distance between the plate and the recess over the second region, each measured with the plate released and at 25 °C with the heater unpowered;
>
> wherein A₁ and A₂ each exclude any through-opening in the plate and any bridge of the plate between through-openings;
>
> wherein a ratio g₂/g₁ is from 15 to 40; and
>
> wherein a quotient (A₁/g₁)/(A₂/g₂) is from 0.6 to 1.4.

9\. The vacuum gauge of claim 8, wherein the quotient is from 0.8 to 1.25.

10\. The vacuum gauge of claim 8, wherein g₁ is from 1.0 µm to 2.5 µm and g₂ is from 20 µm to 45 µm.

11\. The vacuum gauge of claim 8, wherein A₁ is from 3 percent to 10 percent of A₂.


… (the rest is in the original file)

## SR220\_cover\_memo.docx

[Open the file](output/SR220_cover_memo.docx) · Word document, 44 KB

**MEMO: SR-220 application**

To: Betty Bradley, Bradley Patent Law PLLC Copy: Logan Romero From: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
September 2026. With: SR220_application.docx (18 claims, 3 independent) and SR220_drawings.pdf (11 sheets, FIGS. 1 to 11)

**Please file by Friday, September 25. The last safe day is Monday, September 28, 2026.** The draft is complete, but four things need you first: an unsigned co-inventor, a wrong report to DOE, the German filing decision, and a Kestrel publication whose claims appear to cover our own product. The legal points below are my reading of the facts, for you to confirm.

#### 1. Decide or fix before filing

|     | **Issue**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | **What is needed**                                                                                                                                                                                                            |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Ashley Price is an inventor and has signed nothing.** She worked out the area-over-gap rule in claims 8 to 18. Her offer letter is silent on inventions. Unassigned, she could license Kestrel.                                                                                                                                                                                                                                                                                         | Assignment and declaration from her now. Beverly James has her cell number and an Asheville address.                                                                                                                          |
| 2   | **DOE.** The provisional says “not applicable” and the May 26, 2026 final report says inventions “none.” Both are wrong (section 2). The application carries the government-interest statement for Award DE-SC0099417.                                                                                                                                                                                                                                                                    | Correct the report, disclose the invention, and deal with election of title, whose timing can be tied to the U.S. bar date. Check whether any DOE deadline has passed.                                                        |
| 3   | **Germany.** Our own abstract went online November 10, 2025. Claims 8 to 18 are not in the provisional, so I believe they are lost in Europe. Claims 1 to 7 are in it and can still go.                                                                                                                                                                                                                                                                                                   | Logan to decide now. A PCT, EP or German filing that claims the provisional is due by September 28.                                                                                                                           |
| 4   | **Kestrel’s published claims 1 and 2 appear to read on Rev C:** mesa, trench, heated membrane, second gap at least 5 times (claim 2: 10 to 25 times) the first. Rev C measures 17.7 to 24.9. Claims 3 and 4 do not fit (our pedestal is 5% of the plate, and we have openings).                                                                                                                                                                                                           | Find out whether US 2019/0999714 or any German or EP relative was granted. This is about our right to sell, and filing does not fix it.                                                                                       |
| 5   | **Frank Lawson’s anneal (SB-7) is not in the claims or the text,** although Logan asked for it. It is Frank’s conception. Claiming it gives Ocoee an equal undivided interest in the whole patent, with freedom to license anyone (foundry agreement 7.4). Disclosing it needs Ocoee’s written consent on 30 days’ notice with the text attached (5.3), which runs past September 28. The design does not need it: design D gave 2.34 and 2.36 decades without it, 2.37 and 2.37 with it. | Agree to leave it out. Best mode is your call: shipped Rev C dies use SB-7, and the text says only that film processing differed between lots. The process steps in the text are the generic ones already in the provisional. |
| 6   | **Disclosure to the Patent Office.** Logan’s August 24 list is not complete.                                                                                                                                                                                                                                                                                                                                                                                                              | Add to Kestrel, Dunmore and Rostock: our symposium abstract, quote SRI-Q-25-117 and PO 70332.                                                                                                                                 |
| 7   | **Reference-plate wiring.** The provisional says the two plates sit in “opposite arms” of the bridge. In strict usage that means diagonal arms, where common drift adds. I wrote what the provisional says it achieves: a common change cancels. I had no schematic, so the circuit details in FIG. 6 are mine.                                                                                                                                                                           | Samir Estrada to check FIG. 6 and claims 5, 7 and 13 against the shipped electronics. There are no drift data in the file, and the application claims no drift result.                                                        |

#### 2. Inventors

I recommend naming **Logan Romero, Samir Estrada and Ashley Price**. The provisional named Romero and Estrada only.

| **Person**           | **Contribution and record**                                                                                                                                                                                                                                                                    | **Claims**               | **Inventor?**                |
|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|------------------------------|
| Logan Romero         | One heated plate over two gaps; blind reference plate (NB-014 p.12, Mar 18, 2025)                                                                                                                                                                                                              | 1 to 18                  | Yes. Agreement signed.       |
| Samir Estrada        | Band of openings over the pedestal edge, plate otherwise solid (NB-014 p.21, May 6, 2025); Rev C layout; monitor-die mapping (NB-017 p.71, Jan 22, 2026)                                                                                                                                       | 1 to 7, 12, 13, 14 to 18 | Yes. Agreement signed.       |
| Ashley Price (co-op) | Make area/gap equal for both patches, using measured gaps and not etched depths (NB-017 p.52, Oct 2, 2025). Samir “had not looked at it this way.” The Rev C page says “redone per A. Price p. 52,” and the abstract credits her. Logan calls it “just arithmetic”; the record says otherwise. | 8 to 18                  | Yes. **No agreement.**       |
| Peggy Goldberg       | Ran every sweep; wrote down the flat-span calculation (p.47); first recorded the lift after release (NB-014 p.34, July 29, 2025). Valuable testing, but I see no claimed idea that began with her. Please ask her about claims 14 and 17, which measure that lift.                             | None                     | No, though Logan listed her. |
| Frank Lawson (Ocoee) | Widened slots from 8 to 12 µm for a foundry design rule (“no change to the idea”). SB-7 is his and is not claimed.                                                                                                                                                                             | None                     | No, as claimed.              |

**DOE reach.** The award began June 30, 2025. The two-gap plate and the band were conceived earlier on overhead but were first built in lots 1 and 2, charged to the award. The area rule was conceived on award time (26417-T2). So I treat all 18 claims as covered.

#### 3. Dates that matter

| **Date**     | **Event**                                                                   | **Effect**                                                                                                                                                         |
|--------------|-----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sep 26, 2025 | Provisional 63/999,418 filed                                                | 12 months ends Saturday, Sep 26, 2026, so **Monday, Sep 28, 2026**                                                                                                 |
| Oct 21, 2025 | Quote to Sequatchie: 40 Rev C heads at \$385, “matched patches” (PO Oct 30) | On-sale date for claims 8 to 18. **U.S. bar Oct 21, 2026.** An Oct 6, 2025 email teases the product with no price or terms; if you count it, Oct 6, 2026           |
| Nov 10, 2025 | Abstract online, open access (talk Nov 12, about 60 people)                 | Discloses the area rule, slots and blind plate. U.S. grace to Nov 10, 2026; none in Europe. A German attendee photographed every slide; I found no link to Rostock |
| Mar 11, 2026 | Rostock paper online (received Dec 4, 2025)                                 | After the provisional, before this filing                                                                                                                          |

#### 4. The claims against the provisional and the references

**Q is the key number.** It is the near patch’s area over its gap, divided by the far patch’s area over its gap: Q = (A₁/g₁)/(A₂/g₂). Q of 1 means matched patches. “Released” gaps are measured after the plate is freed. The plate then lifts, so they are larger than the etched depths.

| **Claim** | **What it covers**                                              | **Provisional support**                     | **Date**     | **Against the references**                                                                                                                                                                                                                                                                                          | **Rev C**                               |
|-----------|-----------------------------------------------------------------|---------------------------------------------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| **1**     | Band of openings over the pedestal edge; plate otherwise solid  | ¶5, 8, 12, 13; cl. 2                        | Sep 26, 2025 | **Kestrel:** two gaps, but membrane “without apertures,” and calls the edge flank negligible. **Dunmore:** openings over the whole face, flat floor, one gap; says no region should be left unpierced. **Rostock:** shows this structure, but is later than the provisional. If that date is lost, it meets claim 1 | Yes                                     |
| 2         | Sloping wall falls inside each opening                          | ¶12                                         | same         | Kestrel mentions the flank and neglects it. Dunmore has no step. Rostock does not discuss it                                                                                                                                                                                                                        | Yes: ±6 µm, against 3 to 4 µm of wander |
| 3         | Openings 4 to 20 µm, bridges 4 to 10 µm                         | ¶13                                         | same         | Rostock slots 8 µm (later)                                                                                                                                                                                                                                                                                          | 12 and 6 µm                             |
| 4         | Heater trace crosses a bridge                                   | ¶12                                         | same         | Not in Kestrel or Dunmore                                                                                                                                                                                                                                                                                           | Yes                                     |
| 5         | Reference plate on short, wide links, in the bridge circuit     | ¶15; cl. 3                                  | same         | Kestrel and Dunmore use a resistor on the substrate. Rostock only says an on-chip reference would help                                                                                                                                                                                                              | Plate yes; circuit to check             |
| 6         | Gap ratio 10 to 40                                              | ¶6; cl. 1                                   | same         | Kestrel has the ratio. Rests on claim 1                                                                                                                                                                                                                                                                             | 17.7 to 24.9                            |
| 7         | Constant temperature; power over temperature difference         | ¶16                                         | same         | Known operation. Rests on claim 1                                                                                                                                                                                                                                                                                   | To check                                |
| **8**     | Q from 0.6 to 1.4; gap ratio 15 to 40; plate clear of the floor | **None.** ¶10 says areas are “not critical” | Filing date  | **Kestrel Ex. 4:** Q 0.52, outside but near; “not recommended.” **Rostock device 2:** Q 1.52, ratio 12.2, outside on both. **Dunmore:** one gap                                                                                                                                                                     | Q 0.83 to 1.17                          |
| 9         | Q from 0.8 to 1.25                                              | None                                        | same         | Wider margin from both                                                                                                                                                                                                                                                                                              | Yes                                     |
| 10        | Gaps 1.0 to 2.5 µm and 20 to 45 µm                              | None (etched depths only, ¶9)               | same         | Ranges overlap Kestrel and Rostock. Rests on claim 8                                                                                                                                                                                                                                                                | 1.21 to 1.74; 30.2 to 30.7              |
| 11        | A₁ is 3 to 10% of A₂                                            | None                                        | same         | Kestrel Ex. 4 2.6%, Ex. 1 to 3 19% and up; Rostock 12% and 32%                                                                                                                                                                                                                                                      | 4.7%                                    |
| 12, 13    | Claim 8 with the band; then the reference plate                 | Combination: none                           | same         | As claims 1, 5 and 8, but with the later date, so Rostock’s slots count                                                                                                                                                                                                                                             | Yes; circuit to check                   |
| **14**    | Method: measure lift on a monitor die, size the pedestal for Q  | None                                        | same         | Kestrel notes a 0.5 µm lift but does not size the mesa from it. Rostock measures gaps and gives no sizing rule                                                                                                                                                                                                      | Design followed Q; confirm monitor step |
| 15 to 18  | Q 0.8 to 1.25; band; several points; process steps (¶11)        | None as a whole                             | same         | Rest on claim 14                                                                                                                                                                                                                                                                                                    | As claim 14                             |

**Main risk for claims 8 to 18 is obviousness.** Kestrel Example 4 and Rostock device 2 sit on either side of our range, so an examiner may call the pedestal size routine tuning. The answers: Kestrel varied the mesa for output and contact risk, Rostock did no systematic study, neither names an optimum, and our measured spans peak near Q = 1. Our November abstract came before the Rostock paper and may remove it as a reference. But the abstract says only “about the same” and, for one die, “within about a third.” Whether that reaches 1.52 is arguable, so I kept the claims off 1.52. The abstract’s author list has Goldberg and not Price, so you may need a declaration.

**Rev C is covered.** All 14 mapped lot 5 dies and both lot 4 dies have Q from 0.83 to 1.17 and fall in claims 8 to 11. Rev C stays in claim 8 for any lift from 0.01 to 1.07 µm (lot 5 ran 0.21 to 0.74). I have no gap maps for heads shipped before S/N SR220-0041.

**Kestrel is not blocked today.** What it publishes has no openings and, in Examples 1 to 3, Q of 3.1 to 14.7, outside all 18 claims. The patent would reach Kestrel only if it adopts the band or matched areas in the U.S.

#### 5. Numbers behind the ranges

“Flat span” is the width in decades of pressure over which the slope stays above 60% of its maximum (NB-017 p.47). The target is 2.0 decades. I recomputed Q and flat span for all 36 swept dies, including 12 that had never been reduced. Where the log has a span, mine agrees within 0.01 decade.

| **Q (measured)**   | **0.49** | **0.56–0.59** | **0.61–1.35** | **1.60–1.88** | **2.49** | **3.6–3.8** | **15.7–16.4** | **single gap** |
|--------------------|----------|---------------|---------------|---------------|----------|-------------|---------------|----------------|
| Dies               | 1        | 3             | **20**        | 3             | 1        | 4           | 2             | 1              |
| Flat span, decades | 1.95     | 2.03–2.12     | **2.01–2.55** | 2.05–2.11     | 1.76     | 1.51–1.56   | 1.35          | 1.31           |

Die L3-04 (Q 1.35) is left out: one corner touches the pedestal and its curve was still rising at 1000 Torr, so the logged 1.75 is only where the data ended. The application says so, and claim 8 requires the plate to be clear of the pedestal.

**Why not lead with gap ratio.** Kestrel already publishes 10 to 25. Designs A and C have the same etched ratio (30) and released ratio (about 16), yet gave 1.35 and 2.1 decades. The ratio does matter second: it is in claims 6 and 8.

| **Reference device**  | **g₁ / g₂ released (µm)**    | **g₂/g₁**          | **Q released**     | **Q from etched depths** | **Flat span, my calculation** |
|-----------------------|------------------------------|--------------------|--------------------|--------------------------|-------------------------------|
| Kestrel Ex. 1 / 2 / 3 | 2.0/30.5; 2.0/23.0; 2.5/40.5 | 15.3 / 11.5 / 16.2 | 14.7 / 3.83 / 3.09 | 19.2 / 5.00 / 3.81       | 1.35 / 1.53 / 1.62            |
| **Kestrel Ex. 4**     | 2.0 / 40.5                   | 20.3               | **0.52**           | **0.68**                 | 2.01                          |
| Rostock device 1 / 2  | 2.3/22.6; 1.8/22.0           | 9.8 / 12.2         | 3.10 / **1.52**    | not given                | 1.59 / 1.97                   |

**Two traps with Kestrel Example 4.** Its Table 1 lists etched depths, which give Q 0.68, inside claim 8. Its ¶11 adds 0.5 µm after release, which gives 0.52, outside. The released gaps also reproduce its own output column (100/61/34/15); the etched depths do not. Keep the “released” wording in claim 8. Second, do not add a claim to “2 decades of flat span” alone, because Example 4 probably meets it.

**Choice of limits.** The data would support Q from 0.56 to 1.88. I stopped at 0.6 to clear Kestrel (0.52, or about 0.57 if its mesa came out 4 µm wide) and at 1.4 to clear Rostock (1.52). Within claim 8, 16 dies gave 2.07 to 2.55 decades, at gap ratios of 15.6 to 29.3. Ratios above 29.3, and Q from 1.24 to 1.4 at ratios of 15 or more, rest on a fitted model that matches every measured span within 0.02 decade. Claim 9: 12 such dies, 2.27 to 2.55. Claim 10: measured 1.21 to 2.28 µm and 20.4 to 40.7 µm; the ends are model only. Claim 11: measured 3.3 to 9.7%. Claims 3 and 6 use the provisional’s own ranges.

#### 6. Other points in the text

**Provisional statements I did not repeat:** gap ratio gives the range (¶6), areas “not critical” (¶10), P-3’s flatness is “lot variation” (¶18), and 1 mTorr to atmosphere (¶18, also in our abstract). Nothing was measured below 10 mTorr. I did not incorporate the provisional by reference, because ¶10 contradicts claims 8 to 18. That is your call. **Argon and helium** figures are calculated and labeled so. **Claim 1 says the plate is otherwise solid** because the provisional does; loosening it could cost the early date. The price is that a rival might add a stray hole to avoid it. **Bridges and small corner pieces do cross the pedestal edge** in Rev C (openings cover 77% of its length), so I did not repeat the provisional’s statement (¶12) that no part of the plate lies over the edge. **Still open:** inventors’ addresses, declarations and small-entity status.

## SR220\_drawings.pdf

[Open the file](output/SR220_drawings.pdf) · PDF, 69 KB

```
--- page 1 of 11 ---
1/11
3
3
4
4
10
12
14
20
22
24
30
40
42
44
46
48
18
FIG. 1

--- page 2 of 11 ---
2/11
26
28
32
33
34
34
36
56
24
30
FIG. 2

--- page 3 of 11 ---
3/11
g2
12
52
54
56
14
20
22
24
32
32
26
28
38
FIG. 3
12
44
52
42
42
40
46
48
FIG. 4
g1

--- page 4 of 11 ---
4/11
d1
d2
52
54
56
88
FIG. 5A
g1
g2
52
54
56
L
w
32
26
28
FIG. 5B

--- page 5 of 11 ---
5/11
P
64
66
24
46
68
70
A
B
62
60
FIG. 6
+
−
72

--- page 6 of 11 ---
6/11
92
80
FIG. 7A
90
90
54
56
FIG. 7B
88
86
84
82
FIG. 7C

--- page 7 of 11 ---
7/11
88
FIG. 7D
24
38
FIG. 7E
20
32
32
FIG. 7F

--- page 8 of 11 ---
8/11
FIG. 8
10−2
10−1
100
101
102
103
NITROGEN PRESSURE (Torr)
0
500
1000
1500
2000
2500
CONDUCTANCE G (µW/K)
120
122
124

--- page 9 of 11 ---
9/11
FIG. 9
10−2
10−1
100
101
102
103
NITROGEN PRESSURE (Torr)
0.0
0.2
0.4
0.6
0.8
1.0
1.2
SLOPE S / MAXIMUM SLOPE
0.60
FLAT SPAN OF CURVE 124
124
126
120
128

--- page 10 of 11 ---
10/11
FIG. 10
0.5
1
2
5
10
20
QUOTIENT Q = (A1/g1)/(A2/g2)
1.2
1.4
1.6
1.8
2.0
2.2
2.4
2.6
FLAT SPAN (decades)
130
132
134
136

--- page 11 of 11 ---
11/11
102
104
106
108
110
112
FIG. 11
SELECT ETCHED DEPTHS d1 AND d2
MAKE AND RELEASE MONITOR DIE
MEASURE RELEASED GAP;
FIND LIFT L
FIND EXPECTED GAPS
g1 = d1 + L,  g2 = d2 + L
SELECT PEDESTAL AND OPENING
DIMENSIONS SO THAT
Q = (A1/g1)/(A2/g2) IS IN RANGE
MAKE GAUGE BY SAME PROCESS
```
